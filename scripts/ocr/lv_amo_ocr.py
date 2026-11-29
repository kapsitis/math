"""
LV.AMO archive (sources/LV.AMO.ARCHIVE/amo<N>uzd.doc + amo<N>atr.doc, olympiad of the year
1973 + N) -> Markdown (problembase/LV.AMO/lv-amo-<YYYY>/content_lv.md) with the embedded
images saved as LV.AMO.<YYYY>.<grade>.<n>.png (problem statement) and ...<n>A.png,
...<n>B.png (solution).

Usage (from the math/ directory):
    python scripts/ocr/lv_amo_ocr.py sources/LV.AMO.ARCHIVE amo1                 # 1974
    python scripts/ocr/lv_amo_ocr.py sources/LV.AMO.ARCHIVE --all --skip amo1    # the rest
    python scripts/ocr/lv_amo_ocr.py sources/LV.AMO.ARCHIVE 1974 --stage split   # no cloud calls

Options:
    --config FILE   default: lv_amo.yaml next to this script
    --stage S       convert | split | assemble | figures | all (default: all; every stage
                    runs the earlier ones that are not cached yet)
    --force         redo the given stage even if its results are cached
    --workers N     parallel requests to the cloud service

Unlike the scanned PDF archives (lv_sol_ocr.py), the .doc files contain real text, so there
is no page OCR. Pipeline (all intermediate files are in <output_dir>/work/):
  1. convert   LibreOffice: .doc -> work/src/<stem>.docx and <stem>.pdf;
               Pandoc: .docx -> work/pandoc/<stem>.md, embedded images -> work/media/<stem>/
               (WMF/EMF drawings rendered to PNG), every image replaced by a marker
               [[IMG <stem>-<k>]] (work/media/<stem>/images.json lists them);
               PDF pages -> work/pages/<stem>_p01.png (shown to the model) + page texts
  2. split     deterministic: the problems file is split at the grade headings ("7. klase")
               and the problem numbers ("**1.6.**" or "**1.**"), the solutions file at the
               problem numbers -> work/split/<grade>.uzd.md, <grade>.atr.md, <grade>.json
               (labels and the pages where the text is printed)
  3. assemble  one request per grade (text + page images) -> work/grades/<grade>.md with
               clean Markdown/LaTeX, problem IDs, solutions and the figure markers
  4. figures   markers -> PNG files named by problem ID, the <small> placeholder,
               content_lv.md, work/report.txt (with the <!-- CHECK --> notes of the model)

To fix something by hand, edit a file in work/split or work/grades and rerun the later
stages (e.g. --stage figures).
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

import yaml
import pymupdf
from PIL import Image, ImageOps

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pdf_ocr import fill  # noqa: E402
from lv_sol_ocr import Llm, run_parallel, log, example_text, side_by_side  # noqa: E402

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
MATH_DIR = SCRIPT_DIR.parent.parent
IMG_RX = re.compile(r"\[\[IMG\s+([A-Za-z0-9_-]+)\s*\]\]")
MARK_RX = re.compile(r"\[\[(IMG|FIG)\s+([^\]]+?)\s*\]\]")   # .doc images / PDF page figures
CHECK_RX =re.compile(r"<!--\s*CHECK:\s*(.*?)\s*-->", re.S)
# "7. klase" (Pandoc writes "7\. klase"), also "**7. klase.**" and "> **11. klase**"
GRADE_RX = re.compile(r"(?m)^(?:>\s*)?\**\s*(\d{1,2})\\?\.\s*klase\b")
# problem numbers at the start of a paragraph: "**1.6.**", "**20.17**", "**1.**"
LABEL_RX = re.compile(r"(?m)^(?:>\s*)?\*\*\s*(\d{1,2}(?:\\?\.\s*\d{1,2})?)\\?\.?[ .(]{0,4}\*\*")
LIST_RX = re.compile(r"(?m)^(?:>\s*)?(\d{1,2})\.(?:\s{2,}|\t)(?=\S)")
MD_IMAGE_RX =re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)(\{[^}]*\})?")


def norm_label(s):
    return re.sub(r"[\\\s]", "", s).rstrip(".")


def letters_only(s):
    """Lower-case letters and digits only: for finding a text snippet on a PDF page."""
    s = unicodedata.normalize("NFC", s).lower()
    return "".join(ch for ch in s if ch.isalnum())


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} failed ({r.returncode}): {r.stderr.strip()[:500]}")
    return r


# ---------------------------------------------------------------- one document

class Doc:
    def __init__(self, job, kind, path: pathlib.Path):
        self.job, self.kind, self.path = job, kind, path
        self.stem = path.stem                       # amo1uzd
        w = job.work
        self.docx = w / "src" / f"{self.stem}.docx"
        self.pdf = w / "src" / f"{self.stem}.pdf"
        self.media = w / "media" / self.stem
        self.images_json = self.media / "images.json"
        self.md = w / "pandoc" / f"{self.stem}.md"
        self.page_texts = w / "pages" / f"{self.stem}.json"

    def page_png(self, i):                          # i = 0-based page index
        return self.job.work / "pages" / f"{self.stem}_p{i + 1:02d}.png"

    def images(self):
        return json.loads(self.images_json.read_text(encoding="utf-8"))

    def texts(self):
        return json.loads(self.page_texts.read_text(encoding="utf-8"))


class YearJob:
    def __init__(self, cfg, archive: pathlib.Path, n: int):
        self.cfg, self.n = cfg, n
        self.year = cfg.get("year_offset", 1973) + n
        self.school_year = f"{self.year - 1}./{self.year % 100:02d}."
        self.id_prefix = fill(cfg["problem_id_prefix"], year=self.year)
        self.out = pathlib.Path(fill(cfg["output_dir"], math=MATH_DIR.as_posix(), year=self.year))
        self.work = self.out / "work"
        self.docs = {}
        for kind in ("uzd", "atr"):
            path = archive / f"amo{n}{kind}.doc"
            if not path.is_file():
                raise SystemExit(f"Error: {path} not found")
            self.docs[kind] = Doc(self, kind, path)

    def __str__(self):
        return f"{self.id_prefix} (amo{self.n})"

    def split_json(self, grade):
        return self.work / "split" / f"{grade}.json"

    def grade_md(self, grade):
        return self.work / "grades" / f"{grade}.md"

    def grades(self):
        f = self.work / "split" / "grades.json"
        return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []

    def problem_count(self, grade):
        return len(json.loads(self.split_json(grade).read_text(encoding="utf-8"))["labels"])

    def marker_image(self, kind, token):
        """[[IMG token]] -> (PIL image, display width in inches) or None."""
        c = load_image(self, token) if kind == "IMG" else None
        if not c:
            return None
        return c[0], c[1].get("width_in") or c[1]["pixels"][0] / 150


# ---------------------------------------------------------------- stage 1: convert

class Converter:
    def __init__(self, cfg):
        self.cfg = cfg
        self.soffice = cfg.get("soffice", "soffice")
        self.pandoc = cfg.get("pandoc", "pandoc")
        # own LibreOffice profile: works even while the user has LibreOffice open
        self.profile = pathlib.Path(tempfile.gettempdir()) / "lv_amo_ocr_lo_profile"

    def soffice_convert(self, files, fmt, outdir):
        outdir.mkdir(parents=True, exist_ok=True)
        run([self.soffice, f"-env:UserInstallation={self.profile.as_uri()}", "--headless",
             "--convert-to", fmt, "--outdir", str(outdir)] + [str(f) for f in files])

    def convert(self, job: YearJob, force=False):
        docs = list(job.docs.values())
        for fmt, attr in (("docx", "docx"), ("pdf", "pdf")):
            todo = [d for d in docs if force or not getattr(d, attr).exists()]
            if todo:
                self.soffice_convert([d.path for d in todo], fmt, job.work / "src")
        for d in docs:
            if force or not d.md.exists():
                self.pandoc_md(d)
            if force or not d.page_texts.exists():
                self.render_pages(d)

    def pandoc_md(self, d: Doc):
        if d.media.exists():
            shutil.rmtree(d.media)
        d.media.mkdir(parents=True)
        d.md.parent.mkdir(parents=True, exist_ok=True)
        raw = d.md.with_suffix(".raw.md")
        # Pandoc writes media paths relative to the --extract-media directory
        run([self.pandoc, str(d.docx.resolve()), "-f", "docx", "-t", "markdown", "--wrap=none",
             "--extract-media=.", "-o", str(raw.resolve())], cwd=str(d.media))
        text = raw.read_text(encoding="utf-8")
        vectors = sorted({p for p in d.media.rglob("*") if p.suffix.lower() in (".wmf", ".emf")})
        if vectors:
            self.vectors_to_png(vectors)
        images, k = {}, 0
        sizes = docx_image_sizes(d.docx)          # [(media name, w_in, h_in)] in document order
        used = [False] * len(sizes)

        def doc_size(source, k):
            """Display size of the k-th image (1-based) from the docx, checked by file name."""
            name = pathlib.PurePosixPath(source).name
            order = [k - 1] + list(range(len(sizes)))
            for i in order:
                if 0 <= i < len(sizes) and not used[i] and sizes[i][0] == name:
                    used[i] = True
                    return sizes[i][1:]
            return None, None

        def repl(m):
            nonlocal k
            src = (d.media / m.group(1)).resolve()
            png = src.with_suffix(".png") if src.suffix.lower() in (".wmf", ".emf") else src
            if not png.exists():
                return f"<!-- missing image {m.group(1)} -->"
            if png.suffix.lower() != ".png":            # jpg, gif, bmp ...
                Image.open(png).convert("RGB").save(png.with_suffix(".png"))
                png = png.with_suffix(".png")
            k += 1
            name = f"{d.stem}-{k}"
            attrs = m.group(2) or ""
            dims = {a: float(v) for a, v in re.findall(r'(width|height)="([\d.]+)in"', attrs)}
            w_in, h_in = doc_size(m.group(1), k)
            with Image.open(png) as im:
                px = im.size
            images[name] = {"file": png.relative_to(d.media).as_posix(), "source": m.group(1),
                            "width_in": dims.get("width") or w_in,
                            "height_in": dims.get("height") or h_in,
                            "pixels": list(px)}
            return f"[[IMG {name}]]"
        text = MD_IMAGE_RX.sub(repl, text)
        d.md.write_text(text, encoding="utf-8")
        d.images_json.write_text(json.dumps(images, indent=1), encoding="utf-8")

    def vectors_to_png(self, files):
        """WMF/EMF -> PNG. On Windows GDI+ renders them (LibreOffice garbles WMF text with
        per-character spacing, e.g. "1. zīm."); LibreOffice is the fallback."""
        rest = self.vectors_gdi(files) if os.name == "nt" else list(files)
        if rest:
            self.vectors_lo(rest)
        pad = self.cfg["render"].get("trim_padding", 8)
        for f in files:
            png = f.with_suffix(".png")
            if png.exists():
                with Image.open(png) as im:
                    out = trim(im.convert("RGB"), pad)
                limit = self.cfg["render"].get("max_side_px", 1600)
                if max(out.size) > limit:
                    k = limit / max(out.size)
                    out = out.resize((max(1, round(out.width * k)), max(1, round(out.height * k))),
                                     Image.LANCZOS)
                out.save(png)

    def vectors_gdi(self, files):
        """Render with System.Drawing (GDI+); returns the files that failed."""
        dpi = self.cfg["render"].get("vector_dpi", 200)
        script = (
            "Add-Type -AssemblyName System.Drawing\n"
            "foreach ($p in (Get-Content -LiteralPath $args[0] -Encoding UTF8)) {\n"
            " try {\n"
            "  $mf = [System.Drawing.Imaging.Metafile]::new($p)\n"
            "  $h = $mf.GetMetafileHeader()\n"
            f"  $w = [int]([Math]::Max(1, $mf.Width / $h.DpiX * {dpi}))\n"
            f"  $ht = [int]([Math]::Max(1, $mf.Height / $h.DpiY * {dpi}))\n"
            "  $bmp = [System.Drawing.Bitmap]::new($w, $ht)\n"
            "  $g = [System.Drawing.Graphics]::FromImage($bmp)\n"
            "  $g.Clear([System.Drawing.Color]::White)\n"
            "  $g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAliasGridFit'\n"
            "  $g.DrawImage($mf, 0, 0, $w, $ht)\n"
            "  $bmp.Save([IO.Path]::ChangeExtension($p, '.png'), [System.Drawing.Imaging.ImageFormat]::Png)\n"
            "  $g.Dispose(); $bmp.Dispose(); $mf.Dispose()\n"
            " } catch { Write-Output \"FAILED $p\" }\n"
            "}\n")
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="lv_amo_gdi_"))
        try:
            (tmp / "render.ps1").write_text(script, encoding="utf-8-sig")
            (tmp / "files.txt").write_text("\n".join(str(f.resolve()) for f in files), encoding="utf-8-sig")
            exe = shutil.which("pwsh") or shutil.which("powershell")
            if not exe:
                return list(files)
            subprocess.run([exe, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                            str(tmp / "render.ps1"), str(tmp / "files.txt")],
                           capture_output=True, text=True, timeout=600)
        except Exception as e:  # noqa: BLE001
            log(f"  GDI+ rendering failed: {e}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        return [f for f in files if not f.with_suffix(".png").exists()]

    def vectors_lo(self, files):
        """WMF/EMF -> PDF (LibreOffice) -> PNG rendered by PyMuPDF."""
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="lv_amo_vec_"))
        try:
            by_dir = {}
            for f in files:
                by_dir.setdefault(f.parent, []).append(f)
            for folder, fs in by_dir.items():
                # LibreOffice names the output after the input stem; keep stems unique per call
                self.soffice_convert(fs, "pdf", tmp)
                for f in fs:
                    pdf = tmp / f"{f.stem}.pdf"
                    if not pdf.exists():
                        log(f"  warning: could not convert {f}")
                        continue
                    with pymupdf.open(pdf) as doc:
                        pix = doc[0].get_pixmap(dpi=self.cfg["render"].get("vector_dpi", 200))
                    Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(f.with_suffix(".png"))
                    pdf.unlink()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def render_pages(self, d: Doc):
        dpi = self.cfg["render"].get("page_dpi", 130)
        d.page_png(0).parent.mkdir(parents=True, exist_ok=True)
        texts = []
        with pymupdf.open(d.pdf) as doc:
            for i, page in enumerate(doc):
                pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
                pix.save(str(d.page_png(i)))
                texts.append(page.get_text())
        d.page_texts.write_text(json.dumps(texts, ensure_ascii=False, indent=0), encoding="utf-8")


def docx_image_sizes(docx: pathlib.Path):
    """[(media file name, width in inches, height in inches)] of the images in document order:
    DrawingML (<wp:extent> + <a:blip>) and VML/OLE (<v:shape style="width:..pt"> + <v:imagedata>)."""
    import zipfile
    with zipfile.ZipFile(docx) as z:
        xml = z.read("word/document.xml").decode("utf-8")
        rels = z.read("word/_rels/document.xml.rels").decode("utf-8")
    targets = {rid: pathlib.PurePosixPath(t).name
               for rid, t in re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"', rels)}
    targets.update({rid: pathlib.PurePosixPath(t).name
                    for t, rid in re.findall(r'Target="([^"]+)"[^>]*Id="(rId\d+)"', rels)})
    tok = re.compile(r'<wp:extent cx="(\d+)" cy="(\d+)"'
                     r'|<v:shape [^>]*?style="[^"]*?width:([\d.]+)pt;\s*height:([\d.]+)pt'
                     r'|<a:blip [^>]*?r:embed="(rId\d+)"|<v:imagedata [^>]*?r:id="(rId\d+)"')
    out, size = [], (None, None)
    for m in tok.finditer(xml):
        if m.group(1):
            size = (int(m.group(1)) / 914400, int(m.group(2)) / 914400)
        elif m.group(3):
            size = (float(m.group(3)) / 72, float(m.group(4)) / 72)
        else:
            rid = m.group(5) or m.group(6)
            out.append((targets.get(rid, rid), *size))
            size = (None, None)
    return out


def trim(im, pad):
    bbox = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 24 else 0).getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad),
                    min(im.height, y1 + pad)))


# ---------------------------------------------------------------- stage 2: split

def split_labels(text, allow_list=False):
    """[(label, start, end)] for the problem-number paragraphs of a text. With allow_list,
    Pandoc ordered-list items ("1.  Text") count as problem numbers if there are no bold ones."""
    ms = list(LABEL_RX.finditer(text))
    if not ms and allow_list:
        ms = list(LIST_RX.finditer(text))
    return [(norm_label(m.group(1)), m.start(), ms[i + 1].start() if i + 1 < len(ms) else len(text))
            for i, m in enumerate(ms)]


def find_pages(doc: Doc, chunks):
    """0-based indices of the pages that print the given text chunks."""
    pages = [letters_only(t) for t in doc.texts()]
    found = set()
    for chunk in chunks:
        plain = re.sub(r"\[\[IMG[^\]]*\]\]|\$[^$]*\$|[*\\>#]", " ", chunk)
        words = letters_only(plain)
        for pos in (0.15, 0.5, 0.9):           # probe a few places in the chunk
            i = int(len(words) * pos)
            snip = words[i:i + 30]
            if len(snip) < 12:
                continue
            hits = [p for p, t in enumerate(pages) if snip in t]
            if len(hits) == 1:
                found.add(hits[0])
    if not found:
        return list(range(len(pages)))
    return list(range(min(found), max(found) + 1))


def split_year(job: YearJob, report):
    uzd = job.docs["uzd"].md.read_text(encoding="utf-8")
    atr = job.docs["atr"].md.read_text(encoding="utf-8")
    heads = list(GRADE_RX.finditer(uzd))
    sections = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(uzd)
        sections.append((int(h.group(1)), uzd[h.end():end]))
    grades = [g for g, _ in sections]
    if not grades or len(set(grades)) != len(grades):
        raise SystemExit(f"Error: {job}: grade headings {grades} in {job.docs['uzd'].path.name}")

    atr_parts = split_labels(atr)
    atr_labels = [lab for lab, _, _ in atr_parts]
    out = job.work / "split"
    out.mkdir(parents=True, exist_ok=True)
    per_grade = all("." not in lab for _, sec in sections for lab, _, _ in split_labels(sec, True))

    def global_no(lab):
        return int(lab.split(".")[-1])

    starts = []                                # first problem number of every grade (old style)
    for g, sec in sections:
        labs = [lab for lab, _, _ in split_labels(sec, True)]
        starts.append(global_no(labs[0]) if labs else None)

    for idx, (g, sec) in enumerate(sections):
        parts = split_labels(sec, True)
        labels = [lab for lab, _, _ in parts]
        problems = [sec[s:e].strip() for _, s, e in parts]
        pre = sec[:parts[0][1]].strip() if parts else sec.strip()
        if pre and problems:
            problems[0] = pre + "\n\n" + problems[0]
        # matching solutions
        if per_grade:
            chosen = [p for p in atr_parts if p[0].split(".")[0] == str(g) and "." in p[0]]
        else:
            lo = starts[idx]
            hi = next((s for s in starts[idx + 1:] if s is not None), 10 ** 6)
            chosen = [p for p in atr_parts if "." in p[0] and lo is not None
                      and lo <= global_no(p[0]) < hi]
        expected = [f"{g}.{lab}" if per_grade else lab for lab in labels]
        missing = [lab for lab in expected if lab not in [c[0] for c in chosen]]
        if chosen and missing:
            # a solution number the parser missed: its text is glued to a neighbour chunk
            i0, i1 = atr_parts.index(chosen[0]), atr_parts.index(chosen[-1])
            chosen = atr_parts[max(0, i0 - 1):i1 + 2]
        sol_chunks = [atr[s:e].strip() for _, s, e in chosen]
        sol_labels = [lab for lab, _, _ in chosen]
        warn = []
        if len(problems) != 5:
            warn.append(f"{len(problems)} problems")
        if len(set(labels)) != len(labels):
            warn.append(f"duplicate problem numbers {labels}")
        if missing:
            warn.append(f"no solution numbered {missing} (neighbour solutions included)")
        uzd_pages = find_pages(job.docs["uzd"], problems)
        atr_pages = find_pages(job.docs["atr"], sol_chunks) if sol_chunks else []
        info = {"grade": g, "labels": labels, "solution_labels": sol_labels,
                "uzd_pages": uzd_pages, "atr_pages": atr_pages, "warnings": warn}
        (out / f"{g}.uzd.md").write_text("\n\n".join(problems) + "\n", encoding="utf-8")
        (out / f"{g}.atr.md").write_text("\n\n".join(sol_chunks) + "\n", encoding="utf-8")
        job.split_json(g).write_text(json.dumps(info, indent=1), encoding="utf-8")
        report.append(f"grade {g}: problems {','.join(labels)}; solutions {','.join(sol_labels)}; "
                      f"pages uzd {[p + 1 for p in uzd_pages]} atr {[p + 1 for p in atr_pages]}"
                      + (f"  WARNING: {'; '.join(warn)}" if warn else ""))
    used = {lab for g in grades for lab in json.loads(job.split_json(g).read_text())["solution_labels"]}
    unused = [lab for lab in atr_labels if lab not in used]
    if unused:
        report.append(f"solutions not assigned to any grade: {unused}")
    (out / "grades.json").write_text(json.dumps(grades), encoding="utf-8")


# ---------------------------------------------------------------- stage 3: assemble

def image_list(job: YearJob, text):
    lines = []
    for name in IMG_RX.findall(text):
        stem = name.rsplit("-", 1)[0]
        doc = next(d for d in job.docs.values() if d.stem == stem)
        info = doc.images().get(name, {})
        w, h = info.get("width_in"), info.get("height_in")
        size = f"{w:.2f} x {h:.2f} in" if w and h else "size unknown"
        lines.append(f"[[IMG {name}]]: {size}")
    return "\n".join(lines) or "(none)"


def assemble_grade(llm, cfg, job: YearJob, grade):
    p = cfg["prompts"]
    info = json.loads(job.split_json(grade).read_text(encoding="utf-8"))
    uzd_md = (job.work / "split" / f"{grade}.uzd.md").read_text(encoding="utf-8")
    atr_md = (job.work / "split" / f"{grade}.atr.md").read_text(encoding="utf-8")
    n = len(info["labels"])
    ids = [f"{job.id_prefix}.{grade}.{i}" for i in range(1, n + 1)]
    labels = ", ".join(f"**{lab}.** -> {pid}" for lab, pid in zip(info["labels"], ids))
    if info["labels"] and "." not in info["labels"][0]:
        labels += (f" (the solutions file numbers them {grade}.1, {grade}.2, ...;"
                   " the problems file may number them as a list 1., 2., ...)")
    user = fill(p["assemble_grade"], grade=grade, uzd_file=job.docs["uzd"].path.name,
                atr_file=job.docs["atr"].path.name, nn=job.n, school_year=job.school_year,
                labels=labels, ids=", ".join(ids), id_prefix=job.id_prefix,
                sample_label=(info["labels"] or ["1.1"])[0] + ".")
    user = (user.replace("{images}", image_list(job, uzd_md + atr_md))
            .replace("{example}", example_text(cfg))
            .replace("{uzd_md}", uzd_md).replace("{atr_md}", atr_md or "(nothing found)"))
    images = ([job.docs["uzd"].page_png(i) for i in info["uzd_pages"]]
              + [job.docs["atr"].page_png(i) for i in info["atr_pages"]])
    md = llm.ask(p["assemble_system"], user, images, what=f"{job} grade {grade}")
    out = job.grade_md(grade)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- stage 4: figures

def width_px(cfg, width_in, pixels):
    f = cfg["figures"]
    if not width_in:
        width_in = pixels[0] / 150
    px = width_in * f.get("px_per_inch", 96)
    px = round(px / 50) * 50 if px >= 100 else round(px / 10) * 10   # inline pictograms stay small
    return max(f.get("min_width_px", 30), min(f.get("max_width_px", 550), px))


def load_image(job: YearJob, name):
    stem = name.rsplit("-", 1)[0]
    doc = next((d for d in job.docs.values() if d.stem == stem), None)
    if not doc:
        return None
    info = doc.images().get(name)
    if not info:
        return None
    im = Image.open(doc.media / info["file"])
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, "white")
        rgba = im.convert("RGBA")
        bg.paste(rgba, mask=rgba.split()[3])
        im = bg
    return im.convert("RGB"), info


def finalize(job: YearJob, report, checks):
    cfg = job.cfg
    meta = cfg["metadata_block"].rstrip("\n")
    for old in job.out.glob(f"{job.id_prefix}.*.png"):
        old.unlink()
    blocks_out = []
    for g in job.grades():
        f = job.grade_md(g)
        if not f.exists():
            report.append(f"grade {g}: MISSING {f.name}")
            continue
        blocks = re.split(r"(?m)^(?=# <lo-sample/>)", f.read_text(encoding="utf-8"))
        blocks = [b for b in blocks if b.startswith("# <lo-sample/>")]
        ids = [b.splitlines()[0].replace("# <lo-sample/>", "").strip() for b in blocks]
        expected = [f"{job.id_prefix}.{g}.{i}" for i in range(1, job.problem_count(g) + 1)]
        line = f"grade {g}: {len(blocks)} problems"
        if ids != expected:
            line += f"  WARNING: IDs {ids}, expected {expected}"
        report.append(line)
        for pid, block in zip(ids, blocks):
            blocks_out.append(finalize_problem(job, pid, block, meta, report, checks))
    md = "\n\n\n".join(b.strip() for b in blocks_out) + "\n"
    (job.out / cfg.get("output_md", "content_lv.md")).write_text(md, encoding="utf-8")


def finalize_problem(job, pid, block, meta, report, checks):
    cfg = job.cfg
    for reason in CHECK_RX.findall(block):
        checks.append(f"{pid}: {reason}")
        report.append(f"  {pid}: CHECK {reason}")
    block = CHECK_RX.sub("", block)
    hm = re.search(r"^## Atrisinājums(-1)?[ \t]*$", block, flags=re.M)
    heading = cfg.get("solution_heading", "## Atrisinājums-1")
    no_solution = getattr(job, "no_solution_text", None)
    if no_solution:                                   # a year without solutions (placeholder)
        head = block[:hm.start()] if hm else block
        sol = no_solution
    elif hm:
        head, sol = block[:hm.start()], block[hm.end():]
    else:
        head, sol = block, "\n\n<!-- TODO: atrisinājums nav atrasts -->\n"
        report.append(f"  {pid}: no '{heading}' heading")
    if "TODO: atrisinājums nav atrasts" in sol:
        report.append(f"  {pid}: no solution found")
        checks.append(f"{pid}: no solution in the solutions file")

    # statement: all figures in one PNG at the place of the first one
    found = [(m, job.marker_image(m.group(1), m.group(2))) for m in MARK_RX.finditer(head)]
    good = [(m, c) for m, c in found if c]
    for m, c in found:
        if not c:
            report.append(f"  {pid}: bad image marker {m.group(0)}")
    if good:
        imgs = [c[0] for _, c in good]
        img = side_by_side(imgs) if len(imgs) > 1 else imgs[0]
        img.save(job.out / f"{pid}.png")
        w_in = sum(c[1] for _, c in good)
        head = head.replace(good[0][0].group(0),
                            f"![]({pid}.png){{ width={width_px(cfg, w_in, img.size)}px }}", 1)
    head = MARK_RX.sub(lambda m: "" if any(m.group(0) == x[0].group(0) for x in good)
                       else f"<!-- {m.group(1)}? {m.group(2)} -->", head)

    letters = iter("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    def repl(m):
        c = job.marker_image(m.group(1), m.group(2))
        if not c:
            report.append(f"  {pid}: bad image marker {m.group(0)} in the solution")
            return f"<!-- {m.group(1)}? {m.group(2)} -->"
        name = f"{pid}{next(letters)}.png"
        c[0].save(job.out / name)
        return f"![]({name}){{ width={width_px(cfg, c[1], c[0].size)}px }}"
    sol = MARK_RX.sub(repl, sol)
    head = re.sub(r"\n{3,}", "\n\n", head.rstrip()) + "\n\n"
    sol = re.sub(r"\n{3,}", "\n\n", sol.strip("\n"))
    return f"{head}{meta}\n\n{heading}\n\n{sol.strip()}\n"


# ---------------------------------------------------------------- main

STAGES = ["convert", "split", "assemble", "figures"]


def main():
    for stream in (sys.stdout, sys.stderr):        # Latvian text in logs redirected to a file
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap =argparse.ArgumentParser(description="LV.AMO archive .doc files -> content_lv.md + figures")
    ap.add_argument("archive")
    ap.add_argument("names", nargs="*", help="amo1 amo2 ... (or 1, 1974, amo1uzd)")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--skip", nargs="*", default=[])
    ap.add_argument("--config", default=str(SCRIPT_DIR / "lv_amo.yaml"))
    ap.add_argument("--stage", choices=STAGES + ["all"], default="all")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--workers", type=int)
    args = ap.parse_args()

    cfg = yaml.safe_load(pathlib.Path(args.config).read_text(encoding="utf-8"))
    archive = pathlib.Path(args.archive)
    rx = re.compile(cfg["file_regex"])
    found = {}
    for f in archive.iterdir():
        if m := rx.match(f.name):
            found.setdefault(int(m.group(1)), set()).add(m.group(2))
    offset = cfg.get("year_offset", 1973)

    def norm(s):
        n = int(re.search(r"\d+", str(s)).group(0))
        return n - offset if n > 1900 else n
    skip = {norm(s) for s in args.skip}
    names = sorted(found) if args.all else [norm(n) for n in args.names]
    jobs = []
    for n in names:
        if n in skip:
            continue
        if found.get(n) != {"uzd", "atr"}:
            log(f"amo{n} ({offset + n}): files missing in the archive ({sorted(found.get(n, []))}), skipped")
            continue
        jobs.append(YearJob(cfg, archive, n))
    if not jobs:
        raise SystemExit("Nothing to do: give amo<N> names or --all")
    last = STAGES.index(args.stage) if args.stage != "all" else len(STAGES) - 1
    forced = args.stage if args.force else None
    workers = args.workers or cfg["llm"].get("workers", 6)

    conv = Converter(cfg)
    for job in jobs:
        conv.convert(job, force=forced == "convert")
        log(f"{job}: converted -> {job.work}")
    if last == 0:
        return
    for job in jobs:
        if forced in ("convert", "split") or not job.grades():
            report = [f"{job}: {job.docs['uzd'].path.name}, {job.docs['atr'].path.name}"]
            split_year(job, report)
            (job.work / "split" / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
            log("\n".join(report))
    if last == 1:
        return

    llm = Llm(cfg)
    tasks = []
    for job in jobs:
        for g in job.grades():
            if forced == "assemble" or not job.grade_md(g).exists():
                tasks.append((f"{job} grade {g}", lambda job=job, g=g: assemble_grade(llm, cfg, job, g)))
    if run_parallel(tasks, workers, "Assembling grades"):
        log("Some grades failed; rerun to retry them (finished grades are cached).")
    if last == 2:
        return

    all_checks = []
    for job in jobs:
        report = [f"{job}: {job.docs['uzd'].path.name}, {job.docs['atr'].path.name}"]
        split_report = job.work / "split" / "report.txt"
        if split_report.exists():
            report += [l for l in split_report.read_text(encoding="utf-8").splitlines()[1:] if "WARNING" in l
                       or "not assigned" in l]
        checks = []
        finalize(job, report, checks)
        (job.work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        log("\n".join(report))
        log(f"Wrote {job.out / cfg.get('output_md', 'content_lv.md')}\n")
        all_checks += checks
    if all_checks:
        log("Problems to check by hand:\n  " + "\n  ".join(all_checks))


if __name__ == "__main__":
    main()
