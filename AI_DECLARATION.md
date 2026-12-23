# Deklarasi Penggunaan AI

| Elemen | Keterangan |
|---|---|
| Alat dan versi | ChatGPT, digunakan pada Desember 2026. |
| Tujuan penggunaan | Membantu memahami instruksi CPMK 4, memperbaiki notebook dan pipeline|
| Prompt utama | Meminta bantuan memahami tugas CPMK 4 dan menyusun garis besar pipeline |
| Perubahan yang diketahui dilakukan mahasiswa | Mahasiswa menyediakan dataset dan `alpha_gt.csv`, menempatkan label di `data/ground_truth/`, menggunakan panel untuk Google Form, lalu menyediakan ekspor respons. |

## Kesalahan AI yang ditemukan dan diperbaiki

Pada pemrosesan ekspor Form, tabel kunci metode dapat menyisakan kolom `respondent` ganda sehingga ringkasan gagal. Perbaikan menghapus kolom responden dari tabel kunci sebelum merge. Hasil kemudian diperiksa melalui tujuh respons dan 28 pilihan.

## Batas bantuan AI

AI menyusun garis besar pipelinenya. Mahasiswa memeriksa klaim, memahami metode dan keterbatasannya, lalu menyuntingnya.