"""
LV.AMO years whose sources are not in the regular .doc archive (sources/LV.AMO2.ARCHIVE/):
a mix of Word documents and PDFs (text or scanned), possibly without solutions, possibly
with a draft solutions file. Output as in lv_amo_ocr.py: problembase/LV.AMO/lv-amo-<YYYY>/
content_lv.md with the figures LV.AMO.<YYYY>.<grade>.<n>.png, ...<n>A.png, ...

Usage (from the math/ directory):
    python scripts/ocr/lv_amo2_ocr.py sources/LV.AMO2.ARCHIVE 1998 2026
    python scripts/ocr/lv_amo2_ocr.py sources/LV.AMO2.ARCHIVE 2026 --stage assemble --force

The years and their files are listed in lv_amo2.yaml. Stages (--stage, default all):
  1. prepare   .doc -> LibreOffice + Pandoc Markdown with [[IMG ...]] image markers (as in
               lv_amo_ocr.py); .pdf -> page PNGs with figure candidate boxes and one
               transcription request per page with [[FIG ...]] markers (as in lv_sol_ocr.py)
  2. split     the problem and solution texts are split at the grade headings
               -> work/split/<grade>.uzd.md, <grade>.atr.md, <grade>.json
  3. assemble  one request per grade -> work/grades/<grade>.md
  4. figures   markers -> PNG files, content_lv.md, work/report.txt (CHECK notes of the model
               and the reviewers' comments found in a draft solutions file)
Without solution files every problem gets the placeholder solution no_solution_text.
"""
import argparse
import json
import pathlib
import re
import sys
import threading

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pdf_ocr import fill  # noqa: E402
from lv_sol_ocr import Pdf, ocr_page, crop_token, Llm, run_parallel, log, example_text  # noqa: E402
from lv_amo_ocr import (Doc, Converter, load_image, finalize, split_labels,  # noqa: E402
                        MATH_DIR, SCRIPT_DIR)

# grade headings: "## 5. klase", "**5. klase**", "5\. klase"
GRADE_RX = re.compile(r"(?m)^(?:>\s*)?(?:#+\s*)?\**\s*(\d{1,2})\\?\.\s*klase\b")
COMMENT_RX = re.compile(r"<!--\s*COMMENT:\s*(.*?)\s*-->", re.S)


def has_drawing_shapes(docx: pathlib.Path):
    """True if the document has figures made of Word drawing shapes (lines, rectangles,
    groups, text boxes) rather than embedded pictures."""
    import zipfile
    with zipfile.ZipFile(docx) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    return bool(re.search(r"<wpg:wgp|<wps:wsp|<v:group|<v:line|<v:rect", xml))


class Job:
    def __init__(self, cfg, archive: pathlib.Path, year: int, conv: Converter):
        ycfg = cfg["years"][year]
        self.cfg, self.year = cfg, year
        self.n = ycfg["olympiad"]
        self.school_year = ycfg.get("school_year", f"{year - 1}./{year % 100:02d}.")
        self.draft = ycfg.get("draft_solutions", False)
        self.id_prefix = fill(cfg["problem_id_prefix"], year=year)
        self.out = pathlib.Path(fill(cfg["output_dir"], math=MATH_DIR.as_posix(), year=year))
        self.work = self.out / "work"
        self.sources = {"uzd": [], "atr": []}
        self.docs = {}                                   # .doc sources by stem (load_image)
        for kind, key in (("uzd", "problems"), ("atr", "solutions")):
            for name in ycfg.get(key) or []:
                path = archive / name
                if not path.is_file():
                    raise SystemExit(f"Error: {path} not found")
                if path.suffix.lower() in (".doc", ".docx"):
                    d = Doc(self, kind, path)
                    for fmt in ("docx", "pdf"):
                        if not getattr(d, fmt).exists():
                            conv.soffice_convert([path], fmt, self.work / "src")
                    if has_drawing_shapes(d.docx):
                        # figures drawn with Word shapes are lost by Pandoc: read the document
                        # like a PDF (its LibreOffice rendering) and cut the figures from the pages
                        log(f"{year}: {name} has drawing shapes - processed via its PDF rendering")
                        self.sources[kind].append(Pdf(self, kind, d.pdf))
                        continue
                    self.docs[d.stem] = d
                    self.sources[kind].append(d)
                else:
                    self.sources[kind].append(Pdf(self, kind, path))
        self.has_solutions = bool(self.sources["atr"])
        self.no_solution_text = None if self.has_solutions else cfg["no_solution_text"]

    def __str__(self):
        return f"{self.id_prefix}"

    def pdfs(self):
        return [s for k in ("uzd", "atr") for s in self.sources[k] if isinstance(s, Pdf)]

    def text(self, kind):
        parts = []
        for s in self.sources[kind]:
            if isinstance(s, Doc):
                parts.append(s.md.read_text(encoding="utf-8"))
            else:
                for p in s.pages:
                    f = s.ocr_md(p)
                    if not f.exists():
                        raise SystemExit(f"Error: {f} is missing (run --stage prepare)")
                    parts.append(f.read_text(encoding="utf-8").strip())
        return "\n\n".join(parts)

    def split_dir(self):
        return self.work / "split"

    def grades(self):
        f = self.split_dir() / "grades.json"
        return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []

    def info(self, grade):
        return json.loads((self.split_dir() / f"{grade}.json").read_text(encoding="utf-8"))

    def problem_count(self, grade):
        return len(self.info(grade)["labels"])

    def grade_md(self, grade):
        return self.work / "grades" / f"{grade}.md"

    def marker_image(self, kind, token):
        """[[IMG token]] (.doc image) or [[FIG token]] (PDF page figure) -> (image, inches)."""
        if kind == "IMG":
            c = load_image(self, token)
            return (c[0], c[1].get("width_in") or c[1]["pixels"][0] / 150) if c else None
        c = crop_token(self, token, {pdf.tag(p): (pdf, p) for pdf in self.pdfs() for p in pdf.pages})
        return (c[0], c[1] / 72) if c else None


# ---------------------------------------------------------------- stages

def prepare(job: Job, conv: Converter, llm_factory, workers, force):
    docs = [s for k in ("uzd", "atr") for s in job.sources[k] if isinstance(s, Doc)]
    for fmt, attr in (("docx", "docx"), ("pdf", "pdf")):
        todo = [d for d in docs if force or not getattr(d, attr).exists()]
        if todo:
            conv.soffice_convert([d.path for d in todo], fmt, job.work / "src")
    for d in docs:
        if force or not d.md.exists():
            conv.pandoc_md(d)
        if force or not d.page_texts.exists():
            conv.render_pages(d)
    for pdf in job.pdfs():
        for p in pdf.pages:
            pdf.render(p, force=force)
    tasks = [(pdf.tag(p), lambda pdf=pdf, p=p: ocr_page(llm_factory(), job.cfg, pdf, p))
             for pdf in job.pdfs() for p in pdf.pages if force or not pdf.ocr_md(p).exists()]
    return run_parallel(tasks, workers, f"{job}: transcription of PDF pages") if tasks else 0


def sections(text):
    heads = list(GRADE_RX.finditer(text))
    out = {}
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        g = int(h.group(1))
        out[g] = (out.get(g, "") + "\n\n" + text[h.end():end]).strip()
    return out


def split(job: Job, report):
    uzd = sections(job.text("uzd"))
    atr = sections(job.text("atr")) if job.has_solutions else {}
    out = job.split_dir()
    out.mkdir(parents=True, exist_ok=True)
    grades = sorted(uzd)
    for g in grades:
        labels = [lab for lab, _, _ in split_labels(uzd[g], True)]
        sol = atr.get(g, "")
        comments = COMMENT_RX.findall(sol)
        (out / f"{g}.uzd.md").write_text(uzd[g] + "\n", encoding="utf-8")
        (out / f"{g}.atr.md").write_text(sol + "\n", encoding="utf-8")
        (out / f"{g}.json").write_text(json.dumps({"grade": g, "labels": labels, "comments": comments},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
        warn = []
        if len(labels) != 5:
            warn.append(f"{len(labels)} problem numbers recognised")
        if job.has_solutions and not sol:
            warn.append("no solutions section")
        report.append(f"grade {g}: problems {','.join(labels)}"
                      + (f"  WARNING: {'; '.join(warn)}" if warn else ""))
    missing = sorted(set(atr) - set(uzd))
    if missing:
        report.append(f"solution sections without problems: grades {missing}")
    (out / "grades.json").write_text(json.dumps(grades), encoding="utf-8")


def statement_report(job: Job):
    """Draft solutions file: compare its problem statements with the authoritative problems
    file (best match within the grade) -> report lines about reordering and rewording."""
    import difflib

    def statements(text):
        out = {}
        for g, sec in sections(text).items():
            for lab, s, e in split_labels(sec, True):
                body = re.split(r"\**Atrisinājums", sec[s:e])[0]
                body = re.sub(r"<!--.*?-->|\[\[FIG[^\]]*\]\]|^\*\*[\d.]+\*\*", " ", body, flags=re.S)
                out[(g, lab.split(".")[-1])] = " ".join(body.split())
        return out
    uzd, atr = statements(job.text("uzd")), statements(job.text("atr"))
    lines = []
    for (g, n), text in sorted(uzd.items()):
        cands = {k: difflib.SequenceMatcher(None, text, v).ratio() for k, v in atr.items() if k[0] == g}
        if not cands:
            lines.append(f"  {g}.{n}: no statement in the draft")
            continue
        best = max(cands, key=cands.get)
        r = cands[best]
        if best[1] != n:
            lines.append(f"  {g}.{n}: the draft has this problem as {g}.{best[1]} (similarity {r:.2f})")
        elif r < 0.9:
            lines.append(f"  {g}.{n}: statement reworded in the problems file (similarity {r:.2f})")
        if r < 0.9:
            lines.append(f"      problems file: {text[:300]}")
            lines.append(f"      draft:         {atr[best][:300]}")
    return lines


def assemble_grade(llm, job: Job, grade):
    cfg, p = job.cfg, job.cfg["prompts"]
    info = job.info(grade)
    uzd_md = (job.split_dir() / f"{grade}.uzd.md").read_text(encoding="utf-8")
    atr_md = (job.split_dir() / f"{grade}.atr.md").read_text(encoding="utf-8")
    n = len(info["labels"])
    ids = [f"{job.id_prefix}.{grade}.{i}" for i in range(1, n + 1)]
    labels = (", ".join(f"**{lab}.** -> {pid}" for lab, pid in zip(info["labels"], ids))
              or "(numbering not recognised: take all problems of this grade in order)")
    sol = job.has_solutions
    user = fill(p["assemble_grade"], grade=grade, nn=job.n, year=job.year,
                problem_files=", ".join(s.path.name for s in job.sources["uzd"]),
                solution_files=", ".join(s.path.name for s in job.sources["atr"]),
                labels=labels, ids=", ".join(ids) or "(see above)", id_prefix=job.id_prefix,
                sample_label=(info["labels"] or ["1"])[0] + ".")
    user = (user.replace("{solution_intro}", fill(p["solution_intro"], solution_files=", ".join(
                s.path.name for s in job.sources["atr"])) if sol else "")
            .replace("{with_solution}", p["with_solution"] if sol else "")
            .replace("{solution_format}", p["solution_format"] if sol else "\n")
            .replace("{solution_rules}", p["solution_rules"] if sol else p["no_solution_rules"])
            .replace("{solutions_block}", "=== DRAFT SOLUTIONS OF GRADE {grade} ===\n{atr_md}\n"
                     .replace("{grade}", str(grade)) if sol else "")
            .replace("{example}", example_text(cfg))
            .replace("{uzd_md}", uzd_md).replace("{atr_md}", atr_md or "(nothing found)"))
    # page images of the Word documents that contain this grade (PDF pages were read already)
    images = []
    for d in job.docs.values():
        if grade in sections(d.md.read_text(encoding="utf-8")):
            images += [d.page_png(i) for i in range(len(d.texts()))]
    md = llm.ask(p["assemble_system"], user, images, what=f"{job} grade {grade}")
    out = job.grade_md(grade)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- main

STAGES = ["prepare", "split", "assemble", "figures"]


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="LV.AMO special years (LV.AMO2.ARCHIVE) -> content_lv.md")
    ap.add_argument("archive")
    ap.add_argument("years", nargs="*", type=int, help="years listed in the config (default: all)")
    ap.add_argument("--config", default=str(SCRIPT_DIR / "lv_amo2.yaml"))
    ap.add_argument("--stage", choices=STAGES + ["all"], default="all")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--workers", type=int)
    args = ap.parse_args()

    cfg = yaml.safe_load(pathlib.Path(args.config).read_text(encoding="utf-8"))
    years = args.years or sorted(cfg["years"])
    unknown = [y for y in years if y not in cfg["years"]]
    if unknown:
        raise SystemExit(f"Error: years {unknown} are not in {args.config}")
    conv = Converter(cfg)
    jobs = [Job(cfg, pathlib.Path(args.archive), y, conv) for y in years]
    last = STAGES.index(args.stage) if args.stage != "all" else len(STAGES) - 1
    forced = args.stage if args.force else None
    workers = args.workers or cfg["llm"].get("workers", 6)
    llm_box, lock = [], threading.Lock()

    def llm():                                      # created on first use (no key needed before)
        with lock:
            if not llm_box:
                llm_box.append(Llm(cfg))
            return llm_box[0]

    failed = 0
    for job in jobs:
        failed += prepare(job, conv, llm, workers, forced == "prepare")
    if failed:
        raise SystemExit("Some pages failed; rerun to retry them (finished pages are cached).")
    if last == 0:
        return
    for job in jobs:
        if forced in ("prepare", "split") or not job.grades():
            report = [f"{job}: " + ", ".join(s.path.name for k in ("uzd", "atr") for s in job.sources[k])]
            split(job, report)
            (job.split_dir() / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
            log("\n".join(report))
    if last == 1:
        return
    tasks = [(f"{job} grade {g}", lambda job=job, g=g: assemble_grade(llm(), job, g))
             for job in jobs for g in job.grades() if forced == "assemble" or not job.grade_md(g).exists()]
    if run_parallel(tasks, workers, "Assembling grades"):
        log("Some grades failed; rerun to retry them (finished grades are cached).")
    if last == 2:
        return

    for job in jobs:
        report = [f"{job}: " + ", ".join(s.path.name for k in ("uzd", "atr") for s in job.sources[k])]
        split_report = job.split_dir() / "report.txt"
        if split_report.exists():
            report += [l for l in split_report.read_text(encoding="utf-8").splitlines()[1:]
                       if "WARNING" in l or "without problems" in l]
        if not job.has_solutions:
            report.append(f"no solutions available: every solution is the placeholder "
                          f"'{cfg['no_solution_text']}'")
        checks = []
        finalize(job, report, checks)
        comments = [(g, c) for g in job.grades() for c in job.info(g).get("comments", [])]
        if comments:
            report.append("")
            report.append("Reviewers' comments in the draft solutions (left out of content_lv.md):")
            report += [f"  grade {g}: {c}" for g, c in comments]
        if job.draft:
            lines = statement_report(job)
            if lines:
                report.append("")
                report.append("Problem statements: authoritative problems file vs the draft (the "
                              "solutions were matched by content; check that they fit the final wording):")
                report += lines
        notes = cfg["years"][job.year].get("notes") or []
        if notes:
            report.append("")
            report.append("Notes from the manual review of the output:")
            report += [f"  {n}" for n in notes]
        if checks:
            report.append("")
            report.append("Problems to check by hand (notes of the model):")
            report += [f"  {c}" for c in checks]
        (job.work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        log("\n".join(report))
        log(f"Wrote {job.out / cfg.get('output_md', 'content_lv.md')}\n")


if __name__ == "__main__":
    main()
