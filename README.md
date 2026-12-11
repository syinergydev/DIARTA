# DIARTA Interior — konsep redesign

Buka `index.html` (atau jalankan `npx serve .` / ekstensi Live Server di VS Code).

## Mengedit konten
Semua teks, daftar proyek, testimoni, FAQ, artikel, kontak, dan tautan sosial ada di **content.py**.
Setelah mengedit: `python build.py` (butuh Python 3 + Pillow) lalu semua halaman dibuat ulang.
- Tambah proyek: tambahkan foto ke `img/`, tambahkan satu entri di `PROJECTS` → halaman detail dibuat otomatis.
- Baris bertanda `# VERIFIKASI` = data di arsip lama saling berbeda; mohon dikonfirmasi pemilik.

## Catatan data arsip
- Hanya ±12 foto di arsip yang benar-benar proyek DIARTA (kitchen set aluminium, TV cabinet/backdrop, visualisasi RS, kumpulan kitchen set). Foto artikel (apartemen, Taylor Swift, lampion Petra, interior bergaya country) berasal dari sumber luar dan TIDAK dipakai.
- Screenshot testimoni WhatsApp tidak dipakai (memuat data pribadi pelanggan); teks testimoni diambil dari halaman Testimony.
- Nomor rekening, nama penanggung jawab, dan harga promo lama (2017–2018) tidak dipublikasikan.
