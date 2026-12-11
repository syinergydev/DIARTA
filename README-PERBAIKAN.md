# DIARTA Interior — paket redesign setelah audit

Paket ini adalah salinan kerja statis. Buka `index.html` langsung atau jalankan server lokal:

```bash
python3 -m http.server 8000
```

Lalu buka `http://localhost:8000`.

## Sumber edit konten

- Semua konten terpusat di `content.py`.
- Gambar proyek berada di `img/`.
- Setelah mengubah `content.py`, jalankan `python3 build.py` untuk membangun ulang seluruh HTML.
- Jangan mengubah file HTML hasil build secara manual jika perubahan seharusnya bersifat global; ubah `build.py`, `content.py`, atau `assets/style.css` sesuai kebutuhan.

## Perubahan audit

Lihat `AUDIT-DIARTA-REVISI.md` untuk temuan, perbaikan yang diterapkan, hasil validasi, dan data bisnis yang perlu dikonfirmasi.

## Catatan sebelum publikasi

Paket ini belum dianggap lulus visual QA. Uji seluruh halaman pada desktop, tablet, dan HP serta konfirmasi email, harga, alamat, dan klaim bisnis sebelum deployment.
