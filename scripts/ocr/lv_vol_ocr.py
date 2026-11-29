"""
LV.VOL archive (sources/LV.VOL.ARCHIVE/<NN>repol_uzd.pdf + <NN>repol_atr.pdf, olympiad year
1950 + NN) -> page PNGs -> Markdown (problembase/LV.VOL/lv-vol-<YYYY>/content_lv.md) with
the figures cut out as LV.VOL.<YYYY>.<grade>.<n>.png (problem statement) and
...<n>A.png, ...<n>B.png (solution). Intermediate files: lv-vol-<YYYY>/work/.
The team selection contest of 1976-1992 ("PAPILDSACENSĪBAS PAR VIETU REPUBLIKAS IZLASĒ")
goes to the same content_lv.md with the IDs LV.TST.<YYYY>.<grade or 8_9 or 9_12>.<n>.

Usage (from the math/ directory):
    python scripts/ocr/lv_vol_ocr.py sources/LV.VOL.ARCHIVE 26repol                  # test 1976
    python scripts/ocr/lv_vol_ocr.py sources/LV.VOL.ARCHIVE --all --skip 26repol     # the rest
    python scripts/ocr/lv_vol_ocr.py sources/LV.VOL.ARCHIVE 26repol --stage render   # no cloud calls

The pipeline is the same as for LV.SOL (see lv_sol_ocr.py for the stages and options);
this script only selects the configuration lv_vol.yaml.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lv_sol_ocr import main  # noqa: E402

if __name__ == "__main__":
    main(default_config="lv_vol.yaml",
         description="LV.VOL archive PDFs -> content_lv.md + figures")
