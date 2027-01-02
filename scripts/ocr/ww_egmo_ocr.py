"""
European Girls' Mathematical Olympiad (sources/WW.EGMO/egmo.<YYYY>-*.pdf) -> Markdown
problembase/WW.EGMO/ww-egmo-<YYYY>/content_en.md  statements, metadata, solutions
                                   content_lv.md  statements only
                                   content_lt.md  statements only
with figures WW.EGMO.<YYYY>.<n>.png (in the statement) and WW.EGMO.<YYYY>.<n>A.png, ...B.png (in the solutions).

Usage (from the math/ directory):
    python scripts/ocr/ww_egmo_ocr.py 2013 2014        # some years
    python scripts/ocr/ww_egmo_ocr.py --all
Options:
    --stage render|ocr|build   stop after this stage (default: build)
    --force                    redo the OCR even if it is cached
    --out-dir DIR              write the results to DIR/<year> instead of the problembase

Stages (intermediate files in <output_dir>/work/):
  1. render  page PNGs, figure candidates in red boxes
  2. ocr     one cloud request per page -> work/ocr/*.md. Edit these files to fix a problem by
             hand, then rerun (cached pages are not sent again).
  3. build   no cloud calls: joins the pages, takes the statements from the problem papers and
             the solutions from the solution files. Domain, questionType and answer come from
             ww_egmo_meta.yaml; Lithuanian statements for the years without a Lithuanian paper
             come from ww_egmo_lt.md. Problems found are listed in work/report.txt.

Hand-written lines in work/ocr/*.md, on a line of their own before a paragraph:
  [[REMARK]]     start of a common preamble, repeated in every solution (see ww_imoshl_ocr.split_head)
  [[EDITORIAL]]  start of a remark about the problem, kept before the first solution
"""
import argparse
import json
import pathlib
import re

import yaml
from PIL import ImageOps

import lv_sol_ocr
from lv_sol_ocr import FIG_RX, MATH_DIR, SCRIPT_DIR, Llm, Pdf, log, run_parallel
from pdf_ocr import fill
from ww_imoshl_ocr import (PROVE, USAGE, UsageClient, check_text, cut_figure, join_pages, mark_rubrics,
                           number_solutions, share_preamble, split_head)

ARCHIVE = MATH_DIR / "sources" / "WW.EGMO"


class EgmoJob:
    """One year; has the attributes that Pdf, cut_figure and crop_token need."""

    def __init__(self, cfg, year):
        self.cfg, self.year = cfg, year
        self.id_prefix = fill(cfg["problem_id_prefix"], year=year)
        self.out = pathlib.Path(fill(cfg["output_dir"], math=MATH_DIR.as_posix(), year=year))
        self.work = self.out / "work"
        self.count = cfg["problems_per_year"].get(year, 6)
        self.pdfs = {p.stem[len("egmo."):]: Pdf(self, p.stem, p) for p in sorted(ARCHIVE.glob(f"egmo.{year}-*.pdf"))}
        self.solutions = [p for k, p in self.pdfs.items() if "solutions" in k]
        self.papers = {lang: [p for k, p in self.pdfs.items() if k.endswith(name)]
                       for lang, name in cfg["languages"].items()}

    def tokens(self):
        return {pdf.tag(p): (pdf, p) for pdf in self.pdfs.values() for p in pdf.pages}

    def pages(self, pdf):
        skip = self.cfg["skip_pages"].get(pdf.stem[len("egmo."):], [])
        return [p for p in pdf.pages if p not in skip]


def ocr_page(llm, job, pdf, p):
    cfg, pr = job.cfg, job.cfg["prompts"]
    language = next((n for n in cfg["languages"].values() if pdf.stem.endswith(n)), None)
    ids = {c["id"] for c in pdf.boxes(p)["candidates"]}
    user = fill(pr["ocr_paper" if language else "ocr_page"], text_rules=pr["text_rules"].strip())
    user = fill(user, page=p, file=pdf.path.name, language=language or "English",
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
    f = pdf.ocr_md(p)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(FIG_RX.sub(repl, md).strip() + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- build

def numbered(text):
    """'# 3' headings -> [(3, text), ...]"""
    parts = re.split(r"(?m)^# (\d+)\.?[ \t]*$", text)
    return parts[0].strip(), [(int(n), b) for n, b in zip(parts[1::2], parts[2::2])]


def read_papers(job, lang, report):
    """Statements of a language: {number: text}."""
    found = []
    for pdf in job.papers[lang]:
        found += numbered(join_pages(pdf.ocr_md(p).read_text(encoding="utf-8") for p in pdf.pages))[1]
    if not found:       # translated by hand
        f = SCRIPT_DIR / f"ww_egmo_{lang}.md"
        text = f.read_text(encoding="utf-8") if f.exists() else ""
        found = [(int(n), b) for n, b in re.findall(
            rf"(?ms)^# {job.year}\.(\d+)[ \t]*\n(.*?)(?=^# |\Z)", text)]
        report.append(f"{lang}: no problem papers, {len(found)} statements from {f.name}")
    if [n for n, _ in found] != list(range(1, job.count + 1)):
        report.append(f"WARNING: {lang}: problems {[n for n, _ in found]}")
    return {n: b.strip() for n, b in found}


def read_solutions(job, report):
    """{number: text after the heading of the problem} from the solution files."""
    found = {}
    for pdf in job.solutions:
        rest, blocks = numbered(join_pages(pdf.ocr_md(p).read_text(encoding="utf-8") for p in job.pages(pdf)))
        if rest:
            report.append(f"{pdf.stem}: text before the first problem: {rest[:120]!r}")
        for n, b in blocks:
            if "\n## " not in b:
                report.append(f"WARNING: {pdf.stem}: problem {n} without solution headings: {b.strip()[:80]!r}")
                continue
            if n in found:
                report.append(f"WARNING: {pdf.stem}: problem {n} found twice")
            found[n] = b
    if sorted(found) != list(range(1, job.count + 1)):
        report.append(f"WARNING: solutions of problems {sorted(found)}")
    return found


def metadata(pid, m, source, report):
    types = m.get("type") or ""
    types = types if isinstance(types, dict) else {"": types}
    lines = [f"* domain:{m.get('domain', '')}"]
    source = m.get("source", source)
    if source:
        lines.append(f"* source:{source}")
    lines += [f"* questionType:{k}:{v}" if k else f"* questionType:{v}" for k, v in types.items()]
    lines.append("* responseFormat:RSP_SolutionFull")
    if m.get("answer"):
        lines.append(f"* answer:{m['answer']}")
    if not m.get("domain") or not all(types.values()) or \
            any(v not in PROVE for v in types.values()) != bool(m.get("answer")):
        report.append(f"{pid}: incomplete metadata {m}")
    return "<small>\n\n" + "\n".join(lines) + "\n\n</small>"


def build(job, meta, out, report):
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob(f"{job.id_prefix}.*.png"):
        old.unlink()
    statements = {lang: read_papers(job, lang, report) for lang in job.papers}
    solutions = read_solutions(job, report)
    blocks = {lang: [] for lang in statements}
    images = {}

    def figure(names, pid):
        def repl(m):
            pdf = job.tokens().get(re.sub(r"-(?:bbox-)?[\d,+]+$|-raw-.*$", "", m.group(1)))
            c = pdf and cut_figure(job, pdf[0], m.group(1), report)
            if not c:
                report.append(f"{pid}: bad figure {m.group(0)}")
                return f"<!-- FIG? {m.group(1)} -->"
            name = next(names)
            top, bottom = job.cfg["trim_figures"].get(name[len("WW.EGMO."):], (0, 0))
            if top or bottom:
                c = c.crop((0, top, c.width, c.height - bottom))
                ink = ImageOps.invert(c.convert("L")).point(lambda v: 255 if v > 60 else 0).getbbox()
                c = ImageOps.expand(c.crop(ink), 7, "white")
            c.save(out / f"{name}.png", optimize=True)
            return f"\n\n![]({name}.png)\n\n"
        return repl

    for n in range(1, job.count + 1):
        pid = f"{job.id_prefix}.{n}"
        m = meta.get(pid) or {}
        rubrics = isinstance(m.get("type"), dict)
        mark = mark_rubrics if rubrics else (lambda t: t)
        # the statement; its figure is cut from the English paper and shared by all languages
        for lang in statements:
            text = statements[lang].get(n, "")
            if lang == "en":
                names = iter([pid] + [f"{pid}-{i}" for i in range(2, 9)])
                text = FIG_RX.sub(figure(names, pid), text)
                images[pid] = re.findall(r"!\[\]\(.*?\)", text)
            else:
                left = iter(images.get(pid, []))
                text = FIG_RX.sub(lambda _: f"\n\n{next(left, '<!-- FIG? -->')}\n\n", text)
            statements[lang][n] = re.sub(r"\n{3,}", "\n\n", mark(text)).strip()
            if lang != "en":
                block = f"# <lo-sample/> {pid}\n\n{statements[lang][n]}\n"
                check_text(block, f"{lang} {pid}", report)
                blocks[lang].append(block)

        body = solutions.get(n, "")
        src = re.findall(r"\[\[SOURCE\s+(.*?)\s*\]\]", body)
        body = re.sub(r"[ \t]*\[\[SOURCE.*?\]\][ \t]*\n?", "\n", body)
        body, count = number_solutions(body, pid, report)
        head, sep, sol = body.partition("## Solution-1")
        printed, answer, preamble, editorial = split_head(head)
        # a diagram printed next to the statement in the solution file belongs to the first solution
        m2 = FIG_RX.search(printed)
        if m2 and not images.get(pid):
            title = re.match(r"\s*(\*Solution[^\n]*\*\n)?", sol).end()
            sol = sol[:title] + "\n" + printed[m2.start():].strip() + "\n\n" + sol[title:]
        letters = (f"{pid}{c}" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        editorial, preamble, sol = (FIG_RX.sub(figure(letters, pid), x) for x in (editorial, preamble, sol))
        sol = mark(share_preamble(sol, answer, preamble))
        md = (f"# <lo-sample/> {pid}\n\n{statements['en'][n]}\n\n{metadata(pid, m, ', '.join(src), report)}\n\n"
              f"{editorial}## Solution-1\n\n{sol.strip()}\n")
        md = re.sub(r"\n{3,}", "\n\n", md)
        md = re.sub(r"\n\n(?=## Solution-(?!1\n))", "\n\n\n", md)
        check_text(md, pid, report)
        blocks["en"].append(md)
        report.append(f"{pid}: {count} solutions, source {src}")
    for lang, b in blocks.items():
        (out / f"content_{lang}.md").write_text("\n\n\n".join(b), encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("years", nargs="*", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--stage", choices=["render", "ocr", "build"], default="build")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out-dir")
    args = ap.parse_args()
    cfg = yaml.safe_load((SCRIPT_DIR / "ww_egmo.yaml").read_text(encoding="utf-8"))
    mf = SCRIPT_DIR / "ww_egmo_meta.yaml"
    meta = yaml.safe_load(mf.read_text(encoding="utf-8")) if mf.exists() else {}
    first, last = cfg["years"]
    jobs = [EgmoJob(cfg, y) for y in (range(first, last + 1) if args.all else args.years)]
    todo = []
    for job in jobs:
        pages = [(pdf, p) for pdf in job.pdfs.values() for p in job.pages(pdf)]
        for pdf, p in pages:
            pdf.render(p)
        todo += [(job, pdf, p) for pdf, p in pages if args.force or not pdf.ocr_md(p).exists()]
        log(f"{job.year}: {len(pages)} pages")
    if args.stage == "render":
        return
    if todo:
        lv_sol_ocr.OpenAIClient = UsageClient
        llm = Llm(cfg)
        failed = run_parallel([(pdf.tag(p), lambda j=job, pdf=pdf, p=p: ocr_page(llm, j, pdf, p))
                               for job, pdf, p in todo], cfg["llm"]["workers"], "ocr")
        log("usage:", json.dumps(USAGE))
        if failed:
            raise SystemExit(f"{failed} pages failed; run again")
    if args.stage == "ocr":
        return
    for job in jobs:
        report = []
        build(job, meta, pathlib.Path(args.out_dir) / str(job.year) if args.out_dir else job.out, report)
        (job.work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        log(f"== {job.year}\n  " + "\n  ".join(report))


if __name__ == "__main__":
    main()
