from pathlib import Path
from PIL import Image, ImageOps
import pandas as pd
ROOT = Path(__file__).resolve().parent
def prepare_working_images():
    manifest = pd.read_csv(ROOT / 'data' / 'photos.csv').fillna('')
    for relative in manifest['file']:
        source = ROOT / 'data' / 'raw' / (Path(relative).stem + '.jpg')
        output = ROOT / relative
        if not source.is_file(): raise FileNotFoundError(source)
        with Image.open(source) as image:
            image = ImageOps.exif_transpose(image).convert('RGB'); image.thumbnail((1000, 1000))
            output.parent.mkdir(parents=True, exist_ok=True); image.save(output)
if __name__ == '__main__': prepare_working_images()
