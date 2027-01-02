"""
Baltic Way shortlists (sources/WW.BW/BalticWay/bw<YYYY>-shortlist.pdf) -> Markdown
problembase/WW.BW/bw-shl-<YYYY>/content_en.md  statements, metadata, solutions
with figures WW.BW.<YYYY>.<A1>.png (in the statement) and WW.BW.<YYYY>.<A1>A.png, ...B.png (in the solutions).

Usage (from the math/ directory):
    python scripts/ocr/ww_bw_ocr.py 2013 2014          # some years
    python scripts/ocr/ww_bw_ocr.py --all
Options:
    --stage render|ocr|check|build   stop after this stage (default: build; "check" runs only on request)
    --pages 3,4                only these pages of the PDF (not with build)
    --force                    redo the OCR even if it is cached
    --out-dir DIR              write the results to DIR/<year> instead of the problembase

Stages (intermediate files in <output_dir>/work/):
  1. render  page PNGs, figure candidates in red boxes. 2010, 2011, 2014-2016 and 2018 are scans: see scan_pages.py
  2. ocr     one cloud request per page -> work/ocr/*.md. Edit these files to fix a problem by hand, then
             rerun (cached pages are not sent again).
  3. check   scans only: a second independent reading -> work/ocr2/*.md, differences in work/check.txt
  4. build   no cloud calls: statements from the "problems" pages, solutions from the "solutions" pages
             (ww_bw.yaml). Question types and answers come from ww_bw_meta.yaml. Problems found are
             listed in work/report.txt.

Marks in work/ocr/*.md: [[?]] after an uncertain reading; [[REMARK]], [[EDITORIAL]] as in ww_egmo_ocr.py.
"""
import argparse
import difflib
import json
import pathlib
import re

import yaml

import lv_sol_ocr
from lv_sol_ocr import FIG_RX, MATH_DIR, SCRIPT_DIR, Llm, Pdf, log, run_parallel
from pdf_ocr import fill
from scan_pages import ScanPdf, compare_readings
from ww_imoshl_ocr import (DOMAINS, PROVE, USAGE, UsageClient, check_text, cut_figure, join_pages,
                           number_solutions, share_preamble, split_head)

ARCHIVE = MATH_DIR / "sources" / "WW.BW" / "BalticWay"


def page_list(spec):
    """'2-5, 41-39' -> [2, 3, 4, 5, 41, 40, 39]"""
    out = []
    for part in str(spec or "").split(","):
        if part.strip():
            a, _, b = part.strip().partition("-")
            a, b = int(a), int(b or a)
            out += range(a, b + 1) if a <= b else range(a, b - 1, -1)
    return out


class BwJob:
    """One year; has the attributes that Pdf, cut_figure and crop_token need."""

    def __init__(self, cfg, year):
        self.cfg, self.year, self.y = cfg, year, cfg["years"][year]
        self.id_prefix = fill(cfg["problem_id_prefix"], year=year)
        self.out = pathlib.Path(fill(cfg["output_dir"], math=MATH_DIR.as_posix(), year=year))
        self.work = self.out / "work"
        path = ARCHIVE / f"bw{year}-shortlist.pdf"
        self.scan = self.y.get("scan", False)
        self.pdf = ScanPdf(self, path.stem, path, self.y.get("rotate", 0)) if self.scan else Pdf(self, path.stem, path)
        self.problems, self.solutions = page_list(self.y.get("problems")), page_list(self.y["solutions"])

    def tokens(self):
        return {self.pdf.tag(p): (self.pdf, p) for p in self.pdf.pages}

    def figure(self, token, report):
        m = re.fullmatch(r"(.+?)-p(\d{3})-(.+)", token)
        if self.scan:
            return m and self.pdf.cut(int(m.group(2)), m.group(3))
        return cut_figure(self, self.pdf, token, report)


def ocr_page(llm, job, p, folder="ocr"):
    pdf, pr = job.pdf, job.cfg["prompts"]
    ids = {c["id"] for c in pdf.boxes(p)["candidates"]}
    part = "problems" if p in job.problems else "solutions"
    user = fill(pr["ocr_page"], page=p, file=pdf.path.name, part=pr[f"part_{part}"].strip(),
                label=job.y.get("label", pr["label"]).strip(), hints=job.y.get(f"{part}_hint", "").strip(),
                scan_note=pr["scan_note"].strip() if job.scan else "",
                boxed_note=" " + pr["boxed_note"].strip() if ids else "",
                fig_rule=(pr["fig_rule_boxed"] if ids else pr["fig_rule_plain"]).strip())
    images = [pdf.page_png(p)] + ([pdf.boxed_png(p)] if ids else [])
    md = llm.ask(pr["ocr_system"], user, images, what=pdf.tag(p))

    def repl(m):
        body = m.group(1).replace(" ", "")
        if re.fullmatch(r"\d+(\+\d+)*", body) and all(int(n) in ids for n in body.split("+")):
            return f"[[FIG {pdf.tag(p)}-{body}]]"
        if re.fullmatch(r"\d+,\d+,\d+,\d+", body):
            return f"[[FIG {pdf.tag(p)}-bbox-{body}]]"
        return f"<!-- FIG? {m.group(1)} -->"
    f = job.work / folder / pdf.ocr_md(p).name
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(FIG_RX.sub(repl, md).strip() + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- build

def move_floats(text):
    """Figures (with captions) printed in the middle of a sentence are moved behind its paragraph."""
    pars = text.split("\n\n")
    floating = re.compile(r"\[\[FIG|(Figure|FIGURE|Fig\.) ?\$?\d")
    i = 0
    while i < len(pars) - 2:
        j = i + 1
        while j < len(pars) and floating.match(pars[j]):
            j += 1
        if j > i + 1 and j < len(pars) and not floating.match(pars[i]) and not pars[i].startswith(("#", "[[")) \
                and not re.search(r"([.!?:;]\)?|\$\$|\|)[*_)\"'’”]*$", pars[i].rstrip()) \
                and not re.match(r"(#|\[\[|\$\$|\* |\||\*\*)", pars[j]):
            pars[i:j + 1] = [pars[i].rstrip() + " " + pars[j].lstrip()] + pars[i + 1:j]
        i += 1
    return "\n\n".join(pars)


def read_blocks(job, pages, report, what):
    """Pages -> ({label: text}, [labels]); '# A1' starts a problem."""
    text = move_floats(join_pages(job.pdf.ocr_md(p).read_text(encoding="utf-8") for p in pages))
    parts = re.split(r"(?m)^# ([A-Z]+ ?-?\d+)\.?[ \t]*$", text)
    if parts[0].strip():
        report.append(f"{what}: text before the first problem: {parts[0].strip()[:120]!r}")
    labels = [re.sub(r"\W", "", x) for x in parts[1::2]]
    for x in {x for x in labels if labels.count(x) > 1}:
        report.append(f"WARNING: {what}: {x} found twice")
    return dict(zip(labels, parts[2::2])), labels


def source(job, body):
    """[[SOURCE DEN-3]] -> Denmark"""
    out = []
    for s in re.findall(r"\[\[SOURCE\s+(.*?)\s*\]\]", body):
        code = re.sub(r"[\s-]*\d+$", "", s.strip(" ()"))
        out.append(job.cfg["countries"].get(code.upper(), code))
    return ", ".join(dict.fromkeys(out))


def strip_marks(text):
    return re.sub(r"[ \t]*\[\[SOURCE.*?\]\][ \t]*\n?", "\n", text)


def plain(text):
    return re.sub(r"\W+", "", re.sub(r"\[\[.*?\]\]|\\[a-zA-Z]+", "", text)).lower()


def rubric_marker(letters):
    """a), (a) -> **(A)** at the start of a paragraph and before the parts listed in one line, (A) elsewhere."""
    abc = "[" + "".join(letters).lower() + "]"

    def sub(t):
        t = re.sub(rf"(?m)^\(?({abc})\)(?=\s)", lambda m: f"**({m.group(1).upper()})**", t)
        t = re.sub(rf"(?<=\s)({abc})\)(?=\s)", lambda m: f"**({m.group(1).upper()})**", t)
        return re.sub(rf"(?<![\w*])\(({abc})\)", lambda m: f"({m.group(1).upper()})", t)
    return lambda text: "".join(x if i % 2 else sub(x) for i, x in enumerate(   # formulas and links are left alone
        re.split(r"(\$\$.*?\$\$|\$[^$]*\$|!\[.*?\]\(.*?\))", text, flags=re.S)))


def build(job, meta, out, report):
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob(f"{job.id_prefix}.*.png"):
        old.unlink()
    solved, sol_labels = read_blocks(job, job.solutions, report, "solutions")
    stated, labels = read_blocks(job, job.problems, report, "problems") if job.problems else ({}, sol_labels)
    ids = {x: x for x in labels}
    if job.y.get("sections"):       # 2010: problems are labelled by country; numbered in the printed order
        ids = {}
        for letter, pages in job.y["sections"].items():
            for n, x in enumerate(read_blocks(job, page_list(pages), [], "")[1], 1):
                ids[x] = f"{letter}{n}"
    report.append(f"{len(labels)} problems: {' '.join(labels)}")
    for letter in "ACGN":
        nums = [int(ids[x][1:]) for x in labels if ids.get(x, " ")[0] == letter]
        if nums != list(range(1, len(nums) + 1)):
            report.append(f"WARNING: numbering of {letter}: {nums}")
    if set(labels) != set(sol_labels):
        report.append(f"WARNING: no solution: {sorted(set(labels) - set(sol_labels))}; "
                      f"no statement: {sorted(set(sol_labels) - set(labels))}")
    blocks = []
    for label in labels:
        pid = f"{job.id_prefix}.{ids.get(label, label)}"
        m = meta.get(pid) or {}
        mark = rubric_marker(m["type"]) if isinstance(m.get("type"), dict) else (lambda t: t)
        body = solved.get(label, "")
        proposed = (k for k, v in job.y.get("proposed", {}).items() if label in v.split())
        src = m.get("source", source(job, stated.get(label, "") + body) or next(proposed, "") or
                    job.cfg["countries"].get(re.sub(r"\d+$", "", label), ""))
        text, count = number_solutions(strip_marks(body), pid, report)
        head, _, sol = text.partition("## Solution-1")
        if not count:
            head, sol = "", head
            report.append(f"{pid}: no solution heading")
        printed, answer, preamble, editorial = split_head(head)
        statement = strip_marks(stated.get(label, "") or printed)
        if label in stated and count and plain(printed):
            r = difflib.SequenceMatcher(None, plain(statement), plain(printed), autojunk=False).ratio()
            if r < 0.97:
                report.append(f"{pid}: the statement differs in the solutions ({r:.2f}): {printed.strip()[:200]!r}")
            if FIG_RX.search(printed) and not FIG_RX.search(statement):
                report.append(f"{pid}: figure printed only with the statement in the solutions")
        letters = (f"{pid}{c}" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        own = iter([pid] + [f"{pid}-{i}" for i in range(2, 9)])

        def figure(names):
            def repl(f):
                c = job.figure(f.group(1), report)
                if not c:
                    report.append(f"{pid}: bad figure {f.group(0)}")
                    return f"<!-- FIG? {f.group(1)} -->"
                name = next(names)
                c.save(out / f"{name}.png", optimize=True)
                return f"\n\n![]({name}.png)\n\n"
            return repl
        statement = FIG_RX.sub(figure(own), statement)
        editorial, preamble, sol = (FIG_RX.sub(figure(letters), x) for x in (editorial, preamble, sol))
        sol = mark(share_preamble(sol, answer, preamble)).strip()
        types = m.get("type") or ""
        types = types if isinstance(types, dict) else {"": types}
        lines = [f"* domain:{m.get('domain', DOMAINS[ids.get(label, label)[0]])}"] + ([f"* source:{src}"] if src else [])
        lines += [f"* questionType:{k}:{v}" if k else f"* questionType:{v}" for k, v in types.items()]
        lines.append("* responseFormat:RSP_SolutionFull")
        if m.get("answer"):
            lines.append(f"* answer:{m['answer']}")
        if not all(types.values()) or any(v not in PROVE for v in types.values()) != bool(m.get("answer")):
            report.append(f"{pid}: incomplete metadata {m}")
        md = (f"# <lo-sample/> {pid}\n\n{mark(statement).strip()}\n\n<small>\n\n" + "\n".join(lines) + "\n\n</small>\n\n"
              + editorial + (f"## Solution-1\n\n{sol}\n" if sol else ""))
        for x in re.findall(r".{0,40}\[\[\?\]\]", md):
            report.append(f"{pid}: uncertain: {x}")
        md = md.replace("[[?]]", "")
        md = re.sub(r"\n{3,}", "\n\n", md)
        md = re.sub(r"\n\n(?=## Solution-(?!1\n))", "\n\n\n", md)
        check_text(md, pid, report)
        blocks.append(md)
    (out / "content_en.md").write_text("\n\n\n".join(blocks), encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("years", nargs="*", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--stage", choices=["render", "ocr", "check", "build"], default="build")
    ap.add_argument("--pages")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out-dir")
    args = ap.parse_args()
    cfg = yaml.safe_load((SCRIPT_DIR / "ww_bw.yaml").read_text(encoding="utf-8"))
    mf = SCRIPT_DIR / "ww_bw_meta.yaml"
    meta = (yaml.safe_load(mf.read_text(encoding="utf-8")) if mf.exists() else {}) or {}
    only = page_list(args.pages)
    jobs = [BwJob(cfg, y) for y in (cfg["years"] if args.all else args.years)]
    second = args.stage == "check"
    if second:
        jobs = [j for j in jobs if j.scan]
    todo = []
    for job in jobs:
        pages = [p for p in job.problems + job.solutions if not only or p in only]
        folder = "ocr2" if second else "ocr"
        for p in pages:
            job.pdf.render(p)
        todo += [(job, p, folder) for p in pages
                 if args.force or not (job.work / folder / job.pdf.ocr_md(p).name).exists()]
        log(f"{job.year}: {len(pages)} pages")
    if args.stage == "render":
        return
    if todo:
        lv_sol_ocr.OpenAIClient = UsageClient
        llm = Llm(cfg)
        failed = run_parallel([(j.pdf.tag(p), lambda j=j, p=p, f=f: ocr_page(llm, j, p, f)) for j, p, f in todo],
                              cfg["llm"]["workers"], "ocr")
        log("usage:", json.dumps(USAGE))
        if failed:
            raise SystemExit(f"{failed} pages failed; run again")
    if second:
        for job in jobs:
            lines = []
            for p in job.problems + job.solutions:
                a, b = (job.work / f / job.pdf.ocr_md(p).name for f in ("ocr", "ocr2"))
                if b.exists():
                    for d in compare_readings(a.read_text(encoding="utf-8"), b.read_text(encoding="utf-8")):
                        lines.append(f"p{p:03d} … {d[0]} 【{d[1]}|{d[2]}】 {d[3]}")
            (job.work / "check.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
            log(f"{job.year}: {len(lines)} differences in {job.work / 'check.txt'}")
        return
    if args.stage == "ocr" or only:
        return
    for job in jobs:
        report = []
        build(job, meta, pathlib.Path(args.out_dir) / str(job.year) if args.out_dir else job.out, report)
        (job.work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        log(f"== {job.year}\n  " + "\n  ".join(report))


if __name__ == "__main__":
    main()
