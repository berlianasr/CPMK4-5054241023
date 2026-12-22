# Deklarasi Penggunaan AI

| Elemen | Keterangan |
|---|---|
| Alat dan versi | ChatGPT, Codex berbasis GPT-6, digunakan pada 22 Desember 2026. |
| Tujuan penggunaan | Memahami instruksi CPMK 4, membantu menyusun dan memperbaiki notebook/pipeline, menyiapkan panel evaluasi Google Form, serta memproses CSV respons. |
| Prompt utama | “Pahami tugas CPMK 4 ini. Kemudian kerjakan di notebook yang sudah ada di folder ini dan datasetnya aku taruh di zip. Kerjakan lengkap semua hingga selesai (stop di sampai pembuatan gform). Kerjakan semaksimal mungkin tanpa perlu campurtanganku.” Instruksi lanjutan meminta gambar panel untuk Form dan pengolahan CSV respons. |
| Berkas/bagian yang dibantu | Notebook `CPMK4_5054241023_Colab_Revisi (1).ipynb`; `pipeline.py`, `prepare_annotations.py`, `import_form_responses.py`, `run_all.py`; serta README, hipotesis, logbook, dan keluaran eksperimen/survei. |
| Perubahan dan pemeriksaan mahasiswa | Mahasiswa menyediakan `alpha_gt.csv`, memasukkan citra ground truth ke `data/ground_truth`, menggunakan panel gambar yang dibuat untuk Form, lalu memberikan ekspor respons Form untuk diproses. Mahasiswa tetap perlu meninjau kode, rough mask, keluaran, dan semua klaim laporan sebelum dikumpulkan. |

## Kesalahan AI yang ditemukan dan diperbaiki

Pada pemrosesan respons Form, penggabungan tabel sempat menyisakan kolom `respondent` ganda sehingga kode ringkasan mengakses nama kolom yang tidak tersedia dan gagal. Kesalahan terlihat dari traceback saat skrip dijalankan. Perbaikannya adalah menghapus kolom responden dari tabel kunci metode sebelum merge, kemudian menjalankan ulang impor dan memeriksa ringkasan suara.

## Batas bantuan AI

AI membantu kode dan pengolahan data. Sesuai instruksi tugas, perbandingan hipotesis dengan hasil, interpretasi ablation, analisis tiga kasus gagal, dan kesimpulan akhir harus ditulis sendiri oleh mahasiswa berdasarkan keluaran eksperimen. Bagian tersebut sengaja disediakan sebagai kerangka di notebook.
