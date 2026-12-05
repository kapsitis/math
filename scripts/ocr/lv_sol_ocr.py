"""
LV.SOL archive (sources/LV.SOL.ARCHIVE/so<NN>_uzd.pdf + so<NN>_atr.pdf) -> page PNGs ->
Markdown (problembase/LV.SOL/lv-sol-<YYYY>/content_lv.md) with the figures cut out as
LV.SOL.<YYYY>.<grade>.<n>.png (problem statement) and ...<n>A.png, ...<n>B.png (solution).

Usage (from the math/ directory):
    python scripts/ocr/lv_sol_ocr.py sources/LV.SOL.ARCHIVE so38 [so39 ...] [options]
    python scripts/ocr/lv_sol_ocr.py sources/LV.SOL.ARCHIVE --all --skip so70

Options:
    --config FILE   default: lv_sol.yaml next to this script
    --stage S       render | ocr | assemble | figures | all (default: all; every stage
                    runs the earlier ones that are not cached yet)
    --force         redo the given stage even if its results are cached
    --workers N     parallel requests to the cloud service (default: config llm.workers)

Pipeline (all intermediate files are in <output_dir>/work/):
  1. render    every page of both PDFs -> work/pages/<stem>_p001.png, cropped to the
               page content (margins, page numbers and the URL footer removed);
               figure candidates (clusters of vector drawings and raster images, as in
               extract_figures.py) -> work/boxes/<stem>_p001.json, and the same page
               with numbered red boxes -> work/boxes/<stem>_p001.png
  2. ocr       one request per page (the boxed PNG) -> work/ocr/<stem>_p001.md:
               faithful Markdown + LaTeX; figures are written as [[FIG <stem>-p001-3]]
               (red box 3) or [[FIG <stem>-p001-bbox-x0,y0,x1,y1]] (box given by the model)
  3. assemble  one text-only request per grade with the whole problems and solutions
               transcriptions -> work/grades/<grade>.md (problems with IDs and solutions)
  4. figures   [[FIG ...]] lines -> PNG files with the problem IDs, the <small> metadata
               placeholder before every "## Atrisinājums", content_lv.md, work/report.txt
To fix a problem by hand, edit a file in work/ocr or work/grades and rerun the later
stages (e.g. --stage figures), which reuse everything that is cached.

Optional config keys (used by lv_vol.yaml):
  file_name     PDF name pattern, e.g. '{nn}repol_{kind}.pdf' (default '<file_prefix><nn>_<kind>.pdf')
  extra_parts   parts after the main olympiad with their own ID prefix (LV.VOL: the team
                selection contest -> LV.TST.<year>.<group>.<n>); each one is assembled by one
                request into work/grades/<name>.md and appended to content_lv.md
  figures.grow_gap / grow_max   grow cut figures over nearby ink (labels the detector missed)
  kinds         a single kind (e.g. [all]) for years with ONE PDF holding problems and solutions
                (LV.TST, lv_tst.yaml); the prompts get {<kind>_file} and {<kind>_md} of every kind
  kind_texts    what each kind is, for the page prompt (default: uzd = problems, else solutions)
  grades        fixed list of "grades" (e.g. ['9_12']) instead of detecting the grade headings
A figure token edited by hand to [[FIG <stem>-p001-raw-x0,y0,x1,y1]] (0..1000 of the page PNG)
is cut exactly there, without snapping (e.g. several small figures together with their captions).
Figures the model locates itself ([[FIG x0,y0,x1,y1]]) are snapped to the PDF vector drawings
inside the estimate, then grown over nearby labels.
"""
import argparse
import concurrent.futures as cf
import json
import os
import pathlib
import re
import sys
import threading
import time
import traceback

import yaml
import pymupdf
from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pdf_ocr import OpenAIClient, PageRenderer, fill, strip_fences  # noqa: E402
from extract_figures import PageAnalyzer, touches, union  # noqa: E402

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
MATH_DIR = SCRIPT_DIR.parent.parent
FIG_RX = re.compile(r"\[\[FIG\s+([^\]]+?)\s*\]\]")
_print_lock = threading.Lock()


def log(*args):
    with _print_lock:
        print(*args, flush=True)


# ---------------------------------------------------------------- one PDF

class Pdf:
    """One PDF (problems or solutions) of a year; the attributes PageAnalyzer needs."""

    def __init__(self, year_job, kind: str, path: pathlib.Path):
        cfg = year_job.cfg
        self.job, self.kind, self.path = year_job, kind, path
        self.name, self.stem = kind, path.stem
        self.doc = pymupdf.open(path)
        self.dpi = cfg["render"]["dpi"]
        self.renderer = PageRenderer(self.doc, cfg.get("geometry", {}), self.dpi)
        self.analyzer = PageAnalyzer(self, cfg["figures"])
        self.pages = list(range(1, len(self.doc) + 1))

    def tag(self, page_no):
        return f"{self.stem}-p{page_no:03d}"

    def page_png(self, page_no):
        return self.job.work / "pages" / f"{self.stem}_p{page_no:03d}.png"

    def boxed_png(self, page_no):
        return self.job.work / "boxes" / f"{self.stem}_p{page_no:03d}.png"

    def boxes_json(self, page_no):
        return self.job.work / "boxes" / f"{self.stem}_p{page_no:03d}.json"

    def ocr_md(self, page_no):
        return self.job.work / "ocr" / f"{self.stem}_p{page_no:03d}.md"

    # -- stage 1
    def render(self, page_no, force=False):
        png, js, boxed = self.page_png(page_no), self.boxes_json(page_no), self.boxed_png(page_no)
        if png.exists() and js.exists() and boxed.exists() and not force:
            return
        for p in (png, js, boxed):
            p.parent.mkdir(parents=True, exist_ok=True)
        clip = self.renderer.clip_rect(page_no)
        pix = self.doc[page_no - 1].get_pixmap(dpi=self.dpi, clip=clip)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        # trim the white border, keep a little padding
        pad = self.job.cfg["render"].get("trim_padding", 12)
        mask = ImageOps.invert(img.convert("L")).point(lambda v: 255 if v > 10 else 0)
        bbox = mask.getbbox() or (0, 0, img.width, img.height)
        crop = (max(0, bbox[0] - pad), max(0, bbox[1] - pad),
                min(img.width, bbox[2] + pad), min(img.height, bbox[3] + pad))
        img = img.crop(crop)
        img.save(png)

        scale = self.dpi / 72
        fcfg = self.job.cfg["figures"]
        max_area = fcfg.get("max_page_fraction", 0.6) * clip.width * clip.height
        cands = []
        page = self.doc[page_no - 1]
        drawings = [tuple(d["rect"]) for d in page.get_drawings()]
        min_h = fcfg.get("min_image_only_height", 20)
        for f in self.analyzer.figures(page_no):
            if f.area > max_area:
                continue
            r = f.rect
            # inline formulas embedded as raster images (one text line high, no vector lines)
            if r[3] - r[1] < min_h and not any(
                    d[0] < r[2] and r[0] < d[2] and d[1] < r[3] and r[1] < d[3] for d in drawings):
                continue
            r = f.rect
            px = [int((r[0] - clip.x0) * scale - crop[0]), int((r[1] - clip.y0) * scale - crop[1]),
                  int((r[2] - clip.x0) * scale - crop[0]) + 1, int((r[3] - clip.y0) * scale - crop[1]) + 1]
            px = [max(0, px[0]), max(0, px[1]), min(img.width, px[2]), min(img.height, px[3])]
            if px[2] - px[0] < 4 or px[3] - px[1] < 4:
                continue
            cands.append(dict(rect_pt=list(r), box_px=px))
        cands.sort(key=lambda c: (c["box_px"][1], c["box_px"][0]))
        for i, c in enumerate(cands, 1):
            c["id"] = i
        js.write_text(json.dumps(dict(clip=list(clip), crop=list(crop), scale=scale,
                                      size=[img.width, img.height], candidates=cands), indent=1),
                      encoding="utf-8")
        boxed_img = img.copy()
        draw = ImageDraw.Draw(boxed_img)
        for c in cands:
            b = c["box_px"]
            draw.rectangle(b, outline=(230, 0, 0), width=2)
            ty = b[1] - 22 if b[1] >= 22 else b[1]
            draw.rectangle((b[0], ty, b[0] + 28, ty + 22), fill=(230, 0, 0))
            draw.text((b[0] + 5, ty + 2), str(c["id"]), fill=(255, 255, 255), font_size=18)
        boxed_img.save(boxed)

    def boxes(self, page_no):
        return json.loads(self.boxes_json(page_no).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- one year

class YearJob:
    def __init__(self, cfg, archive: pathlib.Path, nn: str):
        self.cfg = cfg
        self.nn = nn
        self.year = cfg.get("year_offset", 1950) + int(nn)
        self.school_year = f"{self.year - 1}./{self.year}."
        self.id_prefix = fill(cfg["problem_id_prefix"], year=self.year)
        self.out = pathlib.Path(fill(cfg["output_dir"], math=MATH_DIR.as_posix(), year=self.year))
        self.work = self.out / "work"
        self.pdfs = {}
        for kind in cfg["kinds"]:
            pattern = cfg.get("file_name")   # e.g. '{nn}repol_{kind}.pdf' (LV.VOL)
            name = fill(pattern, nn=nn, kind=kind) if pattern else f"{self.prefix}{nn}_{kind}.pdf"
            path = archive / name
            if not path.is_file():
                raise SystemExit(f"Error: {path} not found")
            self.pdfs[kind] = Pdf(self, kind, path)

    @property
    def prefix(self):
        return self.cfg.get("file_prefix", "so")   # so38_uzd.pdf / ro_25_uzd.pdf

    def __str__(self):
        return f"{self.id_prefix} ({self.prefix}{self.nn})"

    def tokens(self):
        """All valid figure token prefixes -> (pdf, page)."""
        return {pdf.tag(p): (pdf, p) for pdf in self.pdfs.values() for p in pdf.pages}

    def kind_md(self, kind):
        pdf = self.pdfs[kind]
        parts = []
        for p in pdf.pages:
            f = pdf.ocr_md(p)
            if not f.exists():
                raise SystemExit(f"Error: {f} is missing (run --stage ocr)")
            parts.append(f"<!-- {pdf.path.name}, page {p} -->\n" + f.read_text(encoding="utf-8").strip())
        return "\n\n".join(parts)

    def grades(self):
        if self.cfg.get("grades"):          # fixed groups, e.g. ['9_12'] (LV.TST)
            return list(self.cfg["grades"])
        override = (self.cfg.get("grades_override") or {}).get(self.year)
        if override:
            return list(override)
        text = self.main_part(self.kind_md("uzd"))
        found = []
        rx = self.cfg.get("grade_regex", r"(?<![\d.])(\d{1,2})\.\s*klase")
        lo, hi = self.cfg.get("grade_range", [4, 12])
        for m in re.finditer(rx, text):
            g = int(m.group(1))
            if lo <= g <= hi and g not in found:
                found.append(g)
        if not found:
            raise SystemExit(f"Error: {self}: no grade headings found; set grades_override")
        return sorted(found)

    def main_part(self, text):
        """The problems text before an extra part (e.g. LV.VOL team selection contest)."""
        for part in self.cfg.get("extra_parts") or []:
            m = re.search(part["detect_regex"], text)
            if m:
                text = text[:m.start()]
        return text

    def extra_parts(self):
        """Extra parts (config extra_parts) present in this year's problems file."""
        if not self.cfg.get("extra_parts"):
            return []
        text = self.kind_md("uzd")
        return [p for p in self.cfg.get("extra_parts") or [] if re.search(p["detect_regex"], text)]

    def kind_fields(self):
        """{uzd_file}, {atr_file}, ... for the prompts ({<kind>_md} is inserted separately)."""
        return {f"{k}_file": pdf.path.name for k, pdf in self.pdfs.items()}

    def insert_md(self, text):
        """Insert the transcriptions after the template is filled (they may contain braces)."""
        for k in self.pdfs:
            text = text.replace("{" + k + "_md}", self.kind_md(k))
        return text

    def grade_md(self, grade):
        """work/grades/<grade>.md, or work/grades/<name>.md for an extra part."""
        return self.work / "grades" / f"{grade}.md"


# ---------------------------------------------------------------- cloud requests

class Llm:
    def __init__(self, cfg):
        try:
            from dotenv import load_dotenv
            load_dotenv(SCRIPT_DIR.parent / ".env")
        except ImportError:
            pass
        if not os.getenv(cfg["llm"].get("api_key_env", "OPENAI_API_KEY")):
            raise SystemExit("Error: no API key (scripts/.env OPENAI_API_KEY)")
        self.client = OpenAIClient(cfg["llm"])

    def ask(self, system, user, images=(), what=""):
        for attempt in range(4):
            try:
                text = strip_fences(self.client.ask(system, user, list(images)))
                if text.strip():
                    return text
                raise RuntimeError("empty response")
            except Exception as e:  # noqa: BLE001
                if type(e).__name__ in ("AuthenticationError", "PermissionDeniedError"):
                    raise SystemExit(f"Error: the cloud service rejected the API key: {e}")
                wait = 10 * (attempt + 1)
                log(f"  {what}: {type(e).__name__}: {e} - retrying in {wait}s")
                time.sleep(wait)
        raise RuntimeError(f"{what}: no answer after 4 attempts")


def run_parallel(tasks, workers, label):
    """tasks: list of (name, callable). Errors are reported, not raised."""
    if not tasks:
        return 0
    log(f"{label}: {len(tasks)} requests, {workers} in parallel")
    failed = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(fn): name for name, fn in tasks}
        for i, fut in enumerate(cf.as_completed(futs), 1):
            name = futs[fut]
            try:
                fut.result()
                log(f"  [{i}/{len(tasks)}] {name}")
            except SystemExit:
                raise
            except Exception:  # noqa: BLE001
                failed += 1
                log(f"  [{i}/{len(tasks)}] {name} FAILED")
                traceback.print_exc()
    return failed


# ---------------------------------------------------------------- stage 2: page OCR

def ocr_page(llm, cfg, pdf: Pdf, page_no):
    p = cfg["prompts"]
    kind_text = (cfg.get("kind_texts") or {}).get(
        pdf.kind, "problems" if pdf.kind == "uzd" else "solutions")
    user = fill(p["ocr_page"], page=page_no, file=pdf.path.name, kind_text=kind_text,
                school_year=pdf.job.school_year)
    # image 1: the clean page (for reading); image 2: the same page with numbered figure boxes
    md = llm.ask(p["ocr_system"], user, [pdf.page_png(page_no), pdf.boxed_png(page_no)],
                 what=pdf.tag(page_no))
    raw = pdf.ocr_md(page_no).with_suffix(".raw.md")
    raw.parent.mkdir(parents=True, exist_ok=True)
    raw.write_text(md, encoding="utf-8")
    ids = {c["id"] for c in pdf.boxes(page_no)["candidates"]}
    tag = pdf.tag(page_no)

    def repl(m):
        body = m.group(1).replace(" ", "")
        if re.fullmatch(r"\d+(\+\d+)*", body) and all(int(n) in ids for n in body.split("+")):
            return f"[[FIG {tag}-{body}]]"
        nums = re.fullmatch(r"(\d+),(\d+),(\d+),(\d+)", body)
        if nums:
            return f"[[FIG {tag}-bbox-{body}]]"
        return f"<!-- FIG? {m.group(1)} -->"
    pdf.ocr_md(page_no).write_text(FIG_RX.sub(repl, md).strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- stage 3: per grade

def example_text(cfg):
    path = pathlib.Path(fill(cfg["example_md"], math=MATH_DIR.as_posix()))
    if not path.exists():
        return ""
    text = re.sub(r"(?s)<small>.*?</small>\s*", "", path.read_text(encoding="utf-8"))
    text = text[:cfg.get("example_chars", 3500)]
    cut = text.rfind("# <lo-sample/>")
    return text[:cut].strip() if cut > 0 else text.strip()


def assemble_grade(llm, cfg, job: YearJob, grade, grades):
    p = cfg["prompts"]
    user = fill(p["assemble_grade"], **job.kind_fields(), school_year=job.school_year,
                year=job.year, grades=", ".join(map(str, grades)), grade=grade,
                id_prefix=job.id_prefix, example=example_text(cfg))
    # the transcriptions may contain braces: insert them after the template is filled
    user = job.insert_md(user)
    md = llm.ask(p["assemble_system"], user, what=f"{job} grade {grade}")
    out = job.grade_md(grade)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md.strip() + "\n", encoding="utf-8")


def assemble_extra(llm, cfg, job: YearJob, part):
    """One request for a whole extra part (e.g. the LV.VOL team selection contest)."""
    p = cfg["prompts"]
    user = fill(p[part["prompt"]], **job.kind_fields(), school_year=job.school_year, year=job.year,
                id_prefix=fill(part["id_prefix"], year=job.year), example=example_text(cfg))
    user = job.insert_md(user)
    md = llm.ask(p["assemble_system"], user, what=f"{job} {part['name']}")
    out = job.grade_md(part["name"])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- stage 4: figures, final Markdown

def crop_token(job: YearJob, token: str, tokens: dict):
    """[[FIG token]] -> (PIL image, width in pt) or None."""
    m = re.fullmatch(r"(.+?-p\d{3})-(.+)", token)
    if not m or m.group(1) not in tokens:
        return None
    pdf, page = tokens[m.group(1)]
    info = pdf.boxes(page)
    img = Image.open(pdf.page_png(page)).convert("RGB")
    rest = m.group(2)
    if rest.startswith("raw-"):     # set by hand: exactly this box (0..1000), e.g. with captions
        try:
            x0, y0, x1, y1 = (int(v) for v in rest[4:].split(","))
        except ValueError:
            return None
        part = img.crop((img.width * x0 // 1000, img.height * y0 // 1000,
                         img.width * x1 // 1000 + 1, img.height * y1 // 1000 + 1))
        mask = ImageOps.invert(part.convert("L")).point(lambda v: 255 if v > 10 else 0)
        if mask.getbbox():
            part = part.crop(mask.getbbox())
        return part, part.width / info["scale"]
    if rest.startswith("bbox-"):
        try:
            x0, y0, x1, y1 = (int(v) for v in rest[5:].split(","))
        except ValueError:
            return None
        box = (img.width * x0 // 1000, img.height * y0 // 1000,
               img.width * x1 // 1000 + 1, img.height * y1 // 1000 + 1)
        if box[2] - box[0] < 5 or box[3] - box[1] < 5:
            return None
        snapped = snap_bbox(job, pdf, page, info, box)
        if snapped:
            r = snapped
            pad = job.cfg["figures"].get("padding", 4)
            clip, crop, s = info["clip"], info["crop"], info["scale"]
            box = (int((r[0] - pad - clip[0]) * s - crop[0]), int((r[1] - pad - clip[1]) * s - crop[1]),
                   int((r[2] + pad - clip[0]) * s - crop[0]) + 1,
                   int((r[3] + pad - clip[1]) * s - crop[1]) + 1)
            box = (max(0, box[0]), max(0, box[1]), min(img.width, box[2]), min(img.height, box[3]))
            # labels that are not separate text lines (a row "1234  A  5678"): grow the box
            # while there is ink closer than ~6 pt, at most 10% beyond the model's estimate
            mx, my = (x1 - x0) * img.width // 10000, (y1 - y0) * img.height // 10000
            limit = (img.width * x0 // 1000 - mx, img.height * y0 // 1000 - my,
                     img.width * x1 // 1000 + mx, img.height * y1 // 1000 + my)
            box = grow_to_whitespace(img, box, limit, gap=int(6 * s),
                                     blocked=text_lines_px(pdf, page, info))
            return img.crop(box), (box[2] - box[0]) / s
        part = img.crop(box)
        mask = ImageOps.invert(part.convert("L")).point(lambda v: 255 if v > 10 else 0)
        if mask.getbbox():
            part = part.crop(mask.getbbox())
        return part, part.width / info["scale"]
    cands = {c["id"]: c for c in info["candidates"]}
    try:
        chosen = [cands[int(n)] for n in rest.split("+")]
    except (KeyError, ValueError):
        return None
    r = union([c["rect_pt"] for c in chosen])
    pad = job.cfg["figures"].get("padding", 4)
    clip, crop, s = info["clip"], info["crop"], info["scale"]
    box = (int((r[0] - pad - clip[0]) * s - crop[0]), int((r[1] - pad - clip[1]) * s - crop[1]),
           int((r[2] + pad - clip[0]) * s - crop[0]) + 1, int((r[3] + pad - clip[1]) * s - crop[1]) + 1)
    box = (max(0, box[0]), max(0, box[1]), min(img.width, box[2]), min(img.height, box[3]))
    fcfg = job.cfg["figures"]
    if fcfg.get("grow_gap"):    # labels the detector missed (a "C" just beyond the box)
        m = int(fcfg.get("grow_max", 15) * s)
        box = grow_to_whitespace(img, box, (box[0] - m, box[1] - m, box[2] + m, box[3] + m),
                                 gap=int(fcfg["grow_gap"] * s), blocked=text_lines_px(pdf, page, info))
        return img.crop(box), (box[2] - box[0]) / s
    return img.crop(box), r[2] - r[0] + 2 * pad


def snap_bbox(job: YearJob, pdf: Pdf, page_no, info, box_px):
    """A figure box estimated by the model (px of the page PNG) -> the union (pt) of the
    PDF vector drawings and raster images inside it plus their short text labels, or None
    if there are none (e.g. a scanned page). The model's estimates are often a little off:
    they cut off a row of the figure or include the caption and the next text line."""
    clip, crop, s = info["clip"], info["crop"], info["scale"]
    to_pt = lambda x, y: ((x + crop[0]) / s + clip[0], (y + crop[1]) / s + clip[1])  # noqa: E731
    bx0, by0 = to_pt(box_px[0], box_px[1])
    bx1, by1 = to_pt(box_px[2], box_px[3])
    # tolerate an estimate that is too small by 10% of its size on every side
    mx, my = 0.1 * (bx1 - bx0), 0.1 * (by1 - by0)
    area = (bx0 - mx, by0 - my, bx1 + mx, by1 + my)
    page = pdf.doc[page_no - 1]
    items = [rotated(page, d["rect"]) for d in page.get_drawings()]
    items += [rotated(page, i["bbox"]) for i in page.get_image_info()]
    inside = [r for r in items
              if r[0] >= area[0] and r[1] >= area[1] and r[2] <= area[2] and r[3] <= area[3]
              and (r[2] - r[0]) + (r[3] - r[1]) > 1]
    if not inside:
        return None
    u = union(inside)
    c = job.cfg["figures"].get("cluster", {})
    an = pdf.analyzer
    ignore = re.compile(c.get("ignore_text_regex", r"^[\s.…]+$"))
    labels = [rotated(page, b) for b, text in an.lines(page_no)
              if abs(rotated(page, b)[2] - rotated(page, b)[0]) <= c.get("label_max_width", 45)
              and not ignore.match(text) and not an.caption_rx.match(text)]
    for _ in range(3):          # labels next to labels ("1234" above an arrow)
        near = [b for b in labels if touches(u, b, c.get("label_margin", 8))]
        new = union([u] + near) if near else u
        if tuple(new) == tuple(u):
            break
        u = new
    return (max(u[0], clip[0]), max(u[1], clip[1]), min(u[2], clip[2]), min(u[3], clip[3]))


def rotated(page, r):
    """A rect of the unrotated page (text, drawings) -> coordinates of the displayed page."""
    if not page.rotation:
        return tuple(r)
    return tuple(pymupdf.Rect(r) * page.rotation_matrix)


PROSE_RX = re.compile(r"[^\W\d_]{3,}")


def text_lines_px(pdf: Pdf, page_no, info):
    """Boxes (px of the page PNG) of text lines that are not figure labels: prose (two or
    more words of 3+ letters) and figure captions."""
    clip, crop, s = info["clip"], info["crop"], info["scale"]
    out = []
    page = pdf.doc[page_no - 1]
    for b, text in pdf.analyzer.lines(page_no):
        b = rotated(page, b)
        if len(PROSE_RX.findall(text)) >= 2 or pdf.analyzer.caption_rx.match(text):
            out.append((int((b[0] - clip[0]) * s - crop[0]) - 1, int((b[1] - clip[1]) * s - crop[1]) - 1,
                        int((b[2] - clip[0]) * s - crop[0]) + 2, int((b[3] - clip[1]) * s - crop[1]) + 2))
    return out


def grow_to_whitespace(img, box, limit, gap, blocked=()):
    """Move every edge of box (px) outwards while there is ink within `gap` px beyond it
    (inside the current extent of the other axis), but not beyond `limit`. Ink inside the
    `blocked` boxes (text lines) does not count."""
    import numpy as np
    ink = np.asarray(img.convert("L")) < 160
    if blocked:
        ink = ink.copy()
        for bx0, by0, bx1, by1 in blocked:
            ink[max(0, by0):max(0, by1), max(0, bx0):max(0, bx1)] = False
    h, w = ink.shape
    x0, y0, x1, y1 = box
    lx0, ly0, lx1, ly1 = max(0, limit[0]), max(0, limit[1]), min(w, limit[2]), min(h, limit[3])
    changed = True
    while changed:
        changed = False
        start = max(ly0, y0 - gap)
        band = ink[start:y0, x0:x1]                       # above
        if y0 > ly0 and band.any():
            y0 = max(ly0, start + int(np.argmax(band.any(axis=1))) - 2); changed = True
        band = ink[y1:min(ly1, y1 + gap), x0:x1]          # below
        if y1 < ly1 and band.any():
            y1 = min(ly1, y1 + int(np.nonzero(band.any(axis=1))[0].max()) + 3); changed = True
        start = max(lx0, x0 - gap)
        band = ink[y0:y1, start:x0]                       # left
        if x0 > lx0 and band.any():
            x0 = max(lx0, start + int(np.argmax(band.any(axis=0))) - 2); changed = True
        band = ink[y0:y1, x1:min(lx1, x1 + gap)]          # right
        if x1 < lx1 and band.any():
            x1 = min(lx1, x1 + int(np.nonzero(band.any(axis=0))[0].max()) + 3); changed = True
    # the padding may reach into a text line just above or below the figure: cut it off
    for bx0, by0, bx1, by1 in blocked:
        if bx0 < x1 and x0 < bx1 and by0 < y1 and y0 < by1:
            if by0 < y0 and by1 < y1:
                y0 = by1
            elif by1 > y1 and by0 > y0:
                y1 = by0
    return x0, y0, x1, y1


def side_by_side(images, gap=30):
    h = max(i.height for i in images)
    w = sum(i.width for i in images) + gap * (len(images) - 1)
    out = Image.new("RGB", (w, h), "white")
    x = 0
    for i in images:
        out.paste(i, (x, (h - i.height) // 2))
        x += i.width + gap
    return out


def width_attr(cfg, width_pt):
    f = cfg["figures"]
    px = round(width_pt * f.get("width_px_per_pt", 1.3) / 50) * 50
    return max(f.get("min_width_px", 100), min(f.get("max_width_px", 500), px))


def finalize(job: YearJob, grades, report: list):
    cfg = job.cfg
    tokens = job.tokens()
    meta = cfg["metadata_block"].rstrip("\n")
    for old in job.out.glob(f"{job.id_prefix}.*.png"):
        old.unlink()
    blocks_out = []
    for g in grades:
        f = job.grade_md(g)
        if not f.exists():
            report.append(f"grade {g}: MISSING {f.name}")
            continue
        text = f.read_text(encoding="utf-8")
        blocks = re.split(r"(?m)^(?=# <lo-sample/>)", text)
        blocks = [b for b in blocks if b.startswith("# <lo-sample/>")]
        expected = [f"{job.id_prefix}.{g}.{i}" for i in range(1, len(blocks) + 1)]
        ids = [b.splitlines()[0].replace("# <lo-sample/>", "").strip() for b in blocks]
        line = f"grade {g}: {len(blocks)} problems"
        if ids != expected:
            line += f"  WARNING: IDs {ids}"
        if len(blocks) not in (3, 5):
            line += "  WARNING: unusual number of problems"
        report.append(line)
        for pid, block in zip(ids, blocks):
            blocks_out.append(finalize_problem(job, pid, block, tokens, meta, report))
    for part in job.extra_parts():
        prefix = fill(part["id_prefix"], year=job.year)
        for old in job.out.glob(f"{prefix}.*.png"):
            old.unlink()
        f = job.grade_md(part["name"])
        if not f.exists():
            report.append(f"{part['name']}: MISSING {f.name}")
            continue
        blocks = re.split(r"(?m)^(?=# <lo-sample/>)", f.read_text(encoding="utf-8"))
        blocks = [b for b in blocks if b.startswith("# <lo-sample/>")]
        ids = [b.splitlines()[0].replace("# <lo-sample/>", "").strip() for b in blocks]
        id_rx = re.compile(re.escape(prefix) + r"\.\d{1,2}(_\d{1,2})?\.\d{1,2}")
        bad = [i for i in ids if not id_rx.fullmatch(i)]
        dup = sorted({i for i in ids if ids.count(i) > 1})
        groups = {}
        for i in ids:
            groups.setdefault(i.rsplit(".", 1)[0].removeprefix(prefix + "."), []).append(i)
        line = f"{part['name']}: {len(blocks)} problems, groups " + ", ".join(
            f"{g}:{len(v)}" for g, v in groups.items())
        if bad or dup:
            line += f"  WARNING: bad IDs {bad} duplicates {dup}"
        report.append(line)
        for pid, block in zip(ids, blocks):
            blocks_out.append(finalize_problem(job, pid, block, tokens, meta, report))
    md ="\n\n\n".join(b.strip() for b in blocks_out) + "\n"
    (job.out / cfg.get("output_md", "content_lv.md")).write_text(md, encoding="utf-8")


def finalize_problem(job, pid, block, tokens, meta, report):
    cfg = job.cfg
    # the first solution heading ("## Atrisinājums", or "## Atrisinājums-1" in LV.NOL);
    # later headings ("## Atrisinājums-2") stay inside the solution text
    hm = re.search(cfg.get("solution_heading_regex", r"^## Atrisinājums[ \t]*$"), block, flags=re.M)
    if hm:
        head, heading, sol = block[:hm.start()], hm.group(0).strip(), block[hm.end():]
    else:
        head, heading = block, cfg.get("solution_heading", "## Atrisinājums")
        sol = "\n\n<!-- TODO: atrisinājums nav atrasts -->\n"
        report.append(f"  {pid}: no '{heading}' heading")
    if "TODO: atrisinājums nav atrasts" in sol:
        report.append(f"  {pid}: no solution found")

    # statement: all figures in one PNG at the place of the first one
    figs = [(m, crop_token(job, m.group(1), tokens)) for m in FIG_RX.finditer(head)]
    good = [(m, c) for m, c in figs if c]
    for m, c in figs:
        if not c:
            report.append(f"  {pid}: bad figure reference [[FIG {m.group(1)}]]")
    if good:
        img = side_by_side([c[0] for _, c in good]) if len(good) > 1 else good[0][1][0]
        img.save(job.out / f"{pid}.png")
        width = width_attr(cfg, sum(c[1] for _, c in good))
        first = good[0][0].group(0)
        head = head.replace(first, f"![]({pid}.png){{ width={width}px }}", 1)
    head = FIG_RX.sub(lambda m: "" if any(m.group(0) == g[0].group(0) for g in good)
                      else f"<!-- FIG? {m.group(1)} -->", head)

    # solution: one PNG per figure, A, B, C, ...
    letters = iter("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    def repl(m):
        c = crop_token(job, m.group(1), tokens)
        if not c:
            report.append(f"  {pid}: bad figure reference [[FIG {m.group(1)}]] in the solution")
            return f"<!-- FIG? {m.group(1)} -->"
        name = f"{pid}{next(letters)}.png"
        c[0].save(job.out / name)
        return f"![]({name}){{ width={width_attr(cfg, c[1])}px }}"
    sol = FIG_RX.sub(repl, sol)
    # figure numbers are plain text: "$25.3.$ zīm." -> "25.3. zīm."
    caption_fix = (r"\$\s*(\d+(?:\.\s*\d+)*\.?)\s*\$(\s*(?:zīm|att))", r"\1\2")
    head, sol = re.sub(*caption_fix, head), re.sub(*caption_fix, sol)
    head = re.sub(r"\n{3,}", "\n\n", head.rstrip()) + "\n\n"
    sol = re.sub(r"\n{3,}", "\n\n", sol.strip("\n"))
    return f"{head}{meta}\n\n{heading}\n\n{sol.strip()}\n"


# ---------------------------------------------------------------- main

STAGES = ["render", "ocr", "assemble", "figures"]


def main(default_config="lv_sol.yaml", description="LV.SOL archive PDFs -> content_lv.md + figures"):
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument("archive")
    ap.add_argument("names", nargs="*", help="so38 so39 ... / ro_25 ro_26 ... (or 38, 1988)")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--skip", nargs="*", default=[])
    ap.add_argument("--config", default=str(SCRIPT_DIR / default_config))
    ap.add_argument("--stage", choices=STAGES + ["all"], default="all")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--workers", type=int)
    args = ap.parse_args()

    cfg = yaml.safe_load(pathlib.Path(args.config).read_text(encoding="utf-8"))
    archive = pathlib.Path(args.archive)
    rx = re.compile(cfg["file_regex"])
    available = sorted({m.group(1) for f in archive.iterdir() if (m := rx.match(f.name))})

    prefix = cfg.get("file_prefix", "so")

    def norm(n):
        if cfg.get("file_name"):          # '26repol' / '26' / '1976' -> '26'
            n = re.search(r"\d+", str(n)).group(0)
        n = str(n).lower().removeprefix(prefix).removeprefix(prefix.rstrip("_"))
        return f"{int(n) - cfg.get('year_offset', 1950):02d}" if len(n) == 4 else n
    names = available if args.all else [norm(n) for n in args.names]
    names = [n for n in names if n not in {norm(s) for s in args.skip}]
    if not names:
        raise SystemExit(f"Nothing to do: give {prefix}<NN> names or --all")
    jobs = [YearJob(cfg, archive, n) for n in names]
    last = STAGES.index(args.stage) if args.stage != "all" else len(STAGES) - 1
    forced = args.stage if args.force else None
    workers = args.workers or cfg["llm"].get("workers", 6)

    # 1. render
    for job in jobs:
        for pdf in job.pdfs.values():
            for p in pdf.pages:
                pdf.render(p, force=forced in ("render",))
        log(f"{job}: pages rendered -> {job.work / 'pages'}")
    if last == 0:
        return

    llm = Llm(cfg)
    # 2. ocr
    tasks = []
    for job in jobs:
        for pdf in job.pdfs.values():
            for p in pdf.pages:
                if forced == "ocr" or not pdf.ocr_md(p).exists():
                    tasks.append((pdf.tag(p), lambda pdf=pdf, p=p: ocr_page(llm, cfg, pdf, p)))
    if run_parallel(tasks, workers, "OCR of pages"):
        log("Some pages failed; rerun to retry them (cached pages are skipped).")
        return
    if last == 1:
        return

    # 3. assemble
    tasks, year_grades = [], {}
    for job in jobs:
        grades = job.grades()
        year_grades[job.year] = grades
        log(f"{job}: grades {grades}")
        for g in grades:
            if forced == "assemble" or not job.grade_md(g).exists():
                tasks.append((f"{job} grade {g}",
                              lambda job=job, g=g, gs=grades: assemble_grade(llm, cfg, job, g, gs)))
        for part in job.extra_parts():
            log(f"{job}: extra part {part['name']}")
            if forced == "assemble" or not job.grade_md(part["name"]).exists():
                tasks.append((f"{job} {part['name']}",
                              lambda job=job, part=part: assemble_extra(llm, cfg, job, part)))
    if run_parallel(tasks, workers, "Assembling grades"):
        log("Some grades failed; rerun to retry them.")
    if last == 2:
        return

    # 4. figures + content_lv.md
    for job in jobs:
        report = [f"{job}: " + ", ".join(pdf.path.name for pdf in job.pdfs.values())]
        finalize(job, year_grades[job.year], report)
        (job.work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        log("\n".join(report))
        log(f"Wrote {job.out / cfg.get('output_md', 'content_lv.md')}\n")


if __name__ == "__main__":
    main()
