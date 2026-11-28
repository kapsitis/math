"""
LV.NOL archive (sources/LV.NOL.ARCHIVE/ro_<NN>_uzd.pdf + ro_<NN>_atr.pdf, olympiad year
1950 + NN) -> page PNGs -> Markdown (problembase/LV.NOL/lv-nol-<YYYY>/content_lv.md) with
the figures cut out as LV.NOL.<YYYY>.<grade>.<n>.png (problem statement) and
...<n>A.png, ...<n>B.png (solution). Intermediate files: lv-nol-<YYYY>/work/.

Usage (from the math/ directory):
    python scripts/ocr/lv_nol_ocr.py sources/LV.NOL.ARCHIVE ro_25                 # test 1975
    python scripts/ocr/lv_nol_ocr.py sources/LV.NOL.ARCHIVE --all --skip ro_25    # the rest
    python scripts/ocr/lv_nol_ocr.py sources/LV.NOL.ARCHIVE ro_25 --stage render  # no cloud calls

The pipeline is the same as for LV.SOL (see lv_sol_ocr.py for the stages and options);
this script only selects the configuration lv_nol.yaml.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lv_sol_ocr import main  # noqa: E402

if __name__ == "__main__":
    main(default_config="lv_nol.yaml",
         description="LV.NOL archive PDFs -> content_lv.md + figures")
