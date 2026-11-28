# Katalog Audio ID

Dashboard perbandingan harga, skor ulasan, dan data pengukuran Frequency Response (FR) untuk perangkat audio di pasar Indonesia. Seluruh data mencakup 1.161 produk (497 IEM), 310 entri terverifikasi lintas sumber, dan 777 kurva FR laboratorium.

## Sumber Data

- **Kitab Audio (Fernanda Gunsan):** daftar produk, harga catatan spreadsheet, spesifikasi, serta skor ulasan.
- **CSI-Zone Squiglink:** pengukuran kurva FR laboratorium (20 Hz sampai 18 kHz) dan pemantauan harga ritel Indonesia.
- **ATechReviews Squiglink:** kurva FR tambahan untuk memperluas pencocokan IEM.
- **Soundmeow Global Consensus:** rerata penilaian pengulas internasional dan acuan harga ritel global.
- **Komunitas Tongkrongan Audio Indonesia (TAI):** rangkuman pilihan per rentang harga, kecocokan fisik, dan catatan kendala pemakaian.

## Fitur Utama

- **Pencari Produk Sesuai Anggaran:** saring rekomendasi teratas berdasarkan batas dana, sumber data, skor kecocokan genre, serta filter kenyamanan telinga (sensitif treble dan ukuran nozzle).
- **Pilihan per Genre:** pemetaan IEM untuk tujuh jenis musik dan kebutuhan (Pop, Rock/Metal, EDM/Hip-Hop, J-Pop/K-Pop, Acoustic/Vokal, Jazz/Classical, serta Gaming FPS).
- **Simulasi Paket Setup:** pembagian dana otomatis untuk paket IEM, dongle DAC, dan eartips.
- **Perbandingan Langsung:** adu 2 sampai 4 produk sekaligus pada 28 parameter, grafik radar, kurva FR, dan skor per sumber.
- **Grafik FR Squiglink:** tumpuk hingga 4 kurva FR (1 kHz = 0 dB) terhadap acuan Harman/Balanced.
- **Simulasi Parametric EQ:** hitung selisih kurva IEM sumber terhadap IEM acuan dan salin setelan 6 band PEQ untuk Wavelet, Poweramp EQ, atau Peace APO.
- **Koreksi Harga Manual:** ubah harga pasar langsung di rincian produk (`localStorage`) dan dashboard otomatis menghitung ulang rasio harga serta peringkatnya.
- **Daftar Simpan & Ekspor:** tandai kandidat belanja untuk dibandingkan, diunduh sebagai CSV, atau dicetak ke PDF.

## Struktur Direktori

```text
.
├── index.html                                           # Dashboard utama (siap untuk GitHub Pages)
├── outputs/
│   └── dashboard_perbandingan_iem_kitab_audio.html      # Salinan dashboard hasil build
├── data/                                                # Dataset bersih, ringkasan regresi, dan cache kurva FR
├── scripts/                                             # Skrip scraping, integrasi data, dan generator HTML
└── update_dashboard_otomatis.bat                        # Skrip pembaruan cepat di Windows
```

## Build Ulang Lokal

Pastikan Python dan pustaka `pandas` sudah terpasang, lalu jalankan:

```bash
python scripts/build_iem_dashboard.py
```

Perintah tersebut akan membangun ulang `index.html` dan `outputs/dashboard_perbandingan_iem_kitab_audio.html`.

## GitHub Pages

File `index.html` sudah berada di folder utama (root) repositori. Untuk menerbitkannya secara online, buka menu **Settings -> Pages** di GitHub, lalu pilih **Deploy from a branch** dengan branch `main` dan folder `/ (root)`.
