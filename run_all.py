import os, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent; os.chdir(ROOT); sys.path.insert(0,str(ROOT))
from prepare_data import prepare_working_images
from prepare_annotations import prepare_annotations
from pipeline import run_all
if __name__=='__main__':
    prepare_working_images(); prepare_annotations(); run_all()
