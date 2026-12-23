from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
POLYGONS = {
    2: [(455,190),(476,220),(487,322),(505,335),(526,215),(548,184),(567,296),(606,330),(640,390),(648,500),(630,570),(700,608),(740,655),(730,700),(683,707),(696,756),(671,794),(620,810),(570,800),(520,818),(470,800),(425,815),(380,795),(365,740),(320,720),(286,690),(295,630),(333,585),(360,510),(356,450),(372,400),(405,355),(438,330)],
    3: [(433,165),(560,165),(590,200),(592,315),(620,370),(646,440),(641,520),(620,595),(624,680),(646,760),(624,810),(585,828),(450,828),(410,800),(416,748),(430,680),(422,600),(398,520),(394,440),(412,360),(430,315)],
    4: [(110,360),(240,330),(350,322),(420,285),(510,280),(580,310),(680,305),(790,340),(872,365),(870,455),(834,470),(818,650),(800,750),(760,780),(260,780),(230,755),(216,650),(204,470),(130,455)],
}


def prepare_annotations():
    mask_dir = ROOT / "data" / "masks"
    trimap_dir = ROOT / "data" / "trimaps"
    mask_dir.mkdir(parents=True, exist_ok=True)
    trimap_dir.mkdir(parents=True, exist_ok=True)
    summaries = []

    for object_id in range(1, 5):
        image_path = ROOT / "data" / "working" / f"{object_id}.png"
        if not image_path.is_file():
            raise FileNotFoundError(f"Jalankan prepare_data.py terlebih dahulu: {image_path}")
        with Image.open(image_path) as image:
            width, height = image.size
        mask_path = mask_dir / f"{object_id}.png"
        if object_id == 1 and mask_path.exists():
            with Image.open(mask_path) as image:
                mask = np.asarray(image.convert("L"))
        else:
            canvas = Image.new("L", (width, height), 0)
            ImageDraw.Draw(canvas).polygon(POLYGONS[object_id], fill=255)
            mask = np.asarray(canvas)
            Image.fromarray(mask).save(mask_path)

        if mask.shape != (height, width):
            raise ValueError(f"Ukuran mask {object_id} tidak sama dengan foto kerja.")
        radius = 7
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * radius + 1, 2 * radius + 1))
        binary = (mask > 0).astype(np.uint8)
        inner = cv2.erode(binary, kernel)
        outer = cv2.dilate(binary, kernel)
        trimap = np.full(binary.shape, 128, dtype=np.uint8)
        trimap[outer == 0] = 0
        trimap[inner == 1] = 255
        Image.fromarray(trimap).save(trimap_dir / f"{object_id}.png")
        summaries.append((object_id, mask.shape, np.unique(trimap).tolist()))

    return summaries


if __name__ == "__main__":
    for object_id, shape, classes in prepare_annotations():
        print(f"{object_id}: mask={shape}, trimap classes={classes}")