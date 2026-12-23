from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parent
POLYGONS={2:[(455,190),(476,220),(487,322),(505,335),(526,215),(548,184),(567,296),(606,330),(640,390),(648,500),(630,570),(700,608),(740,655),(730,700),(683,707),(696,756),(671,794),(620,810),(570,800),(520,818),(470,800),(425,815),(380,795),(365,740),(320,720),(286,690),(295,630),(333,585),(360,510),(356,450),(372,400),(405,355),(438,330)],3:[(433,165),(560,165),(590,200),(592,315),(620,370),(646,440),(641,520),(620,595),(624,680),(646,760),(624,810),(585,828),(450,828),(410,800),(416,748),(430,680),(422,600),(398,520),(394,440),(412,360),(430,315)],4:[(110,360),(240,330),(350,322),(420,285),(510,280),(580,310),(680,305),(790,340),(872,365),(870,455),(834,470),(818,650),(800,750),(760,780),(260,780),(230,755),(216,650),(204,470),(130,455)]}
def prepare_annotations():
    for i in range(1,5):
        p=ROOT/'data'/'working'/f'{i}.png'; m=ROOT/'data'/'masks'/f'{i}.png'; td=ROOT/'data'/'trimaps'; td.mkdir(parents=True,exist_ok=True)
        with Image.open(p) as im: w,h=im.size
        if i==1 and m.exists():
            with Image.open(m) as im: mask=np.asarray(im.convert('L'))
        else:
            canvas=Image.new('L',(w,h),0); ImageDraw.Draw(canvas).polygon(POLYGONS[i],fill=255); mask=np.asarray(canvas); m.parent.mkdir(parents=True,exist_ok=True); Image.fromarray(mask).save(m)
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)); binary=(mask>0).astype(np.uint8); inner=cv2.erode(binary,k); outer=cv2.dilate(binary,k); t=np.full(binary.shape,128,np.uint8); t[outer==0]=0; t[inner==1]=255; Image.fromarray(t).save(td/f'{i}.png')
if __name__=='__main__': prepare_annotations()
