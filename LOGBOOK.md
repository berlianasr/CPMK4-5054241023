# Logbook

| Tanggal | Kegiatan | Hasil/progres | Langkah berikutnya |
|---|---|---|---|
| 22-12-2026 | Memeriksa notebook dan ZIP | ZIP berisi 10 foto dan 10 frame NRP. Mask/trimap tidak lengkap; pipeline dan manifest mencakup empat pasangan. | Jalankan notebook, periksa rough masks dan hasil komposit. Catat angka aktual; alpha SAD/MSE hanya setelah anotasi independen tersedia. |
| 22-12-2026 | Menjalankan pipeline dan mengolah Google Form | Empat panel A-D dibuat; 7 respons lengkap dipetakan (28 pilihan). Alpha mendapat 24 suara; alpha+Lab 3; Poisson 1; Poisson+Lab 0. Metrik dan ablation tersimpan di outputs. | Tinjau kesimpulan di notebook dan tambahkan URL Form bila ingin dicatat pada laporan. |
| 22-12-2026 | Audit bukti foto dan label | 20 berkas raw menyimpan EXIF; 10 frame NRP menampilkan kartu NRP/tanggal dan adegan yang cocok. Mask 2–4 diperiksa sebagai polygon kasar, bukan anotasi presisi. Dua crop alpha berukuran 200×200 dan memiliki grayscale bertingkat. Ringkasan angka faktual ditambahkan ke notebook; analisis interpretatif tetap menunggu penulis tugas. | Pastikan pernyataan izin foto benar; putuskan apakah perlu foto ulang frame 3 NRP karena kartu menutupi bagian bawah botol. Tulis sendiri analisis hasil dan validasi akhir crop alpha. |

| 23-12-2026 | Uji reproduksibilitas lokal | python run_all.py berhasil dijalankan dari virtual environment proyek. Gambar kerja dan trimap dibuat ulang dari data/raw; tabel metrik, ablation, panel, dan ringkasan suara berhasil dibuat. | Tinjau temuan interpretatif dan lengkapi tiga analisis kasus gagal sendiri sesuai instruksi tugas; rekam demonstrasi mahasiswa dan ekspor presentasi final. |

| 23-12-2026 | Menyusun presentasi dan ekspor PDF | Deck 14 slide dibuat dari template IF, memakai tabel, grafik ablation dan panel hasil; render diperiksa dan dua tabrakan teks-gambar diperbaiki. | Rekam video demonstrasi dengan wajah dan suara mahasiswa; pastikan izin foto dan seluruh klaim sesuai kondisi sebenarnya. |
