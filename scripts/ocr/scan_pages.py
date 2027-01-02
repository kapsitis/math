"""
Helpers for SCANNED or photographed PDFs (pages that are only pictures, no text layer).
Modules named scan_*.py are only for such sources; PDFs with a text layer use lv_sol_ocr.Pdf.

ScanPdf has the same interface as lv_sol_ocr.Pdf, but
  * render() turns the page upright (rotate=180 for pages scanned upside down) and evens out the
    background, so that shadows, grey paper and the back side shining through become white;
  * figure candidates are found in the pixels: large connected drawings with the short labels around them
    (Pdf finds them among the vector drawings of the PDF);
  * cut() cuts a figure out of the page and removes lines of text that reach into it.

compare_readings() compares two independent transcriptions of a page: without a text layer this is
the only automatic way to find misread formulas.
"""
import difflib
import json
import re

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from lv_sol_ocr import Pdf

INK = 150               # darker pixels of the evened-out page are ink


def even_background(img, blur_px=45):
    """Divides the page by the brightness of its paper (colours are kept)."""
    small = img.convert("L").resize((max(1, img.width // 8), max(1, img.height // 8)), Image.BILINEAR)
    k = max(3, blur_px // 8)
    paper = ndimage.maximum_filter(np.asarray(small, float), size=k)
    paper = ndimage.gaussian_filter(paper, k / 2)
    paper = np.asarray(Image.fromarray(paper.astype("uint8")).resize(img.size, Image.BILINEAR), float)
    out = np.asarray(img.convert("RGB"), float) * 255 / np.maximum(paper, 60)[..., None]
    out = np.clip((out - 20) * 255 / (238 - 20), 0, 255)            # faint shadows -> white
    return Image.fromarray(out.astype("uint8"))


def components(mask, dx, dy):
    """Connected parts of mask after growing it by dx, dy px: (labels, [(x0, y0, x1, y1), ...])."""
    grown = ndimage.maximum_filter(mask, size=(2 * dy + 1, 2 * dx + 1))
    lab, _ = ndimage.label(grown)
    lab = lab * mask
    return lab, [(o[1].start, o[0].start, o[1].stop, o[0].stop) if o else None for o in ndimage.find_objects(lab)]


def gap(a, b):
    return max(a[0] - b[2], b[0] - a[2], a[1] - b[3], b[1] - a[3], 0)


def join(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


class ScanPdf(Pdf):
    def __init__(self, job, kind, path, rotate=0):
        super().__init__(job, kind, path)
        self.rotate = rotate

    def render(self, page_no, force=False):
        png, js, boxed = self.page_png(page_no), self.boxes_json(page_no), self.boxed_png(page_no)
        if png.exists() and js.exists() and boxed.exists() and not force:
            return
        for p in (png, js, boxed):
            p.parent.mkdir(parents=True, exist_ok=True)
        pix = self.doc[page_no - 1].get_pixmap(dpi=self.dpi)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        if self.rotate:
            img = img.rotate(self.rotate, expand=True)
        img = even_background(img)
        img.save(png)
        cands = [dict(id=i, box_px=[int(v) for v in b]) for i, b in enumerate(self.find_figures(img), 1)]
        js.write_text(json.dumps(dict(size=img.size, scale=self.dpi / 72, candidates=cands)), encoding="utf-8")
        draw = ImageDraw.Draw(img)
        for c in cands:
            b = c["box_px"]
            draw.rectangle(b, outline=(230, 0, 0), width=2)
            ty = max(0, b[1] - 24)
            draw.rectangle((b[0], ty, b[0] + 30, ty + 24), fill=(230, 0, 0))
            draw.text((b[0] + 6, ty + 2), str(c["id"]), fill="white", font_size=19)
        img.save(boxed)

    def find_figures(self, img):
        c = self.job.cfg["scan_figures"]
        s = self.dpi / 72
        ink = np.asarray(img.convert("L")) < INK
        h, w = ink.shape
        lab, boxes = components(ink, round(c["join"] * s), round(c["join"] * s))
        big = []
        for n, b in enumerate(boxes, 1):
            bw, bh = b[2] - b[0], b[3] - b[1]
            edge = b[0] < 3 or b[1] < 3 or b[2] > w - 3 or b[3] > h - 3
            margin = b[3] < 0.085 * h or b[1] > 0.92 * h or max(bw, bh) > 9 * min(bw, bh)       # running titles, rules
            if not margin and min(bw, bh) >= c["min_side"] * s and max(bw, bh) >= c["min_long"] * s and \
                    not edge and bw * bh < 0.6 * w * h:
                big.append((n, b))
        # short pieces of text that are not part of a line: labels
        _, rows = components(ink & ~np.isin(lab, [n for n, _ in big]), round(c["word_gap"] * s), 1)
        labels = [r for r in rows if r[2] - r[0] <= c["label_width"] * s and 3 * s < r[3] - r[1] <= c["label_height"] * s]
        figs = [list(b) for _, b in big]
        changed = True
        while changed:
            changed = False
            for i in range(len(figs)):
                for j in range(len(figs) - 1, i, -1):
                    if gap(figs[i], figs[j]) <= c["merge"] * s:
                        figs[i] = join(figs[i], figs.pop(j))
                        changed = True
        for i, f in enumerate(figs):
            for r in labels:
                if gap(f, r) <= c["label_gap"] * s:
                    figs[i] = join(figs[i], r)
        return sorted(figs, key=lambda b: (b[1], b[0]))

    def cut(self, page_no, token):
        """'2', '1+2' (red boxes), 'bbox-x0,y0,x1,y1' (estimate of the model, moved to the drawings inside
        it) or 'raw-x0,y0,x1,y1' (exactly this box, set by hand); coordinates 0..1000. -> image or None"""
        info = self.boxes(page_no)
        img = Image.open(self.page_png(page_no)).convert("RGB")
        s = info["scale"]
        cands = {c["id"]: c["box_px"] for c in info["candidates"]}
        if re.fullmatch(r"\d+(\+\d+)*", token):
            chosen = [cands[int(n)] for n in token.split("+") if int(n) in cands]
            if not chosen:
                return None
            box = chosen[0]
            for b in chosen[1:]:
                box = join(box, b)
        else:
            kind, _, body = token.partition("-")
            v = [int(x) for x in body.split(",")]
            box = [v[0] * img.width // 1000, v[1] * img.height // 1000,
                   v[2] * img.width // 1000, v[3] * img.height // 1000]
            if kind == "bbox":
                near = [b for b in cands.values()
                        if max(0, min(b[2], box[2]) - max(b[0], box[0])) * max(0, min(b[3], box[3]) - max(b[1], box[1]))
                        > 0.5 * (b[2] - b[0]) * (b[3] - b[1])]
                if near:
                    found = near[0]
                    for b in near[1:]:
                        found = join(found, b)
                    if (found[2] - found[0]) * (found[3] - found[1]) > 0.5 * (box[2] - box[0]) * (box[3] - box[1]):
                        box = found
        pad = round(3 * s)
        arr = np.asarray(img).copy()
        if not token.startswith("raw"):
            # lines of text whose larger part is outside the box
            _, rows = components(np.asarray(img.convert("L")) < INK, round(5 * s), 1)
            for r in rows:
                inside = max(0, min(r[2], box[2]) - max(r[0], box[0])) * max(0, min(r[3], box[3]) - max(r[1], box[1]))
                if inside < 0.5 * (r[2] - r[0]) * (r[3] - r[1]) and r[3] - r[1] < 20 * s:
                    arr[r[1]:r[3], r[0]:r[2]] = 255
        x0, y0, x1, y1 = (max(0, box[0] - pad), max(0, box[1] - pad), box[2] + pad, box[3] + pad)
        out = Image.fromarray(arr).crop((x0, y0, min(img.width, x1), min(img.height, y1)))
        ink = np.asarray(out.convert("L")) < INK
        if ink.any():
            ys, xs = np.nonzero(ink.any(1))[0], np.nonzero(ink.any(0))[0]
            out = out.crop((max(0, xs[0] - pad), max(0, ys[0] - pad), xs[-1] + pad, ys[-1] + pad))
        hsv = np.asarray(out.convert("HSV"))
        coloured = ((hsv[..., 1] > 110) & (hsv[..., 2] > 90)).mean()
        return out if coloured > 0.02 else out.convert("L")


# ---------------------------------------------------------------- two readings of a page

SAME = [(r"\\(?:left|right|[Bb]igg?[lr]?|displaystyle|quad|qquad|limits|,|;|!|:| )(?![a-zA-Z])", ""), (r"\\[dt]frac", r"\\frac"),
        (r"\\leqslant|\\le(?![a-z])", r"\\leq"), (r"\\geqslant|\\ge(?![a-z])", r"\\geq"), (r"\\ne(?![a-z])", r"\\neq"),
        (r"\\(?:c|l)?dots[bcmi]?(?![a-z])", "..."), (r"\\(?:operatorname|mathrm|text|textbf|mathbf|mathit)\*?(?![a-z])", ""),
        (r"\\(mid|lvert|rvert|vert)(?![a-z])", "|"), (r"\\begin\{(aligned|array|cases|gathered)\}(\{[lcr| ]*\})?|\\end\{\w+\}", ""),
        (r"\[\[FIG.*?\]\]|<!--.*?-->|\[\[\?\]\]", " "), (r"\^\{(\w)\}", r"^\1"), (r"_\{(\w)\}", r"_\1"), (r"\\tag\{(.*?)\}", r"(\1)"),
        (r"[“”″]", '"'), (r"[’‘′]", "'"), (r"\^\{?\\prime\}?", "'"), (r"[–—]", "-"), (r"\\(?:rightarrow|to)(?![a-z])", r"\\to"),
        (r"\\(?:varnothing|emptyset)", "0/"), (r"[*$&#{}]|\\\\", " "), (r"(?m)^\s*(Solution|Answer)[.:]?", r"\1")]


def tokens(text):
    for a, b in SAME:
        text = re.sub(a, b, text)
    return re.findall(r"\\[a-zA-Z]+|[A-Za-z]+|\d|[^\sA-Za-z\d.,:;]", text)


def compare_readings(a, b):
    """Differences of two transcriptions: [(before, first, second, after)]."""
    a, b = tokens(a), tokens(b)
    out = []
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal" and "".join(a[i0:i1]).lower() != "".join(b[j0:j1]).lower():
            out.append((" ".join(a[max(0, i0 - 6):i0]), " ".join(a[i0:i1]), " ".join(b[j0:j1]), " ".join(a[i1:i1 + 4])))
    return out
