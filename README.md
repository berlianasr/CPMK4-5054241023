# CPMK 4 - Matting dan Compositing

Berliana Sarlita Rahajeng (5054241023), Track M. Metode yang dibandingkan adalah alpha blending dan Poisson `MIXED_CLONE`, sebelum dan sesudah harmonisasi warna Lab. Alpha matte dihitung dengan closed-form matting.

## Dataset dan label

ZIP menyediakan 10 foto utama dan 10 frame pendamping. Mask tanaman adalah label awal proyek. Notebook membentuk rough mask polygon untuk tiga foreground lain dan menyimpan trimap 0/128/255. Rough mask harus diperiksa pada overlay sebelum hasilnya dianggap presisi.

Alpha ground truth tidak dibuat otomatis. SAD/MSE alpha hanya dilaporkan jika crop alpha independen sudah dianotasi dan dicatat di `data/alpha_gt.csv`. Tanpa label itu, metrik alpha dilewati dan dicatat demikian.

## Menjalankan

Buka notebook Colab, jalankan berurutan, tinjau overlay mask dan posisi objek, lalu jalankan eksperimen. `run_all.py` menjalankan pipeline yang sama di Python dengan dependensi pada `requirements.txt`.

## Evaluasi subjektif

Empat hasil untuk tiap pasangan ditampilkan sebagai A-D dengan urutan metode acak. Form meminta responden memilih komposit yang tampak paling realistis. Jangan bagikan `outputs/survey_key.csv` kepada responden. Target minimal lima respons.

## Etika dan keterbatasan

Jangan menyatakan izin penggunaan foto tanpa memeriksa kondisi sebenarnya. Survei tidak meminta nama atau alamat surel. Foto acuan hanya tersedia untuk dua pasangan, jadi PSNR/SSIM/LPIPS tidak mewakili seluruh set.
