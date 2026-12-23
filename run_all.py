from pathlib import Path
import os
import sys

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))

from prepare_data import prepare_working_images
from prepare_annotations import prepare_annotations
from pipeline import run_all


if __name__ == "__main__":
    print("Membangun ulang foto kerja dari data/raw ...")
    prepare_working_images()
    print("Membangun ulang mask dan trimap ...")
    prepare_annotations()
    print("Menjalankan evaluasi matting dan compositing ...")
    run_all()
    print("Selesai. Hasil tersimpan di outputs/.")