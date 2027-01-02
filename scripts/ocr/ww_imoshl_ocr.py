"""
IMO shortlists (sources/WW.IMOSHL.ARCHIVE/IMO-<YYYY>-shortlist.pdf) -> page PNGs -> Markdown
(problembase/WW.IMO/ww-imoshl-<YYYY>/content_en.md) with figures WW.IMOSHL.<YYYY>.<label>A.png, ...B.png.

Usage (from the math/ directory):
    python scripts/ocr/ww_imoshl_ocr.py 2007 2008            # some years
    python scripts/ocr/ww_imoshl_ocr.py --all --skip 2022
Options:
    --stage render|ocr|build   stop after this stage (default: build)
    --pages 14,45              only these pages (render and ocr)
    --force                    redo the OCR even if it is cached
    --out-dir DIR              write content_en.md and figures there instead of the problembase

Stages (intermediate files in <output_dir>/work/):
  1. render  pages cropped without headers/footers, figure candidates in red boxes
  2. ocr     one cloud request per page -> work/ocr/*.md. Edit these files to fix a problem by
             hand, then rerun (cached pages are not sent again).
  3. build   no cloud calls: joins the pages, splits them into problems and solutions, numbers the
             solutions, cuts the figures and adds the <small> metadata. The questionType and
             answer of every problem come from ww_imoshl_meta.yaml. Problems found are
             listed in work/report.txt.
"""
import argparse
import json
import pathlib
import re
import sys
import threading

import yaml
from PIL import Image, ImageOps

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pdf_ocr  # noqa: E402
from pdf_ocr import fill  # noqa: E402
from lv_sol_ocr import (FIG_RX, MATH_DIR, SCRIPT_DIR, Llm, YearJob, crop_token,  # noqa: E402
                        log, run_parallel, snap_bbox, text_lines_px)

ARCHIVE = MATH_DIR / "sources" / "WW.IMOSHL.ARCHIVE"
DOMAINS = {"A": "Alg", "C": "Comb", "G": "Geom", "N": "NT"}
PROVE = ("QTY_Prove", "QTY_ProveExistence", "QTY_ProveUniversal")
USAGE = {"in": 0, "out": 0, "requests": 0}
_lock = threading.Lock()


class UsageClient(pdf_ocr.OpenAIClient):
    """Adds reasoning_effort and counts the tokens."""

    def __init__(self, cfg):
        super().__init__(cfg)
        create = self.client.chat.completions.create

        def counted(**kw):
            if cfg.get("reasoning_effort"):
                kw["reasoning_effort"] = cfg["reasoning_effort"]
            r = create(**kw)
            with _lock:
                USAGE["in"] += r.usage.prompt_tokens
                USAGE["out"] += r.usage.completion_tokens
                USAGE["requests"] += 1
            if r.choices[0].finish_reason == "length":
                raise RuntimeError("answer cut off")
            return r
        self.client.chat.completions.create = counted


def content_pages(job):
    """Pages with solutions that are not blank."""
    pdf = job.pdfs["all"]
    first = job.cfg["first_page"][job.year]
    out = []
    for p in pdf.pages:
        page = pdf.doc[p - 1]
        text = page.get_text("text", clip=pdf.renderer.clip_rect(p)).strip()
        if p < first or p in job.cfg["skip_pages"].get(job.year, []) or "intentionally left blank" in text:
            continue
        if len(text) < job.cfg["min_page_chars"] and not page.get_drawings() and not page.get_images():
            continue
        out.append(p)
    return out


def ocr_page(llm, cfg, pdf, p):
    pr = cfg["prompts"]
    ids = {c["id"] for c in pdf.boxes(p)["candidates"]}
    user = fill(pr["ocr_page"], page=p, file=pdf.path.name,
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
    f.write_text(FIG_RX.sub(repl, md).strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- figures

def page_ink(pdf, p, gap, _cache={}):
    """Parts of the ink of a page PNG that are more than `gap` pt apart (labels, slices)."""
    key = (pdf.path.name, p, gap)
    if key not in _cache:
        import numpy as np
        from scipy import ndimage
        if len(_cache) > 8:
            _cache.clear()
        ink = np.asarray(Image.open(pdf.page_png(p)).convert("L")) < 190
        r = max(1, round(gap / 2 * pdf.boxes(p)["scale"]))
        grown = ndimage.maximum_filter(ink, size=2 * r + 1)
        lab, _ = ndimage.label(grown)
        lab = lab * ink
        _cache[key] = lab, ndimage.find_objects(lab)
    return _cache[key]


def figure_box(job, pdf, p, token):
    """First estimate (px of the page PNG) of '2', '1+2' (red boxes) or 'bbox-x0,y0,x1,y1'."""
    info = pdf.boxes(p)
    w, h = info["size"]
    clip, crop, s = info["clip"], info["crop"], info["scale"]
    if token.startswith("bbox-"):
        x0, y0, x1, y1 = (int(v) for v in token[5:].split(","))
        box = (w * x0 // 1000, h * y0 // 1000, w * x1 // 1000, h * y1 // 1000)
        r = snap_bbox(job, pdf, p, info, box)
        if not r:
            return box
        b = ((r[0] - clip[0]) * s - crop[0], (r[1] - clip[1]) * s - crop[1],
             (r[2] - clip[0]) * s - crop[0], (r[3] - clip[1]) * s - crop[1])
        # drawings may have much larger bounding boxes than what is visible: stay near the estimate
        m = 12 * s
        return (max(b[0], box[0] - m), max(b[1], box[1] - m), min(b[2], box[2] + m), min(b[3], box[3] + m))
    chosen = [c["box_px"] for c in info["candidates"] if str(c["id"]) in token.split("+")]
    return (min(b[0] for b in chosen), min(b[1] for b in chosen), max(b[2] for b in chosen), max(b[3] for b in chosen))


def cut_figure(job, pdf, token, notes=None):
    """[[FIG token]] -> image. The estimated box is replaced by the connected parts of the page that lie
    mostly inside it, so that labels are not clipped and lines of text next to the figure are left out."""
    m = re.fullmatch(r"(.+?)-p(\d{3})-(.+)", token)
    if not m:
        return None
    p, rest = int(m.group(2)), m.group(3)
    if rest.startswith("raw-"):
        c = crop_token(job, token, job.tokens())
        return c and c[0]
    import numpy as np
    box = figure_box(job, pdf, p, rest)
    bx = tuple(slice(max(0, int(a)), int(b)) for a, b in ((box[1], box[3]), (box[0], box[2])))
    info = pdf.boxes(p)
    prose = np.zeros((info["size"][1], info["size"][0]), bool)
    for q in text_lines_px(pdf, p, info):
        prose[max(0, q[1]):q[3], max(0, q[0]):q[2]] = True
    # a smaller gap separates drawings that are printed close to the text
    for gap in (6, 4, 2.5, 1.5, 0.8):
        r = cut_parts(pdf, p, box, gap)
        if r is None:
            continue
        img, kept = r
        want = (page_ink(pdf, p, gap)[0] > 0) & ~prose
        if (kept & want)[bx].sum() >= 0.9 * want[bx].sum():
            return img
    if notes is not None:
        notes.append(f"cut by box: {token}")
    return crop_token(job, token, job.tokens())[0]


def cut_parts(pdf, p, box, gap):
    """-> (image, mask of the kept ink) or None."""
    x0, y0, x1, y1 = box
    lab, objs = page_ink(pdf, p, gap)
    s = pdf.boxes(p)["scale"]
    keep = []
    for n, o in enumerate(objs, 1):
        if o is None:
            continue
        ys, xs = o
        ox = max(0, min(x1, xs.stop) - max(x0, xs.start))
        oy = max(0, min(y1, ys.stop) - max(y0, ys.start))
        size = (xs.stop - xs.start) * (ys.stop - ys.start)
        if size > 2 and ox * oy >= 0.55 * size:
            keep.append((n, xs.start, ys.start, xs.stop, ys.stop))
    if not keep:
        return None
    main = max(keep, key=lambda k: (k[3] - k[1]) * (k[4] - k[2]))
    lines = [(b, t) for b, t in pdf.analyzer.lines(p)]
    clip, crop = pdf.boxes(p)["clip"], pdf.boxes(p)["crop"]

    def is_text(k):
        """A caption, a formula or words just above or below the drawing."""
        if k[4] - k[2] > 18 * s or not (k[4] <= main[2] or k[2] >= main[4]):
            return False
        txt = " ".join(t for b, t in lines
                       if k[1] - 3 <= ((b[0] + b[2]) / 2 - clip[0]) * s - crop[0] <= k[3] + 3
                       and k[2] - 3 <= ((b[1] + b[3]) / 2 - clip[1]) * s - crop[1] <= k[4] + 3)
        return bool(re.search(r"Fig|Diagram|Picture|[a-z]{2,} [a-z]{2,}| [=“≤] ", txt))
    keep = [k for k in keep if k is main or not is_text(k)]
    b = (min(k[1] for k in keep), min(k[2] for k in keep), max(k[3] for k in keep), max(k[4] for k in keep))
    import numpy as np
    pad = round(3 * s)
    img = np.asarray(Image.open(pdf.page_png(p)).convert("RGB")).copy()
    yy, xx = slice(max(0, b[1] - pad), b[3] + pad), slice(max(0, b[0] - pad), b[2] + pad)
    part, plab = img[yy, xx], lab[yy, xx]
    part[(plab > 0) & ~np.isin(plab, [k[0] for k in keep])] = 255     # pieces of neighbouring text
    return Image.fromarray(part), np.isin(lab, [k[0] for k in keep])


# ---------------------------------------------------------------- build

def join_pages(texts):
    """Joins page transcriptions; a paragraph broken by a page end becomes one paragraph."""
    out = ""
    for t in texts:
        t = t.strip()
        if not t:
            continue
        if out:
            last = out.rstrip().rsplit("\n\n", 1)[-1]
            broken = (re.match(r"[a-z]", t) or not re.search(r"([.!?:;]\)?|\$\$|\]\]|-->|\|)[*_)\"'’”]*$", last)
                      or re.search(r"[,;]$", last))
            broken = broken and not re.match(r"(#|\[\[|\$\$|\* |\|)", t) and not re.match(r"(#|\[\[|\|)", last) \
                and not last.endswith("$$")
            out += " " if broken else "\n\n"
        out += t
    return out


def number_solutions(text, pid, report):
    """'## Solution B.' -> '## Solution-2'. Headings are numbered in their order."""
    n, labels = 0, []

    def repl(m):
        nonlocal n
        n += 1
        label = m.group(1).strip(" .:")
        labels.append(label)
        # a printed heading that says more ("Solution 2 (Inversion)") is kept as a line of its own
        plain = re.fullmatch(r"(Solution( \d+(\.0)?)?|(First|Second|Third|Fourth|Fifth) solution)", label)
        return f"## Solution-{n}" + ("" if plain else f"\n\n*{label}.*")
    text = re.sub(r"(?m)^## (.*)$", repl, text)
    want = [f"Solution {i}" for i in range(1, n + 1)]
    if labels != want and labels != ["Solution"]:
        report.append(f"{pid}: solution headings {labels}")
    return text, n


def check_text(text, pid, report):
    if text.count("$$") % 2:
        report.append(f"{pid}: odd number of $$")
    rest = re.sub(r"(?s)\$\$.*?\$\$", "", text).replace("\\$", "")
    for par in rest.split("\n\n"):
        if par.count("$") % 2:
            report.append(f"{pid}: odd number of $ in: {par[:90]}")
    for a in ("aligned", "array", "cases", "pmatrix"):
        if text.count(f"\\begin{{{a}}}") != text.count(f"\\end{{{a}}}"):
            report.append(f"{pid}: unbalanced {a}")
    if "FIG?" in text:
        report.append(f"{pid}: bad figure reference")
    if "\ufffd" in text:
        report.append(f"{pid}: undecodable character")


def label_id(pid):
    """WW.IMOSHL.2019.G4 -> 2019.G4"""
    return pid[len("WW.IMOSHL."):]


def split_head(head):
    """Text before the first solution -> (statement, answer, common preamble, editorial remarks).

    The printed answer and the preamble ("### Common remarks", or a hand-written [[REMARK]]
    line) are needed in every solution. Editorial remarks ("### Comment", [[EDITORIAL]])
    only talk about the problem; they stay between the metadata and the first solution.
    """
    rx = r"(?m)^(?=\*\*Answer|###|\[\[(?:REMARK|EDITORIAL)\]\])"
    statement, *blocks = re.split(rx, head)
    answer, preamble, editorial = [], [], []
    for b in blocks:
        text = re.sub(r"^(?:\[\[\w+\]\]|### Common remarks?\.?[ \t]*$|\*\*Preamble\.\*\*)\s*", "", b.strip(), flags=re.M)
        text = re.sub(r"^\*\*Preamble\.\*\*\s*", "", text).strip()
        if b.startswith("**Answer"):
            answer.append(text)
        elif b.startswith(("### Common", "[[REMARK")):
            preamble.append(text)
        else:
            editorial.append(text)
    editorial = "".join(x + "\n\n" for x in editorial if x)
    return statement, "\n\n".join(answer), "\n\n".join(x for x in preamble if x), editorial


def share_preamble(sol, answer, preamble, answer_once=False):
    """Repeats the answer and the **Common Preamble** under every '## Solution-N'."""
    parts = re.split(r"(?m)^(## Solution-\d+)$", sol)
    bodies = [parts[0]] + parts[2::2]
    for i, body in enumerate(bodies):
        body = body.strip()
        # the printed heading, if it says more than the number, stays on top
        m = re.match(r"\*Solution[^\n]*\*(?=\n)", body)
        title, body = (m.group(0), body[m.end():].strip()) if m else ("", body)
        ans = "" if (answer_once and i) or body.startswith("**Answer") else answer
        pre = f"**Common Preamble**\n\n{preamble}" if preamble else ""
        # where the preamble ends and the solution itself begins
        body = f"**Solution.** {body}" if pre and re.match(r"[A-Za-z$(“]", body) else body
        bodies[i] = "\n\n".join(x for x in (title, ans, pre, body) if x)
    out = bodies[0]
    for h, body in zip(parts[1::2], bodies[1:]):
        out += f"\n\n{h}\n\n{body}"
    return out


def mark_rubrics(text):
    """(a), a), **Part (a).** -> **(A)** at the start of a paragraph, (a) -> (A) elsewhere."""
    def sub(t):
        up = lambda m: f"**({m.group(1).upper()})**"
        t = re.sub(r"(?m)^(?:\*\*Part )?\(?([ab])\)(?:\.?\*\*)?(?=\s)", up, t)
        t = re.sub(r"(?<=outline\)\. )\(([ab])\)", up, t)
        t = re.sub(r"\b([Pp]art |Comment )\(?([ab])\)", lambda m: f"{m.group(1)}({m.group(2).upper()})", t)
        return re.sub(r"(?<!Figure \d )(?<!Figure \d)(?<![\w*–(])\(([ab])\)", lambda m: f"({m.group(1).upper()})", t)
    # formulas and image links are left alone
    return "".join(x if i % 2 else sub(x) for i, x in enumerate(
        re.split(r"(\$\$.*?\$\$|\$[^$]*\$|!\[.*?\]\(.*?\))", text, flags=re.S)))


def build(job, meta, out, report):
    pdf = job.pdfs["all"]
    text = join_pages(pdf.ocr_md(p).read_text(encoding="utf-8") for p in content_pages(job))
    parts = re.split(r"(?m)^# ([ACGN]\d{1,2})\.?[ \t]*$", text)
    if parts[0].strip():
        report.append(f"text before the first problem: {parts[0].strip()[:120]!r}")
    labels = parts[1::2]
    report.append(f"{len(labels)} problems: {' '.join(labels)}")
    for d in "ACGN":
        nums = [int(x[1:]) for x in labels if x[0] == d]
        if nums != list(range(1, len(nums) + 1)):
            report.append(f"WARNING: numbering of {d}: {nums}")
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob(f"{job.id_prefix}.*.png"):
        old.unlink()
    blocks = []
    for label, body in zip(labels, parts[2::2]):
        pid = f"{job.id_prefix}.{label}"
        src = re.findall(r"\[\[SOURCE\s+(.*?)\s*\]\]", body)
        if len(src) != 1:
            report.append(f"{pid}: source {src}")
        body = re.sub(r"[ \t]*\[\[SOURCE.*?\]\][ \t]*\n?", "\n", body)
        body, n = number_solutions(body, pid, report)
        if not n:
            report.append(f"{pid}: no solution heading")
        head, sep, sol = body.partition("## Solution-1")
        head, answer, preamble, editorial = split_head(head)
        letters = iter("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

        def repl(m):
            c = cut_figure(job, pdf, m.group(1), report)
            if not c:
                report.append(f"{pid}: bad figure {m.group(0)}")
                return f"<!-- FIG? {m.group(1)} -->"
            name = f"{pid}{next(letters)}.png"
            top, bottom = job.cfg["trim_figures"].get(label_id(name[:-4]), (0, 0))
            if top or bottom:
                c = c.crop((0, top, c.width, c.height - bottom))
                ink = ImageOps.invert(c.convert("L")).point(lambda v: 255 if v > 60 else 0).getbbox()
                c = ImageOps.expand(c.crop(ink), 7, "white")
            c.save(out / name, optimize=True)
            return f"\n\n![]({name})\n\n"
        head, editorial, preamble, sol = (FIG_RX.sub(repl, x) for x in (head, editorial, preamble, sol))
        once = label_id(pid) in job.cfg["answer_once"]
        sol = share_preamble(sol, answer, preamble, once)
        rubrics = isinstance((meta.get(pid) or {}).get("type"), dict)
        if rubrics:
            head, sol = mark_rubrics(head), mark_rubrics(sol)
        m = meta.get(pid) or {}
        types = m.get("type") or ""
        types = types if isinstance(types, dict) else {"": types}
        lines = [f"* domain:{DOMAINS[label[0]]}", f"* source:{', '.join(src)}"]
        lines += [f"* questionType:{k}:{v}" if k else f"* questionType:{v}" for k, v in types.items()]
        lines.append("* responseFormat:RSP_SolutionFull")
        if m.get("answer"):
            lines.append(f"* answer:{m['answer']}")
        if meta and (not all(types.values()) or any(v not in PROVE for v in types.values()) != bool(m.get("answer"))):
            report.append(f"{pid}: incomplete metadata {m}")
        md = (f"# <lo-sample/> {pid}\n\n{head.strip()}\n\n<small>\n\n" + "\n".join(lines)
              + f"\n\n</small>\n\n{editorial}{sep or '## Solution-1'}\n\n{sol.strip()}\n")
        md = re.sub(r"\n{3,}", "\n\n", md)
        md = re.sub(r"\n\n(?=## Solution-(?!1\n))", "\n\n\n", md)
        check_text(md, pid, report)
        blocks.append(md)
    (out / job.cfg["output_md"]).write_text("\n\n\n".join(blocks), encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("years", nargs="*", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--skip", nargs="*", type=int, default=[])
    ap.add_argument("--stage", choices=["render", "ocr", "build"], default="build")
    ap.add_argument("--pages")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out-dir")
    args = ap.parse_args()
    cfg = yaml.safe_load((SCRIPT_DIR / "ww_imoshl.yaml").read_text(encoding="utf-8"))
    mf = SCRIPT_DIR / "ww_imoshl_meta.yaml"
    meta = yaml.safe_load(mf.read_text(encoding="utf-8")) if mf.exists() else {}
    years = [y for y in (sorted(cfg["first_page"]) if args.all else args.years) if y not in args.skip]
    only = {int(p) for p in args.pages.split(",")} if args.pages else None
    jobs = [YearJob(cfg, ARCHIVE, str(y)) for y in years]
    todo = []
    for job in jobs:
        pdf = job.pdfs["all"]
        pages = [p for p in content_pages(job) if not only or p in only]
        for p in pages:
            pdf.render(p)
        todo += [(pdf, p) for p in pages if args.force or not pdf.ocr_md(p).exists()]
        log(f"{job.year}: {len(pages)} pages")
    if args.stage == "render":
        return
    if todo:
        import lv_sol_ocr
        lv_sol_ocr.OpenAIClient = UsageClient
        llm = Llm(cfg)
        failed = run_parallel([(pdf.tag(p), lambda pdf=pdf, p=p: ocr_page(llm, cfg, pdf, p)) for pdf, p in todo],
                              cfg["llm"]["workers"], "ocr")
        log("usage:", json.dumps(USAGE))
        if failed:
            raise SystemExit(f"{failed} pages failed; run again")
    if args.stage == "ocr" or only:
        return
    for job in jobs:
        report = []
        out = pathlib.Path(args.out_dir) / str(job.year) if args.out_dir else job.out
        build(job, meta, out, report)
        (job.work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        log(f"== {job.year}\n  " + "\n  ".join(report))


if __name__ == "__main__":
    main()
