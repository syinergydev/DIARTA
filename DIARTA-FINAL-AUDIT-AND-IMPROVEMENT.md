# DIARTA Interior — Laporan Versi 4

Tanggal: 11 Desember 2026

## 1. Catatan tentang screenshot

Screenshot yang Anda kirim menampilkan build lama yang sudah ter-deploy di `syinergydev.github.io/DIARTA`, bukan versi 3. Versi 4 belum diunggah. Setelah pemilik menyetujui, unggah ulang folder `diarta-website-v4` untuk menggantikan build lama.

## 2. Yang berubah

**Hero beranda**
- Tiga foto DIARTA berganti otomatis setiap 4,5 detik, dengan indikator progres di bawah.
- Tombol panah dan titik navigasi tersedia. Carousel berhenti saat kursor berada di atasnya atau saat fokus keyboard di dalamnya.
- Foto mengisi bingkai penuh (cover). Di desktop rasionya 21:9, di HP 4:3.

**Layout 50/50 di desktop**
- Profil perusahaan: foto kiri, teks dan statistik kanan.
- Video: iframe kiri, teks kanan.
- Proses kerja: foto kiri, langkah-langkah kanan.
- Keunggulan: judul kiri, dua kolom poin kanan.
- Detail proyek dan artikel: foto kiri, judul dan tombol kanan.
- Kontak: informasi dan peta kiri, formulir kanan.

**Layout di HP**
- Daftar layanan dan artikel ditampilkan berdampingan: thumbnail kiri, teks kanan.
- Testimoni dibuat geser samping, sehingga tidak memanjang ke bawah.
- Keunggulan dan jenis proyek memakai dua kolom.
- Foto besar pada bagian 50/50 tetap bertumpuk di bawah teks, dengan rasio yang lebih ringkas. Di lebar 390px, dua kolom penuh membuat teks terlalu sempit.

**Halaman lain**
- Setiap halaman utama (Tentang, Layanan, Portofolio, Testimoni, Artikel, FAQ, Kontak) cukup satu foto di header, berdampingan dengan teks.

**Portofolio**
- Grid 4 kolom di desktop, 3 di tablet, 2 di HP, semua dengan bingkai 4:3 dan foto mengisi penuh.
- Kategori "Materi Promosi" berisi brosur dan visual promo lama.

## 3. Panjang halaman (tinggi scroll, px)

| Halaman | HP 390px v3 | HP 390px v4 | Desktop 1440px v3 | Desktop 1440px v4 |
|---|---:|---:|---:|---:|
| Beranda | 11.556 | 7.745 | 8.189 | 7.909 |
| Tentang | 6.069 | 4.958 | 4.504 | 4.211 |
| Layanan | 6.949 | 4.665 | 5.936 | 5.304 |
| Portofolio | 8.267 | 4.892 | 3.660 | 3.877 |
| Testimoni | 6.431 | 2.358 | 3.761 | 3.916 |
| Artikel | 4.302 | 2.939 | 3.320 | 3.712 |

Catatan: beberapa halaman desktop v4 sedikit lebih tinggi karena layout 50/50 memberi ruang foto yang lebih besar.

## 4. Pengujian

- Overflow horizontal: 0 kasus di 13 lebar layar dan 26 halaman.
- Gambar rusak: 0. Semua gambar lazy-load terverifikasi termuat setelah halaman digulir.
- Tautan lokal: semua ada.
- Carousel: berpindah otomatis dari slide 1 ke slide 2 dalam 4,8 detik.
- Formulir kontak: validasi berfungsi. Pesan WhatsApp berisi nama, layanan, lokasi, dan kebutuhan, dikirim ke 0812-1371-8873.
- Filter portofolio, tutup menu dengan Escape, dan tombol konsultasi hero: berfungsi.

Belum diuji: video YouTube yang benar-benar bermain (sandbox tanpa internet), animasi GSAP, font Google, dan perangkat fisik iPhone, Android, Safari, serta Firefox.

## 5. Yang perlu dikonfirmasi pemilik

1. **Video** `S1bz7MvLqpg` (judul "Video DIARTA Interior"). ID ini diambil dari halaman kontak arsip lama DIARTA. Pastikan itu video yang diinginkan. Jika tidak, ganti `VIDEO["id"]` di `content.py` lalu jalankan `python3 build.py`.
2. Email `cs@diartainterior.com`, harga "mulai Rp 3 juta per m²", lokasi Gresik, durasi garansi, status CV, dan nama RS pada visualisasi.
3. Harga pada materi promosi lama (brosur 2017 dan visual promo 2018) sudah diberi keterangan periode. Putuskan apakah materi ini tetap ditampilkan.
4. Foto visualisasi rumah sakit adalah render 3D. Keterangan di situs sudah menyatakannya.

## 6. Yang tidak dipakai

- Screenshot testimoni WhatsApp: memuat nomor dan percakapan pelanggan.
- Screenshot profil Instagram 2020: statistik lama, bukan dokumentasi pekerjaan.
- Foto editorial pihak luar (apartemen, lampion, interior country).
- Banner ikon dan logo kecil, selain logo dan favicon.
- ZIP KSP: proyek perusahaan lain.

## 7. Status deployment

Tidak ada upload atau publikasi. Deployment menunggu persetujuan pemilik.
