# -*- coding: utf-8 -*-
# =====================================================================
# KONTEN DIARTA INTERIOR — edit di sini, lalu jalankan:  python build.py
# Semua teks diambil dari arsip desain-interiorsurabaya.com.
# Baris bertanda  # VERIFIKASI  = data di arsip saling berbeda / sudah lama.
# =====================================================================
SITE = dict(
    name="DIARTA Interior", short="DIARTA", since=2010,
    tagline="Interior Architecture · Custom Furniture · Design & Build",
    wa="6281213718873", wa_show="0812-1371-8873", tel="081213718873",
    email="cs@diartainterior.com",  # VERIFIKASI: halaman Kontak lama memakai email lain
    price_note="Harga mulai Rp 3 juta per m¹",  # VERIFIKASI: arsip memuat 1,8–3,5 juta (promo lama)
    locations=[
        dict(k="Kantor", name="Kantor Sidoarjo", addr="Jl. Bukit Kismadani 12 No. 47, Bluru Kidul, Sidoarjo 61233"),
        dict(k="Workshop", name="Workshop Produksi Jombang",
             addr="Jl. Jogoloyo – Totok Kerot, Jogoroto (depan Samsat Jombang, samping Indomaret), Mojoagung, Jombang 61485"),
        dict(k="Gresik", name="Lokasi Gresik", addr="PPS 2 Discovery Timur, Gresik"),  # VERIFIKASI: hanya muncul sebagai titik peta
    ],
    social=[
        ("Facebook", "https://www.facebook.com/DiartaInterior/", "facebook"),
        ("Instagram", "https://www.instagram.com/diartainterior/", "instagram"),
        ("Threads", "https://www.threads.com/@diartainterior", "threads"),
        ("YouTube", "https://www.youtube.com/channel/UCo2UxZmVil14rqwF-BnDMXQ", "youtube"),
        ("TikTok", "https://www.tiktok.com/@diartainteriorkit", "tiktok"),
        ("LinkedIn", "https://l1nk.dev/nby51ft", "linkedin"),
    ],
)

# Hero: tepat 3 slide. fit="cover" hanya untuk foto yang memang 16:9; selain itu "contain" (tanpa potong).
HERO = [
    dict(img="kitchen-aluminium-selesai", w=1280, h=720, fit="cover", alt="Kitchen set aluminium kuning-putih hasil pekerjaan DIARTA", cap="Kitchen set aluminium", tag="Custom Furniture"),
    dict(img="tv-backdrop", w=1200, h=900, fit="cover", alt="TV backdrop dan kabinet custom dengan rak display", cap="TV backdrop & kabinet", tag="Interior Architecture"),
    dict(img="kitchen-aluminium-pemasangan", w=1280, h=960, fit="cover", alt="Pemasangan kabinet kitchen set di lokasi klien", cap="Pemasangan di lokasi", tag="Design & Build"),
]

# Layanan. img=None → tampil tanpa foto (tidak memakai foto yang bukan proyek DIARTA).
SERVICES = [
    dict(id="rumah", t="Interior Rumah Tinggal", img="tv-backdrop", w=1200, h=900,
         d="Interior rumah pribadi, perumahan, villa, dan apartemen: ruang tamu, ruang keluarga, kamar tidur, kamar anak, ruang makan, dan ruang kerja, dirancang custom sesuai kebutuhan penghuni."),
    dict(id="kitchen", t="Kitchen Set", img="kitchen-aluminium-selesai", w=1280, h=720,
         d="Kitchen set dan pantry custom: bagian bawah, kabinet gantung, rak piring, dan backdrop dapur. Tersedia varian HPL maupun aluminium."),
    dict(id="rs", t="Interior Rumah Sakit & Fasilitas Publik", img="rumah-sakit-lantai-1", w=724, h=1024,
         d="Perencanaan dan pengerjaan interior rumah sakit, sekolah, dan area layanan publik, termasuk meja farmasi, nurse station, dan resepsionis."),
    dict(id="furniture", t="Custom Furniture", img="tv-cabinet", w=1040, h=780,
         d="Furniture dibuat sesuai ukuran ruang dan selera: meja TV, ranjang, meja rias, meja makan, sofa, bench, dan lainnya."),
    dict(id="db", t="Design & Build", img="kitchen-aluminium-pemasangan", w=1280, h=960,
         d="Satu tim dari survey, konsep, gambar kerja, rencana anggaran biaya, produksi di workshop sendiri, hingga pemasangan."),
]
SERVICES_MORE = [
    ("Interior Kantor", "Meja staf, manajer, dan direktur, meja meeting, resepsionis, workstation dan partisi, credenza, serta backdrop logo perusahaan."),
    ("Lemari & Storage", "Lemari pakaian built-in, rak bawah tangga, rak file, rak buku, loker, credenza, dan mobile drawer."),
    ("Meja Kerja & Meeting", "Meja kerja, meja rapat, meja laboratorium, dan meja kasir untuk kantor, sekolah, dan fasilitas layanan."),
    ("Partisi & Backdrop", "Dinding partisi, backdrop, sekat ruang, pintu lipat harmonika, dan pintu geser."),
    ("Furniture Komersial", "Display produk dan showcase, meja kasir, serta interior toko, outlet, dan kafe."),
]

# Portofolio — hanya foto proyek DIARTA yang ada di arsip. Nama/lokasi proyek tidak ada di arsip, jadi tidak diisi.
PROJECTS = [
    dict(id="kitchen-aluminium-selesai", cat="Kitchen Set", t="Kitchen set aluminium, hasil akhir", img="kitchen-aluminium-selesai", w=1280, h=720,
         d="Kitchen set aluminium dengan panel kuning dan rangka putih, lengkap dengan kabinet gantung dan kabinet bawah.",
         more=["kitchen-aluminium-selesai-2", "kitchen-aluminium-selesai-3", "kitchen-aluminium-detail", "kitchen-aluminium-pemasangan"]),
    dict(id="tv-backdrop", cat="Residential Interior", t="TV backdrop dan kabinet", img="tv-backdrop", w=1200, h=900,
         d="Backdrop TV dengan rak display bertingkat dan meja TV melayang, dipadukan dengan dinding bermotif.", more=["tv-cabinet"]),
    dict(id="kitchen-koleksi", cat="Kitchen Set", t="Ragam kitchen set", img="kitchen-koleksi", w=768, h=1086,
         d="Kumpulan kitchen set DIARTA dalam berbagai warna dan finishing, dari hitam, kayu, hingga oranye.", more=[]),
    dict(id="rumah-sakit-lantai-1", cat="Healthcare & Public Space", t="Interior rumah sakit, Lantai 1", img="rumah-sakit-lantai-1", w=724, h=1024,
         d="Kumpulan visualisasi 3D desain area lantai 1 rumah sakit: ruang tunggu, farmasi, kafe, dan kasir. Ini render desain, bukan foto bangunan jadi. Nama pada papan di visualisasi: RS Petrokimia Gresik.", more=[]),
    dict(id="tv-cabinet", cat="Custom Furniture", t="TV cabinet custom", img="tv-cabinet", w=1040, h=780,
         d="Meja TV dengan laci dan rak terbuka serta panel tinggi bernuansa kayu, dibuat custom untuk ruang.", more=["tv-backdrop"]),
    dict(id="kitchen-aluminium-detail", cat="Kitchen Set", t="Kabinet gantung dengan rak piring", img="kitchen-aluminium-detail", w=1280, h=960,
         d="Detail kabinet gantung aluminium dengan pintu kaca angkat dan rak piring di dalamnya.", more=["kitchen-aluminium-pemasangan"]),
    dict(id="gambar-kerja-kitchen", cat="Proses & Desain", t="Gambar kerja kitchen set", img="gambar-kerja-kitchen", w=608, h=550,
         d="Gambar kerja berukuran lengkap sebelum produksi. Setiap kitchen set dirancang terukur sesuai dapur klien.", more=["kitchen-aluminium-selesai"]),
    dict(id="kitchen-aluminium-pemasangan", cat="Proses & Desain", t="Pemasangan di lokasi", img="kitchen-aluminium-pemasangan", w=1280, h=960,
         d="Tim memasang kabinet gantung di dapur klien setelah produksi di workshop.", more=["kitchen-aluminium-proses-1", "kitchen-aluminium-proses-3"]),
]
MATERI = [
    dict(id="materi-kolase-portofolio", cat="Materi Promosi", t="Kolase hasil pekerjaan DIARTA", img="materi-kolase-portofolio", w=1280, h=1280,
         d="Kumpulan foto beberapa pekerjaan DIARTA: rak dan meja TV, ruang kerja, sofa, dan meja resepsionis.", more=[]),
    dict(id="materi-brosur-1", cat="Materi Promosi", t="Brosur DIARTA (periode 2017)", img="materi-brosur-1", w=1280, h=1183,
         d="Brosur interior DIARTA dengan contoh pekerjaan dan informasi layanan. Harga yang tertera adalah harga periode 2017.", more=[]),
    dict(id="materi-brosur-4", cat="Materi Promosi", t="Brosur DIARTA, kumpulan pekerjaan", img="materi-brosur-4", w=960, h=707,
         d="Brosur berisi kumpulan foto pekerjaan kitchen set dan interior DIARTA, periode 2017.", more=[]),
    dict(id="materi-promo-2018-april", cat="Materi Promosi", t="Visual promo High Spek (April 2018)", img="materi-promo-2018-april", w=576, h=1024,
         d="Visual promo interior high spek periode April 2018. Harga yang tertera adalah harga promo periode tersebut.", more=[]),
    dict(id="materi-promo-2018-ramadhan", cat="Materi Promosi", t="Visual promo Ramadhan (2018)", img="materi-promo-2018-ramadhan", w=1024, h=737,
         d="Visual promo paket interior all-in periode Ramadhan 2018. Harga yang tertera adalah harga promo periode tersebut.", more=[]),
    dict(id="materi-banner-konsultasi", cat="Materi Promosi", t="Banner konsultasi gratis", img="materi-banner-konsultasi", w=1024, h=792,
         d="Banner ajakan konsultasi dan survei gratis DIARTA Interior.", more=[]),
]
GALLERY_EXTRA = ["kitchen-aluminium-pondasi", "kitchen-aluminium-proses-1", "kitchen-aluminium-proses-2", "kitchen-aluminium-proses-3"]
IMG_SIZES = {}  # diisi build.py dari berkas gambar

# Referensi klien (teks, sesuai arsip). Tanpa foto → tidak ditampilkan sebagai foto proyek.
REFERENCES = [
    ("Rumah Sakit", "RSIA Lombok 22 Surabaya · RS Islam A. Yani Surabaya · RS Petro Graha Medika (RSPG) Gresik"),
    ("Perbankan", "Bank Tabungan Negara (BTN) Surabaya · Commonwealth Bank Surabaya · BNI Life"),
    ("Pemerintah & BUMN", "PT Petrokimia Kayaku Gresik · PT Pertamina Hulu Energi Gresik · PT Jasa Marga Surabaya · Dinas Kesehatan Surabaya · Dinas PU Surabaya · Pemerintah Daerah Jombang · PMI"),
    ("Perusahaan Swasta", "PT Hess Gresik · PT Telkomsel Indonesia · PT Telkom Akses · PT Aeon Credit Service · PT Graha Digitalindo · PT Waru Abadi · PT Kemiko Indonesia, dan lainnya"),
    ("Sekolah & Kampus", "Surabaya Taipei International School · Sekolah Cikal Surabaya · SDTQ Sidoarjo · ITS · Universitas Airlangga · IAIN Surabaya · Universitas Brawijaya"),
    ("Toko & Outlet", "Griya Cantik Natasha · Big Apple Clothing · Bread Pit · Yummy Bakery · Wienna Catering"),
    ("Rumah Tinggal & Apartemen", "Citraland · Delta Sari · Green Garden · Purimas · Puri Surya Jaya · Apartemen Gunawangsa · Puncak Kertajaya · Trilium"),
]

ABOUT = [
    "DIARTA Interior bergerak di jasa interior sejak 2010, dengan fokus pada custom design & build: interior yang dirancang dan dibuat sesuai keinginan dan kebutuhan pemiliknya.",
    "Dikerjakan oleh tim berlatar S1 Desain ITS Surabaya, berbadan usaha CV terdaftar. Produksi dilakukan di workshop sendiri, tidak disubkan, sehingga kualitas dapat dikontrol dari desain hingga pemasangan.",
    "Kami melayani rumah tinggal, apartemen, kantor swasta, BUMN dan pemerintahan, rumah sakit, sekolah, serta toko dan outlet di Surabaya, Sidoarjo, dan Gresik.",
]
VIDEO = dict(id="S1bz7MvLqpg", title="Video DIARTA Interior", d="Video dari kanal YouTube DIARTA Interior.")  # VERIFIKASI pemilik: ID diambil dari halaman kontak arsip lama
STATS = [("2010", "Melayani sejak"), ("CV", "Badan usaha terdaftar"), ("Jombang", "Workshop produksi sendiri")]

ADVANTAGES = [
    ("Produksi sendiri", "Dikerjakan di workshop sendiri, bukan disubkan, sehingga kontrol kualitas lebih terjaga."),
    ("Custom sesuai keinginan", "Ukuran, model, dan finishing HPL disesuaikan dengan ruang dan selera Anda."),
    ("Survey dan konsep gratis", "Survey, konsultasi, konsep ide, dan sketsa layout tanpa biaya."),
    ("Material plywood / multipleks", "Material utama multipleks dengan finishing HPL, produksi baru, bukan barang lama."),
    ("Kami datang untuk Anda", "Tim datang ke lokasi untuk survey, mengukur, hingga memasang."),
    ("Berpengalaman sejak 2010", "Tim berpengalaman di interior lebih dari 10 tahun, dengan klien dari rumah sakit hingga perbankan."),
]
ADV_ALL = ["Perusahaan legal dan eksis, terpercaya sejak 2010", "Tim profesional dan berpengalaman di interior lebih dari 10 tahun", "Kapasitas produksi massal",
           "Produksi sendiri, bukan disubkan", "Peralatan produksi lengkap, mesin akurat dan otomatis", "Garansi material",
           "Custom sesuai keinginan", "Kami datang untuk Anda", "Gratis survey, konsultasi, dan desain", "Gratis kirim dan pemasangan",
           "Produksi baru, material fresh", "Harga bersaing", "Mutu terjamin dengan material tahan lama"]  # VERIFIKASI durasi garansi

PROCESS = [
    ("Konsultasi", "Hubungi kami lewat WhatsApp atau datang ke kantor. Ceritakan kebutuhan ruang Anda."),
    ("Kirim foto & sketsa", "Kirim foto area, coretan sketsa, ukuran, dan contoh referensi yang Anda suka."),
    ("Pilih finishing", "Pilih warna dan kode finishing HPL dari katalog."),
    ("Survey & desain", "Kami survey dan mengukur, lalu menyiapkan desain terukur beserta estimasi biaya."),
    ("Produksi", "Produksi di workshop sendiri dengan material multipleks dan finishing HPL."),
    ("Pengiriman & instalasi", "Furniture dikirim dan dipasang di lokasi hingga tertata sesuai desain."),
]

PROJECT_TYPES = [
    ("Kantor", "Swasta, BUMN, dan pemerintahan"), ("Rumah tinggal", "Pribadi, perumahan, dan villa"),
    ("Apartemen", "Studio hingga 3 kamar tidur"), ("Rumah sakit", "Area layanan dan fasilitas publik"),
    ("Sekolah & kampus", "Ruang kelas, laboratorium, perpustakaan"), ("Toko & outlet", "Butik, bakery, kafe, showroom"),
]

TESTIMONIALS = [  # sesuai halaman Testimony arsip; nomor telepon dihilangkan
    ("Dr. Bambang Sukaputra, Sp.OG", "Direktur Rumah Sakit Lombok Dua Dua, Surabaya", "2 hari permintaan saya tidak dilayani, semua vendor kontraktor saya cut pekerjaannya, tapi DIARTA selalu mengerjakan apa yang saya minta."),
    ("RSI A. Yani Wonokromo", "Rumah Sakit Islam, Surabaya", "Amanah, jujur, tanggung jawab dan sesuai syariat. Zaman sekarang susah mencari vendor seperti DIARTA, semoga bisa menghasilkan karya di rumah sakit lainnya."),
    ("Dr. Singgih Priyanto", "Direktur Utama RSPG Petro Graha Medika, Gresik", "Terima kasih untuk DIARTA & Adhi Karya yang menyelesaikan pekerjaan sesuai target kami sampai pembukaan tahun 2014."),
    ("Bp. Romy / Bp. Purwanto", "PT Amerta Indah Otsuka (Pocari Sweat), Pandaan", "Semua kontraktor / vendor saya tes untuk melakukan pekerjaan terkecil dan murah, ternyata mau dikerjakan dan kita pakai lagi seterusnya untuk pekerjaan interior kantor kami."),
    ("Ibu Emma", "Yummy Bakery, Gayungsari Surabaya", "Pelayanannya sangat baik, desain full dipakai tanpa ada perubahan karena memang konsep desain sesuai dengan permintaan saya dan konsep toko roti saya. Tepat waktu sekali, terima kasih."),
    ("Bp. Dian Eko / Bp. Rohim", "PT Waru Abadi, Distributor Semen Gresik", "Saya sudah order workstation partisi kantor sudah 4 kali dan hasil tetap berkualitas, tidak menurun. Diberi juga gratis mobile drawer."),
    ("Ibu Dini", "PT Graha Digitalindo", "Project PT Hess Oil Mining Gas lancar, tepat waktu, dan memuaskan. Bahan material bisa custom atau finishing bisa pilih sesuai yang kita inginkan. Mandor dan Project Manager cukup fleksibel."),
    ("Bapak Adi", "PT Petrokimia Kayaku, Gresik", "Terima kasih untuk DIARTA & PT Synergi sebagai vendor yang sudah menampung permintaan dan produk custom dan revisi, yang akhirnya membuat Direktur kami puas."),
    ("Ibu Rien", "PT PJB Services, Juanda", "Pintu lipat harmonika ruang meeting sudah terpasang tepat waktu, sehingga kami bisa menempati kantor baru secepatnya."),
    ("Ibu Linda", "Linda Jaya Tour Travel, Ngagel", "Renovasi area depan pelayanan customer sekarang jadi lebih baru dengan adanya plafon dan backdrop logo Linda Jaya yang baru. Terima kasih DIARTA."),
    ("Bp. Asep Bachtiar / Bu Dian", "Gardenia Dian Regency, Tropodo", "Pengerjaan sesuai waktu yang ditetapkan, workshop ada, bahan-bahannya berkualitas, pekerjanya ramah dan mau mengerti keinginan konsumen. Sekarang saya punya kitchen set yang sudah lama saya idam-idamkan."),
    ("Ibu & Bapak Bambang Hariyanto", "Green Park Regency, Sidoarjo", "Alhamdulillah saya puas, pelayanan CV Diarta bagus, tanggap, rapi dan tepat waktu."),
    ("Ibu Nadine", "Citra Garden, Sidoarjo", "I'm very satisfied with DIARTA. DIARTA very neat and makes everything according to how I want it! My TV desk is awesome, my coffee table is fabulous."),
    ("Ibu Yenny", "Kitchen set, Semolowaru Surabaya", "DIARTA itu orange, saya juga suka orange. Ada kecocokan, dan kontraktor interior yang hebat itu bisa buat mebel custom sesuai permintaan."),
    ("Bp. Rofik", "PT Halo-Halo", "Pelayanannya sangat baik dan tepat waktu walau deadline last minute dekat dengan acara pameran. Saya merasa puas sekali."),
    ("Bp. Febri / Bp. Hadi", "CV Maju Jaya Bersama", "Pelayanannya sangat baik dan memuaskan, kantor kita jadi nyaman."),
    ("Ibu Dini", "PT Schaefler", "CV Diarta sangat bagus, konsep desain sesuai dengan yang kita inginkan."),
    ("Bapak Franky", "Game Online The Link", "Pelayanan sangat baik, konsep desain juga sangat memuaskan. Ruang yang sempit bisa memuat 20 user game online."),
    ("Bapak Arif", "CA Perfumery (toko parfum)", "Desain bagus sesuai dengan standar konsep franchise CA Perfumery yang diharapkan, toko saya jadi elegan."),
]
HOME_TESTI = [0, 1, 4]

FAQ = [  # Jawaban hanya dari fakta di arsip. Kebijakan yang belum pasti dibuat umum.
    ("Bagaimana proses konsultasi?", "Hubungi kami lewat WhatsApp atau datang ke kantor. Kirim foto area, sketsa, ukuran, dan contoh referensi. Setelah itu kami survey, mengukur, dan berkonsultasi."),
    ("Apakah tersedia desain custom?", "Ya. Fokus DIARTA adalah custom design & build, sehingga model, ukuran, dan finishing disesuaikan dengan ruang dan kebutuhan Anda."),
    ("Apakah bisa dilakukan survey ke lokasi?", "Bisa. Survey, konsep ide, dan sketsa layout kami berikan gratis. Area layanan yang kami tangani meliputi Surabaya, Sidoarjo, dan Gresik; untuk lokasi lain silakan tanyakan lewat WhatsApp."),
    ("Bagaimana proses produksinya?", "Produksi dikerjakan di workshop sendiri di Jombang, tidak disubkan. Material utama multipleks atau plywood dengan finishing HPL, dengan alternatif material dan finishing sesuai kebutuhan."),
    ("Bagaimana pengiriman dan instalasi?", "Pengiriman dan pemasangan dilakukan oleh tim kami di lokasi Anda. Rincian untuk proyek Anda akan kami sampaikan saat penawaran."),
    ("Berapa biaya untuk memulai?", "Harga mulai Rp 3 juta per m¹. Biaya akhir bergantung pada material, tingkat kesulitan, dan jumlah pekerjaan, sehingga kami berikan estimasi setelah survey."),  # VERIFIKASI
    ("Apakah ada garansi?", "Ada garansi material. Ketentuan dan durasinya kami konfirmasikan pada penawaran proyek Anda."),  # VERIFIKASI
]

ARTICLES = [
    dict(id="material", t="Material dan finishing furniture custom", cat="Pemilihan Material", img="kitchen-aluminium-detail", w=1280, h=960,
         lead="Furniture yang awet dimulai dari pilihan material. Inilah yang kami gunakan sebagai standar.",
         body=["Material utama kami adalah multipleks atau plywood dengan ketebalan 12, 15, atau 18 mm, disesuaikan kebutuhan ruang dan beban pemakaian. Bagian dalam umumnya dilapisi melaminto, sedangkan bagian luar menggunakan HPL (High Pressure Laminate).",
               "Untuk kebutuhan tertentu tersedia material alternatif: MDF, aluminium, besi, stainless, akrilik, kaca, hingga gypsumboard. Finishing alternatif meliputi sheet, spray paint, dan duco.",
               "Warna finishing dapat dipilih dari katalog HPL, sehingga hasil akhir sesuai konsep ruang Anda."]),
    dict(id="retail-vs-custom", t="Furniture retail atau interior custom?", cat="Tips Memilih Furniture", img="tv-cabinet", w=1040, h=780,
         lead="Keduanya punya tempatnya. Berikut perbedaan utama yang perlu dipertimbangkan.",
         body=["Furniture retail sudah jadi: ukuran dan model tidak bisa diubah, dan tersedia sebagai produk siap beli. Material umumnya MDF atau partikel board dengan finishing sheet atau kertas.",
               "Interior custom dibuat sesuai ruang. Ukuran dan model mengikuti kebutuhan, materialnya multipleks dengan finishing HPL, dan layanannya mencakup survey, pengukuran, desain layout, konsultasi, serta pemasangan hingga tata ruang sesuai keinginan.",
               "Jika ruang Anda tidak standar atau Anda ingin furniture yang menyatu dengan ruang, custom biasanya pilihan yang lebih tepat."]),
    dict(id="dokumentasi-kitchen", t="Dokumentasi kitchen set aluminium, dari pondasi sampai selesai", cat="Dokumentasi Proyek", img="kitchen-aluminium-selesai", w=1280, h=720,
         lead="Rangkaian foto pengerjaan satu kitchen set aluminium di lokasi klien.",
         body=["Pekerjaan dimulai dari area dapur yang masih kosong. Tim memasang rangka dan kabinet, merapikan sambungan, lalu menyelesaikan pintu dan aksesori.",
               "Hasil akhirnya adalah kitchen set dengan panel kuning dan rangka aluminium putih, lengkap dengan kabinet gantung berpintu kaca dan rak piring."],
         gallery=["kitchen-aluminium-pondasi", "kitchen-aluminium-proses-1", "kitchen-aluminium-proses-2", "kitchen-aluminium-selesai-2", "kitchen-aluminium-selesai-3"]),
    dict(id="mulai-proyek", t="Langkah memulai proyek interior Anda", cat="Inspirasi & Panduan", img="gambar-kerja-kitchen", w=608, h=550,
         lead="Siapkan beberapa hal ini agar konsultasi lebih cepat dan estimasi lebih tepat.",
         body=["Foto area atau ruang yang akan diisi interior, lalu coret di kertas dimensi panjang, lebar, dan tinggi dari berbagai sudut.",
               "Kumpulkan contoh desain referensi dari internet, serta pilih warna finishing dari katalog HPL.",
               "Kirimkan semuanya lewat WhatsApp. Kami akan survey, mengukur, dan menyiapkan desain terukur beserta estimasi biaya."]),
]
