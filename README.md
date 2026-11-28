# Katalog Audio ID

Dashboard perbandingan harga, skor ulasan, dan data pengukuran Frequency Response (FR) untuk perangkat audio di pasar Indonesia. Seluruh data mencakup 1.158 produk (497 IEM), 310 entri terverifikasi lintas sumber, dan 777 kurva FR laboratorium.

## Sumber Data

- **Kitab Audio (Fernanda Gunsan):** daftar produk, harga catatan spreadsheet, spesifikasi, serta skor ulasan (IEM, TWS/OWS, Headphone, Speaker/Soundbar, DAC/Amp/DAP, Mic & Aksesoris).
- **CSI-Zone Squiglink:** pengukuran kurva FR laboratorium (20 Hz sampai 18 kHz) dan pemantauan harga ritel Indonesia.
- **ATechReviews Squiglink:** kurva FR tambahan untuk memperluas pencocokan IEM.
- **Soundmeow Global Consensus:** rerata penilaian pengulas internasional dan acuan harga ritel global.
- **Komunitas Tongkrongan Audio Indonesia (TAI):** rangkuman pilihan per rentang harga, kecocokan fisik, dan catatan kendala pemakaian.

## Fitur Utama

- **Pencari Produk (Top 10):** saring sepuluh pilihan teratas di setiap kategori berdasarkan batas dana, sumber data, skor kecocokan genre, kelas tier, serta filter kenyamanan telinga (sensitif treble dan ukuran nozzle).
- **Cek Harga Worth It (Multi-Slot):** masukkan 2 sampai 6 produk dengan harga promo masing-masing secara bersamaan untuk mengecek status kelayakan harga (`Worth It`), nilai residual, grafik harga vs skor, serta kurva FR berdampingan.
- **Cek Harga Gorengan & Pengganti:** deteksi produk yang harganya naik jauh di atas catatan acuan atau kemahalan di kelasnya, lengkap dengan simulasi cek harga toko dan 3 alternatif pengganti di kategori yang sama.
- **Pilihan Utama per Kategori:** ringkasan produk terbaik dan perubahan harga yang dipisah per jenis perangkat agar Headphone, Speaker, DAC, TWS, IEM, dan Aksesoris tidak tercampur.
- **Pilihan per Genre & Simulasi Paket:** pemetaan 7 genre musik serta pembagian dana otomatis untuk paket IEM, dongle DAC, dan eartips.
- **Perbandingan Langsung & Lab FR/EQ:** adu 2 sampai 4 produk pada 28 parameter, tumpuk hingga 4 kurva FR (1 kHz = 0 dB), serta hitung simulasi 6 band Parametric EQ untuk Wavelet, Poweramp EQ, atau Peace APO.
- **Koreksi Harga Manual & Persistensi State:** ubah harga pasar langsung di rincian produk (`localStorage`); pilihan tab, kategori, filter, dan kandidat pembanding tetap tersimpan saat refresh atau berpindah menu.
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
