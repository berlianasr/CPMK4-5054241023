from pathlib import Path

from PIL import Image, ImageOps
import pandas as pd

ROOT = Path(__file__).resolve().parent


def prepare_working_images():
    manifest = pd.read_csv(ROOT / "data" / "photos.csv").fillna("")
    raw_dir = ROOT / "data" / "raw"
    working_dir = ROOT / "data" / "working"
    working_dir.mkdir(parents=True, exist_ok=True)

    created = []
    for relative in manifest["file"]:
        output = ROOT / relative
        stem = Path(relative).stem
        source = raw_dir / f"{stem}.jpg"
        if not source.is_file():
            raise FileNotFoundError(f"Foto utama tidak ditemukan: {source}")
        with Image.open(source) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((1000, 1000))
            output.parent.mkdir(parents=True, exist_ok=True)
            image.save(output)
        created.append(output.relative_to(ROOT).as_posix())

    return created


if __name__ == "__main__":
    for name in prepare_working_images():
        print(f"Dibuat: {name}")