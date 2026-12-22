# Google Form - Evaluasi Visual Komposit

## Pengaturan

- Judul: Evaluasi Visual Hasil Image Compositing
- Deskripsi: Pilih satu hasil komposit yang paling realistis untuk setiap pasangan. Gunakan gambar A-D yang ditampilkan pada pertanyaan. Penilaian anonim, tidak meminta nama atau alamat surel. Target lima responden.
- Empat pertanyaan wajib, tipe pilihan ganda.
- Pilihan pada setiap pertanyaan: A, B, C, D.
- Jangan menampilkan `outputs/survey_key.csv` kepada responden.

## Pertanyaan

1. Pasangan p01 - Tanaman pada latar meja: dari hasil A-D, mana yang tampak paling realistis?
2. Pasangan p02 - Boneka pada latar kursi: dari hasil A-D, mana yang tampak paling realistis?
3. Pasangan p03 - Botol pada latar meja kayu: dari hasil A-D, mana yang tampak paling realistis?
4. Pasangan p04 - Tas pada latar kursi: dari hasil A-D, mana yang tampak paling realistis?

Untuk tiap pertanyaan, sisipkan panel anonim dari `outputs/survey/pXX.png`. Urutan A-D diacak per pasangan dan sama untuk semua responden; kunci pemetaan disimpan terpisah di `outputs/survey_key.csv`.

## CSV respons

Setelah menerima jawaban, ekspor sebagai CSV dan petakan setiap baris ke format `respondent,pair,label` di `data/votes.csv`. Jangan mengisi respons contoh atau membuat jawaban responden fiktif.
