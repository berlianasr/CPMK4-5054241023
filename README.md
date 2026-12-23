# CPMK 4 — Matting dan Compositing

Berliana Sarlita Rahajeng (5054241023), Track M. Assignment digit 023 gives Poisson `MIXED_CLONE`; closed-form matting is used for alpha estimation. The comparison covers alpha blending and Poisson cloning, each before and after Lab color harmonization.

## Isi dan status data

`data/raw/` berisi 10 foto utama dan 10 frame pendamping. Frame pendamping memperlihatkan kartu NRP dan tanggal, dan seluruh 20 berkas masih memiliki EXIF. Manifest menandai foto 1–2 sebagai foreground bertepi halus serta pasangan p01 dan p04 sebagai perbedaan pencahayaan. Pastikan pernyataan kepemilikan foto dan izin penggunaan sesuai kondisi sebenarnya.

Mask 1 berasal dari label yang sudah tersedia. Mask 2–4 adalah polygon kasar, bukan anotasi piksel presisi; detail tepi boneka, botol transparan, dan tas perlu ditinjau pada overlay. `data/alpha_gt.csv` mencatat dua crop berukuran 200×200 (`c01`, `c02`), dan `data/ground_truth/` berisi alpha grayscale bertingkat.

Google Form menghasilkan 7 respons (28 pilihan). Ringkasan hitungan pilihan per metode ada di `outputs/votes_summary.csv`; kunci pemetaan label A–D ke metode ada di `outputs/survey_key.csv` dan tidak boleh dibagikan kepada responden.

## Menjalankan ulang

Dari folder proyek, pasang dependensi lalu jalankan:

```powershell
python -m pip install -r requirements.txt
python run_all.py
```

`run_all.py` membuat ulang gambar kerja 1000×1000 dengan orientasi EXIF, membuat mask/trimap, lalu menjalankan eksperimen, metrik, ablation, panel survei, dan ringkasan suara. File sumber tetap berada di `data/raw/`; input anotasi alpha (`data/ground_truth/` dan `data/alpha_gt.csv`) serta respons (`data/votes.csv`) juga perlu tersedia. Notebook Colab yang ikut dalam proyek ada di `notebooks/CPMK4_5054241023.ipynb`; cell ekspor menulis skrip runtime dan tidak menimpa dokumentasi proyek.

## Batas evaluasi

SAD/MSE dihitung pada area unknown dari dua crop berlabel manual, tetapi hasilnya perlu ditafsirkan bersama inspeksi overlay. PSNR/SSIM/LPIPS hanya dihitung pada dua pasangan dengan foto acuan. Penilaian subjektif memiliki tujuh responden.

## Berkas analisis tugas

`HIPOTESIS.md` berisi hipotesis yang dicatat sebelum eksperimen dan `LOGBOOK.md` mencatat progres. Notebook memuat draf analisis hipotesis, ablation, dan tiga kasus gagal berbantuan AI dengan tautan ke bukti visual.

## Presentasi

Presentasi 14 slide dan PDF hasil ekspor tersedia di outputs/CPMK4_5054241023_Presentasi.pptx dan outputs/CPMK4_5054241023_Presentasi.pdf. Susunannya memakai template Slide TC IF.
