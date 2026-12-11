# Audit & Perbaikan DIARTA Interior

Tanggal pemeriksaan: 11 Desember 2026  
Sumber: `diarta-redesign.zip` (redesign) dan `DIARTA-Website-Reference.zip` (arsip situs lama).

## 1. Ruang lingkup

- Memeriksa 20 halaman HTML pada redesign: Beranda, Tentang, Layanan, Portofolio, Testimoni, Artikel, FAQ, Kontak, 8 detail proyek, dan 4 detail artikel.
- Memeriksa `assets/style.css`, `assets/main.js`, `build.py`, `content.py`, `README.md`, dan aset gambar lokal.
- Menggunakan arsip lama sebagai referensi fakta dan aset; tidak mengambil foto editorial pihak luar sebagai foto proyek DIARTA.
- Tidak mengubah konten fakta, harga, alamat, nomor telepon, testimoni, atau klaim bisnis yang membutuhkan konfirmasi pemilik.

## 2. Hasil audit awal

### Temuan P1 — Navigasi tablet berpotensi terlalu padat

Header memiliki delapan tautan navigasi, tombol konsultasi, dan identitas merek. Sebelum perbaikan, menu hamburger baru aktif pada lebar 900px, sehingga rentang 901–1024px masih memakai navigasi desktop yang berpotensi terlalu sempit.

**Perbaikan:** menu hamburger dan panel navigasi sekarang aktif sampai 1024px. Tombol konsultasi header disembunyikan pada breakpoint tersebut agar header tidak berdesakan. Posisi panel juga memperhitungkan safe-area perangkat.

### Temuan P1 — Konten bisa tersembunyi saat animasi eksternal lambat/gagal

Sebelumnya kelas `js` dipasang di `<head>` sebelum GSAP dan ScrollTrigger selesai dimuat. CSS menyembunyikan elemen `[data-r]` dan `[data-reveal]` ketika kelas tersebut aktif. Jika CDN lambat atau gagal, pengguna dapat melihat konten terlambat sebelum fallback JavaScript berjalan.

**Perbaikan:** kelas `js` sekarang baru diaktifkan oleh `main.js` setelah GSAP dan ScrollTrigger tersedia. Jika dependency gagal dimuat, konten tetap terlihat tanpa animasi.

### Temuan P1 — Preferensi reduced-motion

Situs sudah memiliki aturan CSS `prefers-reduced-motion`, dan carousel sudah menghormati preferensi tersebut. Namun, pengaktifan animasi GSAP perlu dibatasi juga agar tidak menjalankan reveal saat pengguna meminta pengurangan gerak.

**Perbaikan:** mode animasi tidak diaktifkan jika `prefers-reduced-motion: reduce` terdeteksi. Konten tetap tampil normal.

### Temuan P2 — Penyempurnaan responsif

- Ditambahkan `min-width: 0` pada anak grid utama untuk mengurangi risiko item teks/gambar memaksa lebar kolom.
- Pada HP, heading kelompok section dan tautan pendamping sekarang ditata vertikal agar tidak berdesakan.
- Padding bagian atas halaman, baris layanan, formulir, dan tombol WhatsApp mengambang disesuaikan untuk layar kecil serta safe-area.

### Temuan P2 — Aksesibilitas navigasi dan formulir

- Navigasi mobile kini menutup ketika pengguna menekan Escape atau mengetuk area di luar header.
- Saat menu dibuka, fokus diarahkan ke tautan pertama.
- Tombol menu memperbarui `aria-expanded` sebagai string boolean.
- Validasi nama dan kebutuhan pada formulir kini mengatur `aria-invalid` sesuai keadaan field.

## 3. Validasi teknis setelah perbaikan

| Pemeriksaan | Hasil |
|---|---:|
| Halaman HTML | 20 ditemukan |
| Referensi lokal gambar/tautan yang hilang | 0 |
| Gambar tanpa atribut alt | 0 |
| Halaman tanpa meta viewport | 0 |
| Halaman tanpa meta description | 0 |
| ID HTML duplikat | 0 |
| `python -m py_compile build.py content.py` | Lulus |
| `node --check assets/main.js` | Lulus |
| `python build.py` | Berhasil membangun ulang halaman |

## 4. Aset visual

Redesign menggunakan 15 file gambar lokal: logo/favicon dan dokumentasi proyek seperti kitchen set aluminium, TV backdrop/cabinet, gambar kerja, serta dokumentasi interior rumah sakit. Semua file gambar yang dirujuk halaman tersedia secara lokal.

Arsip referensi juga berisi foto editorial/topik luar (misalnya apartemen, artikel desain, dan gambar promosi lama). Foto-foto tersebut tidak otomatis diperlakukan sebagai portofolio proyek DIARTA. Pertahankan hanya foto yang memang teridentifikasi sebagai dokumentasi pekerjaan DIARTA.

## 5. Hal yang belum dapat dinyatakan selesai

Audit kode dan validasi struktur berhasil, tetapi pemeriksaan visual browser penuh pada seluruh viewport belum dapat diselesaikan di lingkungan ini karena proses Chromium headless tidak menghasilkan screenshot. Karena itu, **belum boleh diklaim bahwa semua halaman telah lulus visual QA**.

Viewport yang wajib diuji pada browser perangkat nyata/Playwright sebelum publikasi:

- Desktop: 1440px dan 1200px
- Laptop/tablet: 1024px, 900px, 820px, 768px
- Mobile: 640px, 430px, 390px, 360px

Hal yang harus dilihat: tidak ada horizontal overflow, header/menu tidak menutup konten, foto tidak terpotong secara tidak sengaja, CTA tidak bertumpuk dengan tombol WhatsApp, kartu portofolio seimbang, formulir mudah diisi, dan semua teks tetap terbaca.

## 6. Data yang harus dikonfirmasi pemilik DIARTA

Jangan mengubah nilai berikut berdasarkan tebakan:

1. **Email:** redesign memakai `cs@diartainterior.com`; arsip lama juga memuat beberapa alamat email lain. Pastikan alamat yang aktif sebelum situs dipublikasikan.
2. **Harga:** redesign menampilkan “Harga mulai Rp 3 juta per m¹”. Arsip lama memuat beberapa angka/harga promosi yang berbeda dan berasal dari periode lama. Konfirmasi harga terkini dan satuan yang benar.
3. **Lokasi Gresik:** alamat “PPS 2 Discovery Timur, Gresik” ditandai perlu verifikasi pada data sumber redesign. Pastikan apakah itu kantor, titik layanan, atau hanya titik peta.
4. **Garansi dan klaim layanan:** durasi garansi, gratis pengiriman/pemasangan, kapasitas produksi, serta klaim operasional perlu disetujui pemilik sebelum menjadi janji publik.
5. **Profil badan usaha dan tim:** konfirmasi istilah badan usaha, status terdaftar, dan klaim latar pendidikan sebelum final.

## 7. Status

- Perbaikan kode responsif, navigasi, progressive enhancement, reduced-motion, dan validasi aksesibilitas dasar: **diterapkan pada salinan redesign**.
- Konten dan fakta bisnis: **dipertahankan, menunggu konfirmasi pada butir di atas**.
- Browser visual QA lintas perangkat: **belum selesai**.
- Deployment ke website live: **tidak dilakukan**.
