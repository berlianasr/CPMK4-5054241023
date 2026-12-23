from pathlib import Path
import json, random, argparse, warnings
import numpy as np
import pandas as pd
import cv2
import matplotlib.pyplot as plt
from PIL import Image, ExifTags
from skimage.metrics import structural_similarity, peak_signal_noise_ratio

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
SEED = 23
random.seed(SEED)
np.random.seed(SEED)
cv2.setRNGSeed(SEED)


def path(s):
    return ROOT / str(s)

def rgb(s):
    with Image.open(path(s)) as im:
        # Dataset dan anotasi menggunakan orientasi piksel yang sama.
        from PIL import ImageOps
        return np.asarray(ImageOps.exif_transpose(im).convert("RGB")).copy()

def gray(s):
    with Image.open(path(s)) as im:
        return np.asarray(im.convert("L")).copy()

def save_rgb(p, a):
    p.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p)

def read_manifest():
    photos = pd.read_csv(path("data/photos.csv")).fillna("")
    pairs = pd.read_csv(path("data/pairs.csv")).fillna("")
    crops = pd.read_csv(path("data/alpha_gt.csv")).fillna("")
    if len(photos) < 10 or len(pairs) < 2:
        raise ValueError("Isi manifest: minimal 10 foto dan 2 pasangan komposit.")
    if photos.file.duplicated().any() or photos.nrp_frame.duplicated().any() or pairs.id.duplicated().any():
        raise ValueError("Nama foto, frame NRP, dan ID pasangan harus unik.")
    if set(photos.file) & set(photos.nrp_frame):
        raise ValueError("Foto utama dan frame NRP harus berbeda.")
    for s in [str(path("data/raw") / (Path(f).stem + ".jpg")) if str(f).startswith("data/working/") else f for f in photos.file] + list(photos.nrp_frame):
        with Image.open(path(s)) as im:
            if not im.getexif(): warnings.warn(f"EXIF kosong: {s}")
    if sum(photos.fine_edge.astype(str).str.lower().isin(['1','true','yes'])) < 2:
        raise ValueError("Tandai minimal dua foto tepi halus.")
    if sum(pairs.lighting_diff.astype(str).str.lower().isin(['1','true','yes'])) < 2:
        raise ValueError("Tandai minimal dua pasangan berbeda pencahayaan.")
    if not any(pairs.reference): raise ValueError("Minimal satu foto acuan komposit.")
    for r in pairs.itertuples():
        for s in [r.foreground,r.background,r.reference]:
            if s and s not in set(photos.file): raise ValueError(f"Foto belum tercatat: {s}")
        if not path(r.trimap).is_file(): raise FileNotFoundError(r.trimap)
    return photos,pairs,crops


def load_trimap(s, shape):
    t = gray(s)
    if t.shape != shape[:2] or not set(np.unique(t)).issubset({0,128,255}):
        raise ValueError("Trimap harus seukuran foreground dan hanya berisi 0, 128, 255.")
    if len(np.unique(t)) != 3: raise ValueError("Ketiga kelas trimap wajib tersedia.")
    return t

def solve_matte(im,t,estimate_fg=True):
    from pymatting import estimate_alpha_cf, estimate_foreground_ml
    image = im.astype(np.float64)/255
    tri = np.where(t==128,0.5,t/255).astype(np.float64)
    a = np.clip(estimate_alpha_cf(image,tri),0,1)
    a[t==0]=0; a[t==255]=1
    f = estimate_foreground_ml(image,a)*255 if estimate_fg else None
    return a, f

def trimap_from_mask(mask,radius):
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*radius+1,2*radius+1))
    m = (mask>0).astype(np.uint8)
    inner = cv2.erode(m,k); outer = cv2.dilate(m,k)
    t = np.full(m.shape,128,np.uint8)
    t[outer==0]=0; t[inner==1]=255
    if len(np.unique(t))!=3: raise ValueError("Radius menghasilkan trimap tanpa tiga kelas.")
    return t


def place(f,a,bg,x,y,width):
    ys,xs = np.where(a>0.01)
    if len(xs)==0: raise ValueError("Alpha kosong.")
    sl = np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]
    aa=a[sl]; ff=f[sl]; width=int(width)
    if width<=0: raise ValueError("Lebar harus positif.")
    h=max(1,round(aa.shape[0]*width/aa.shape[1]))
    ar=cv2.resize(aa,(width,h),interpolation=cv2.INTER_LINEAR)
    prem=cv2.resize(ff*aa[...,None],(width,h),interpolation=cv2.INTER_LINEAR)
    fr=np.divide(prem,ar[...,None],out=np.zeros_like(prem),where=ar[...,None]>1e-6)
    x,y=int(x),int(y)
    if x<1 or y<1 or x+width>=bg.shape[1] or y+h>=bg.shape[0]:
        raise ValueError("Objek harus berada dalam background dengan margin minimal 1 piksel.")
    return fr,ar,(x,y,width,h)


def lab(im):
    return cv2.cvtColor(np.clip(im/255,0,1).astype(np.float32),cv2.COLOR_RGB2LAB)

def stats(f,a,b):
    m=a>=0.95
    if not m.any(): raise ValueError("Tidak ada foreground opak untuk statistik Lab.")
    u=lab(f)[m]; v=lab(b)[m]
    return u.mean(0),u.std(0),v.mean(0),v.std(0)

def harmonize(f,a,b,strength=1.0):
    mf,sf,mb,sb=stats(f,a,b)
    z=lab(f); target=(z-mf)*(sb/np.maximum(sf,1e-4))+mb
    z=z+strength*(target-z)
    z=np.clip(z,[0,-128,-128],[100,127,127]).astype(np.float32)
    return cv2.cvtColor(z,cv2.COLOR_LAB2RGB)*255

def lab_errors(f,a,b):
    mf,sf,mb,sb=stats(f,a,b)
    return {**{f"mean_{c}":float(v) for c,v in zip('Lab',abs(mf-mb))},
            **{f"std_{c}":float(v) for c,v in zip('Lab',abs(sf-sb))}}


def blend_alpha(f,a,bg,box):
    x,y,w,h=box; out=bg.copy()
    out[y:y+h,x:x+w]=np.rint(a[...,None]*f+(1-a[...,None])*bg[y:y+h,x:x+w]).clip(0,255).astype(np.uint8)
    return out

def blend_poisson(f,a,bg,box,threshold=0.5):
    x,y,w,h=box
    mask=np.pad((a>=threshold).astype(np.uint8)*255,1)
    # Isi warna di luar mask dengan latar tujuan untuk mengurangi gradien buatan.
    src=np.pad(np.clip(f,0,255).astype(np.uint8),((1,1),(1,1),(0,0)),mode='edge')
    patch=bg[y-1:y+h+1,x-1:x+w+1]
    src[mask==0]=patch[mask==0]
    bx,by,bw,bh=cv2.boundingRect(mask)
    if min(bw,bh)<3: raise ValueError("Mask Poisson terlalu kecil.")
    center=(x-1+bx+bw//2,y-1+by+bh//2)
    return cv2.seamlessClone(src,bg,mask,center,cv2.MIXED_CLONE)


_lpips=None

def alpha_metrics(a,gt,unknown):
    if not unknown.any(): raise ValueError("Crop tidak memiliki area unknown.")
    d=a[unknown]-gt[unknown]
    return {'SAD':float(np.abs(d).sum()/1000),'MSE':float(np.mean(d*d)), 'n_unknown':int(unknown.sum())}

def image_metrics(im,ref):
    global _lpips
    import torch, lpips
    if im.shape!=ref.shape: raise ValueError("Resolusi ground truth tidak sama.")
    if _lpips is None:
        torch.manual_seed(SEED); _lpips=lpips.LPIPS(net='alex').eval()
    def tensor(v): return torch.from_numpy(v.copy()).permute(2,0,1)[None].float()/127.5-1
    if min(im.shape[:2])<64: raise ValueError("Crop LPIPS minimal 64 piksel per sisi.")
    with torch.no_grad(): percept=float(_lpips(tensor(im),tensor(ref)).item())
    return {'PSNR':float(peak_signal_noise_ratio(ref,im,data_range=255)),
            'SSIM':float(structural_similarity(ref,im,channel_axis=2,data_range=255)), 'LPIPS':percept}


def experiment(r):
    im=rgb(r.foreground); bg=rgb(r.background); t=load_trimap(r.trimap,im.shape)
    a,f=solve_matte(im,t)
    fr,ar,box=place(f,a,bg,r.x,r.y,r.width)
    x,y,w,h=box; patch=bg[y:y+h,x:x+w]
    fh=harmonize(fr,ar,patch)
    variants={'alpha':blend_alpha(fr,ar,bg,box),'poisson':blend_poisson(fr,ar,bg,box),
              'alpha_lab':blend_alpha(fh,ar,bg,box),'poisson_lab':blend_poisson(fh,ar,bg,box)}
    folder=OUT/str(r.id); folder.mkdir(parents=True,exist_ok=True)
    save_rgb(folder/'alpha.png',np.rint(a*255))
    save_rgb(folder/'trimap.png',t)
    ref=rgb(r.reference) if r.reference else None
    rows=[]
    for name,v in variants.items():
        save_rgb(folder/f'{name}.png',v)
        row={'pair':r.id,'method':name,**lab_errors(fh if name.endswith('_lab') else fr,ar,patch)}
        if ref is not None:
            row.update(image_metrics(v,ref))
            if min(w,h)>=64: row.update({f'roi_{k}':val for k,val in image_metrics(v[y:y+h,x:x+w],ref[y:y+h,x:x+w]).items()})
        rows.append(row)
    panels=[('Foreground',im),('Background',bg),('Trimap',t),('Alpha matte',a),*variants.items()]
    if ref is not None: panels.append(('Ground truth',ref))
    grid(panels,folder/'comparison.png')
    zoom=[(k,v[y:y+h,x:x+w]) for k,v in variants.items()]
    if ref is not None: zoom.append(('Ground truth',ref[y:y+h,x:x+w]))
    grid(zoom,folder/'zoom.png')
    return rows

def grid(panels,dest):
    cols=3; rows=(len(panels)+cols-1)//cols
    fig,axes=plt.subplots(rows,cols,figsize=(12,4*rows),squeeze=False)
    for ax in axes.flat: ax.axis('off')
    for ax,(name,im) in zip(axes.flat,panels):
        ax.imshow(im,cmap='gray',vmin=0,vmax=1 if im.dtype.kind=='f' else 255) if im.ndim==2 else ax.imshow(im); ax.set_title(name)
    fig.tight_layout(); dest.parent.mkdir(parents=True,exist_ok=True); fig.savefig(dest,dpi=160); plt.close(fig)


def evaluate_crops(crops):
    if crops.empty:
        return pd.DataFrame(columns=['crop','SAD','MSE','n_unknown']), pd.DataFrame(columns=['crop','radius','SAD','MSE','n_unknown'])
    baseline=[]; ablation=[]
    for r in crops.itertuples():
        if not path(r.alpha_gt).is_file():
            warnings.warn(f"Alpha ground truth belum ditemukan; crop dilewati: {r.alpha_gt}")
            continue
        im=rgb(r.foreground); t=load_trimap(r.trimap,im.shape); gt=gray(r.alpha_gt)/255
        x,y=int(r.x),int(r.y); sl=np.s_[y:y+200,x:x+200]
        if gt.shape!=(200,200) or t[sl].shape!=(200,200) or min(x,y)<0: raise ValueError("Crop alpha harus 200x200 dan berada di dalam foto.")
        unknown=t[sl]==128
        a,_=solve_matte(im,t,False)
        baseline.append({'crop':r.id,**alpha_metrics(a[sl],gt,unknown)})
        grid([('Input',im[sl]),('Trimap',t[sl]),('Prediksi',a[sl]),('Ground truth',gt)],OUT/'alpha_crops'/f'{r.id}.png')
        m=gray(r.rough_mask)
        if m.shape!=t.shape or not set(np.unique(m)).issubset({0,255}): raise ValueError("Mask kasar harus biner dan seukuran foto.")
        for radius in [3,7,15,25]:
            tt=trimap_from_mask(m,radius); aa,_=solve_matte(im,tt,False)
            ablation.append({'crop':r.id,'radius':radius,**alpha_metrics(aa[sl],gt,unknown)})
    return pd.DataFrame(baseline),pd.DataFrame(ablation)

def plot_ablation(df):
    if df.empty:
        return
    for metric in ['SAD','MSE']:
        fig,ax=plt.subplots(figsize=(7,4))
        for name,g in df.groupby('crop'):
            ax.plot(g.radius,g[metric],marker='o',label=name)
        ax.set(xlabel='Radius trimap (piksel)',ylabel=metric,xticks=[3,7,15,25]); ax.legend(); fig.tight_layout()
        fig.savefig(OUT/f'ablation_{metric}.png',dpi=160); plt.close(fig)


def survey(pairs):
    rng=random.Random(SEED); key=[]
    methods=['alpha','poisson','alpha_lab','poisson_lab']
    votes_path=path('data/votes.csv')
    votes=pd.read_csv(votes_path) if votes_path.exists() else pd.DataFrame(columns=['respondent','pair','label'])
    respondent_count=max(5,int(votes.respondent.max())) if not votes.empty else 5
    for pair in pairs.id:
        order=methods.copy(); rng.shuffle(order)
        panels=[]
        for label,method in zip('ABCD',order):
            for respondent in range(1,respondent_count+1):
                key.append({'respondent':respondent,'pair':str(pair),'label':label,'method':method})
            panels.append((label,rgb(OUT/str(pair)/f'{method}.png')))
        grid(panels,OUT/'survey'/f'{pair}.png')
    keys=pd.DataFrame(key); keys.to_csv(OUT/'survey_key.csv',index=False)
    if votes.empty: print('Suara responden belum diisi.'); return
    votes['pair']=votes['pair'].astype(str)
    if votes.duplicated(['respondent','pair']).any(): raise ValueError('Satu pilihan per responden dan pasangan.')
    label_key=keys.drop_duplicates(['pair','label']).drop(columns='respondent')
    decoded=votes.merge(label_key,on=['pair','label'],how='left',validate='many_to_one')
    if decoded.method.isna().any(): raise ValueError('Pilihan responden tidak valid.')
    counts=decoded.groupby('pair').respondent.nunique()
    if any(counts.get(str(k),0)<5 for k in pairs.id): print('Penilaian belum lengkap: perlu 5 responden per pasangan.')
    decoded.groupby(['pair','method']).size().unstack(fill_value=0).reindex(columns=methods,fill_value=0).to_csv(OUT/'votes_summary.csv')


def run_all():
    OUT.mkdir(exist_ok=True)
    photos,pairs,crops=read_manifest()
    for r in photos.itertuples():
        grid([('Foto asli',rgb(r.file)),('Frame NRP',rgb(r.nrp_frame))],OUT/'dataset'/f'{Path(r.file).stem}.png')
    rows=[]
    for r in pairs.itertuples(): rows.extend(experiment(r))
    metrics=pd.DataFrame(rows); metrics.to_csv(OUT/'composite_metrics.csv',index=False)
    alpha,ablation=evaluate_crops(crops)
    alpha.to_csv(OUT/'alpha_metrics.csv',index=False); ablation.to_csv(OUT/'ablation.csv',index=False)
    plot_ablation(ablation); survey(pairs)
    return metrics,alpha,ablation


def demo(foreground,background,mask,x,y,width,method='alpha',radius=7,threshold=.5,strength=0):
    im=rgb(foreground); bg=rgb(background); t=gray(mask)
    if t.shape!=im.shape[:2]: raise ValueError('Ukuran mask tidak sesuai.')
    if set(np.unique(t)).issubset({0,255}): t=trimap_from_mask(t,radius)
    elif set(np.unique(t))!={0,128,255}: raise ValueError('Mask harus biner 0/255 atau trimap 0/128/255.')
    a,f=solve_matte(im,t); fr,ar,box=place(f,a,bg,x,y,width)
    x,y,w,h=box
    if strength: fr=harmonize(fr,ar,bg[y:y+h,x:x+w],strength)
    if method=='alpha': result=blend_alpha(fr,ar,bg,box)
    elif method=='poisson': result=blend_poisson(fr,ar,bg,box,threshold)
    else: raise ValueError('Metode tidak dikenal.')
    save_rgb(OUT/'demo.png',result)
    return result
