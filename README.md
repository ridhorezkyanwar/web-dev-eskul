# Web Dev Eskul — Profil HTML, CSS, dan JavaScript

<p align="center">
  <a href="https://web-dev-eskul.vercel.app/"><img src="https://img.shields.io/badge/Live_Demo-Vercel-000000?style=for-the-badge&logo=vercel" alt="Live demo on Vercel" /></a>
</p>

Repositori latihan web development yang menampilkan profil singkat, materi yang dipelajari, video embed, dan form demonstrasi.

## Jalankan secara lokal

Buka `index.html` atau `baru.html` di browser. Tidak diperlukan Node.js, package manager, atau langkah build.

## Berkas utama

- `index.html` — entry point root yang mengarahkan ke halaman utama.
- `baru.html` — halaman profil dengan markup semantik dan form latihan.
- `style.css` — tata letak responsif, fokus keyboard, dan pengaturan reduced motion.
- `script.js` — pesan formulir di sisi klien dan tahun footer.

## Batasan form

Form hanya menunjukkan pesan demo. Tidak ada backend, email yang dikirim, atau penyimpanan data. Jangan masukkan informasi pribadi sungguhan ke form latihan.

## Pemeriksaan otomatis

`tests/test_site.py` memeriksa struktur HTML, target anchor internal, aset lokal, field form wajib, dan memastikan tidak ada panggilan backend atau penyimpanan data. Jalankan:

```bash
python3 -m unittest discover -s tests -v
```

CI menjalankan pemeriksaan yang sama pada setiap push dan pull request ke `main`.

## Catatan

Video memerlukan koneksi internet. Halaman menggunakan YouTube privacy-enhanced embed, tetapi ketersediaan video tetap bergantung pada penyedia eksternal.
