"""
LV.TST team selection contest (sources/LV.TST_CLEAN/lv-tst-<YYYY>.pdf, ONE PDF per year with
the problems and their solutions) -> page PNGs -> Markdown
(problembase/LV.TST/lv-tst-<YYYY>/content_lv.md) with the figures cut out as
LV.TST.<YYYY>.9_12.<n>.png (problem statement) and ...<n>A.png, ...<n>B.png (solution).
Intermediate files: lv-tst-<YYYY>/work/.

Usage (from the math/ directory):
    python scripts/ocr/lv_tst_ocr.py sources/LV.TST_CLEAN 2015                 # one year
    python scripts/ocr/lv_tst_ocr.py sources/LV.TST_CLEAN --all                # all years
    python scripts/ocr/lv_tst_ocr.py sources/LV.TST_CLEAN 2015 --stage render  # no cloud calls

The pipeline is the same as for LV.SOL (see lv_sol_ocr.py for the stages and options);
this script only selects the configuration lv_tst.yaml.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lv_sol_ocr import main  # noqa: E402

if __name__ == "__main__":
    main(default_config="lv_tst.yaml",
         description="LV.TST PDFs (problems + solutions) -> content_lv.md + figures")
