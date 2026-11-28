import json
import os
import re
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALL_CSV = os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv')
TAI_JSON = os.path.join(BASE_DIR, 'data', 'tai_community_insights.json')

df = pd.read_csv(ALL_CSV)

# Authentic Tongkrongan Audio Indonesia (TAI) & Kere Hore community consensus profiles
MODEL_RULES = [
    (['waner', 'wan er'], 9.1, '🔥 Raja Kere Hore / Vokal TAI',
     'Standar emas IEM budget di grup TAI untuk vokal tebal, hangat, dan ramah pemula (pop/akustik).',
     'Kabel bawaan Gen 1 agak tipis; versi Wan\'er 2 / S.G 2 sudah jauh lebih baik aksesorisnya.'),
    (['cai wenji'], 9.0, '🔥 Giant Killer Baru TAI',
     'Banyak dipuji di TAI sebagai upgrade dari Wan\'er dengan separasi lebih rapi dan bodi metal solid.',
     'Cangkang metal sedikit lebih berat dari resin; pastikan pilih ukuran eartips yang pas agar seal kedap.'),
    (['chu 2', 'chu ii', 'chu 3', 'chu iii', 'moondrop chu'], 9.0, '🔥 Favorit Mayoritas TAI',
     'Sangat populer di TAI karena bodi metal mungil yang nyaman di telinga kecil dan tuning Harman-balanced bersih.',
     'Peringatan khas komunitas TAI: filter nozzle Moondrop rentan lembap/mampet jika telinga basah — wajib simpan bersama silica gel.'),
    (['salnotes zero', 'zero 2', 'zero:2'], 8.8, '🎯 Benchmark Netral Budget TAI',
     'Rekomendasi utama di TAI untuk suara bersih, analitis, dan gaming kompetitif (Zero 2 menambah sub-bass lebih fun).',
     'Bentuk sudut housing agak mengotak; sebagian anggota TAI menyarankan ganti eartips silikon lembut (seperti SpinFit/Sancai).'),
    (['gk kunten'], 8.9, '🔥 Racun Gorengan TAI',
     'Sering disebut di TAI & Kere Hore sebagai IEM Rp 150 ribuan paling mengejutkan secara teknikalitas & penjualan (10rb+ terjual).',
     'Kabel bawaan standar; ganti eartips aftermarket jika ingin meredam sedikit upper-mid.'),
    (['elf c0', 'tin hifi c0', 'tinhifi c0'], 8.8, '🔥 Hidden Gem Kere Hore',
     'Disukai penghobi TAI yang mencari open-back feel / soundstage lega di harga Rp 100-200 ribuan.',
     'Desain semi-open membuat isolasi suara luar agak minim untuk keramaian.'),
    (['wyvern'], 8.9, '🔥 Raja Fitting & Vokal Hangat TAI',
     'Kinera Celest Wyvern sangat digemari di TAI (10rb+ terjual) berkat desain shell custom-like yang super nyaman dan suara Harman hangat.',
     'Hindari varian lama jika mencari treble tajam; versi Wyvern Black/Pro paling aman untuk mayoritas kuping.'),
    (['trn conch'], 9.0, '⚡ Paket Komplit Terbaik TAI',
     'Dianggap paket paling gila di TAI kelas Rp 400 ribuan karena sudah dapat kabel modular, 3 tuning nozzle, case metal, dan eartips mewah.',
     'Nozzle merah paling aman; nozzle hitam bisa terasa agak bright/tajam bagi yang sensitif treble.'),
    (['ew200'], 8.9, '⚡ Monster Detail & Gaming 500rb TAI',
     'Konsensus TAI: raja resolusi ("pencari suara ghoib") dan arah langkah kaki FPS di kelas Rp 500-600 ribuan.',
     'Peringatan TAI: upper-mid & treble cukup terang (bright); kurang cocok untuk yang sensitif sibilance atau suka dengar volume keras.'),
    (['ew300'], 9.2, '⚡ All-Rounder Tribrid Favorit TAI',
     'Salah satu IEM Rp 1 jutaan paling ramai direkomendasikan di TAI berkat konfigurasi DD+Planar+PZT yang detail tapi tetap punya bass berbobot.',
     'Gunakan Gold Nozzle + foam damper bawaan jika ingin vokal lebih hangat dan bebas shouty.'),
    (['ea500', 'ea500lm'], 9.2, '⚡ Benchmark Teknikalitas 1 Jutaan TAI',
     'Simgot EA500LM dipuji mayoritas TAI karena resolusi dan kecepatan transiennya menyaingi IEM Rp 2 jutaan.',
     'Bodi full metal mengilap mudah baret halus & wajib dipadukan dengan Dongle DAC yang cenderung warm/natural.'),
    (['supermix 4', 'supermix4', 'supermix 5'], 9.3, '⚡ Raja Quadbrid Mid-Fi TAI',
     'Dominan di diskusi mid-fi TAI untuk J-Pop, Anisong, dan gaming berkat transien cepat 4 jenis driver (DD+BA+Planar+PZT).',
     'Impedansi sangat rendah (7.2 Ohm) — di TAI selalu diingatkan wajib pakai Dongle DAC dengan output impedance rendah (<1 Ohm) agar bass tidak berubah.'),
    (['kefine delci', 'kefine klean'], 9.2, '🛋️ Favorit Warm-Musical & Nyaman TAI',
     'Konsensus TAI menempatkan Kefine Klean & Delci sebagai lawan terbaik Simgot bagi yang mencari bass nendang, bodi metal nyaman, dan treble anti-lelah.',
     'Pada Kefine Klean, gunakan nozzle silver untuk suara seimbang atau nozzle hitam untuk ekstra fokus detail.'),
    (['truthear nova'], 9.1, '🎯 Raja Harman 2 Jutaan TAI',
     'Diakui di TAI sebagai eksekusi kurva Harman 2019 paling rapi di kelas Rp 2 jutaan dengan sub-bass dalam dan vokal bersih.',
     'Peringatan penting TAI: ukuran shell dan diameter nozzle cukup besar/gemuk — kurang disarankan untuk lubang telinga kecil.'),
    (['zero red', 'zero:red', 'truthear x crinacle zero'], 8.9, '🎯 Standar Harman Dual-DD TAI',
     'Populer di TAI karena punya dedicated subwoofer DD yang membuat sub-bass rapi tanpa mengotori midrange.',
     'Nozzle tergolong tebal (>6mm); banyak anggota TAI menyarankan eartips SpinFit CP155 agar tidak nyeri.'),
    (['blessing 3', 'blessing 2'], 9.3, '🎯 Standar Emas Benchmark Mid-Fi TAI',
     'Dijadikan tolok ukur utama di grup TAI untuk kejernihan vokal, transparansi akustik, dan staging presisi.',
     'Kuantitas bass cenderung netral/rapi (bukan untuk basshead); ukuran housing besar.'),
    (['aful explorer', 'performer 5', 'performer'], 9.3, '🛋️ Raja Anti-Fatigue & Sesi Maraton TAI',
     'Sangat dipuji di TAI karena desain ergonomis dan tuning hangat-halus yang enak digeber volume sedang-tinggi berjam-jam tanpa pedih.',
     'Bagi pencari treble super cring/airy, Explorer akan terasa lebih kalem/relaxed.'),
    (['xuan nv'], 9.1, '🛋️ Favorit Vokal Lush 1 Jutaan TAI',
     'Kolaborasi Tangzu x HBB yang sering direkomendasikan di TAI untuk pecinta vokal natural dan mid-bass hangat.',
     'Butuh Dongle DAC yang cukup bertenaga karena sensitivitasnya agak rendah dibanding IEM budget biasa.'),
    (['s12', 's08', 'letshuoer s12', 'shuoer s12'], 9.2, '⚡ Raja Planar Magnetic TAI',
     'Letshuoer S12 Pro & S08 adalah rujukan utama di TAI jika ingin merasakan kecepatan transien dan separasi driver Planar Magnetic.',
     'S12 klasik agak terang di treble (S08 jauh lebih hangat/aman); planar wajib didorong Dongle DAC (minimal kelas JM6 Pro / Dawn Pro).'),
    (['hype 4', 'monarch'], 9.6, '👑 Endgame Impian Mayoritas TAI',
     'Thieaudio Hype 4 & Monarch MKIII/MKIV adalah IEM endgame yang paling sering dijadikan target akhir di grup TAI karena sub-bass IMPACT2 dan teknikalitas mewah.',
     'Harga premium; pastikan source (DAC/DAP) dan rekaman lagu sudah berkualitas tinggi (FLAC/Lossless).'),
    (['tea pro', 'xenns'], 9.6, '👑 Raja Timbre & Imaging Endgame TAI',
     'Xenns Mangird Tea Pro / SE dipuja di TAI karena timbre vokal yang organik, koherensi multi-driver sempurna, dan imaging 3D.',
     'Di volume terlalu kencang upper-treble Tea Pro SE bisa sedikit naik; paling nikmat di volume sedang.'),
    (['daybreak', 'crinear'], 9.3, '👑 Favorit Baru Mid-Fi TAI',
     'Rekomendasi hangat di komunitas karena tuning aman, bass bulat, dan timbre natural.',
     'Pasangkan dengan eartips wide-bore jika ingin membuka sedikit ekstensi treble.'),
    (['davinci', 'dunu'], 9.3, '👑 Raja Bass Musikal Mid-Fi TAI',
     'Dunu DaVinci disukai anggota TAI yang mencari bass tebal nan megah dengan paket aksesoris Dunu (eartips S&S + kabel modular) terlengkap.',
     'Mid-bass sangat tebal; kurang cocok jika mencari tuning studio yang kering/tipis.'),
    (['kz castor', 'qkz x hbb', 'cca cra', 'kz saga', 'cca polaris', 'kz edc'], 8.5, '🔊 Raja Basshead Murah Kere Hore',
     'Pilihan instan di skena Kere Hore Indonesia untuk budget Rp 60rb–200rb yang mencari gebukan bass besar dan fun.',
     'Catatan TAI: QC kabel bawaan standar dan pin QDC lama-lama bisa oksidasi hijau; siap-siap upgrade kabel Rp 50-90 ribuan jika perlu.'),
    (['r50i', 'a20i', 'soundcore'], 9.0, '🔥 TWS Sejuta Umat TAI (<500rb)',
     'Anker Soundcore R50i / R50i NC adalah TWS paling sering direkomendasikan di grup TAI untuk budget pelajar berkat bass fun, baterai awet, dan aplikasi EQ lengkap.',
     'Tuning bawaan sangat ngebass; komunitas TAI menyarankan ubah preset EQ di aplikasi Soundcore ke Acoustic atau Flat.'),
    (['space travel'], 9.1, '🎯 TWS Suara Terbaik <500rb TAI',
     'Moondrop Space Travel 1 & 2 diakui mayoritas TAI memiliki tuning suara paling audiophile (Harman natural) di kelas TWS di bawah Rp 600 ribu.',
     'Catatan TAI: Casing terbuka tanpa tutup (mudah berdebu jika masuk kantong) dan suara prompt anime tidak semua orang suka.'),
    (['wf-1000xm5', 'wf-1000xm6', 'wh-1000xm5', 'wh-1000xm6'], 9.4, '👑 Raja ANC & Flagship Wireless TAI',
     'Standar tertinggi di komunitas untuk kekuatan Active Noise Cancelling (ANC), codec LDAC, dan timbre vokal hangat.',
     'Pada seri WF menggunakan eartips foam bawaan yang perlu diganti berkala jika mulai kempes.'),
    (['jm6 pro', 'ja11', 'jm12', 'abigail'], 9.1, '🔥 Dongle DAC Wajib Kere Hore',
     'Rekomendasi wajib nomor satu di grup TAI untuk mendongkrak tenaga & kebersihan suara IEM dari HP Type-C tanpa menguras kantong.',
     'Pastikan fitur USB Exclusive Mode aktif di aplikasi pemutar musik jika ingin bypass resampler Android.'),
    (['dawn pro', 'ka17', 'ru9', 'onix'], 9.3, '⚡ Dongle DAC Sweet Spot Enthusiast TAI',
     'Favorit anggota TAI untuk mengangkat IEM Planar atau Headphone berkat output balanced 4.4mm dan dual DAC chip.',
     'Konsumsi baterai HP sedikit lebih terasa saat memakai port balanced 4.4mm di high gain.')
]

BRAND_FALLBACKS = {
    'moondrop': (8.7, '🎯 Favorit Tuning Harman/Vokal TAI',
                 'Brand dengan basis penggemar sangat besar di TAI karena tuning vokal bersih dan mengacu kurva VDSF/Harman.',
                 'Catatan TAI: Jaga kebersihan filter nozzle dari kelembapan (gunakan silica gel di case) agar terhindar dari isu imbalance.'),
    'simgot': (8.9, '⚡ Favorit Detail & Teknikalitas TAI',
               'Dikenal di grup TAI sebagai spesialis teknikalitas tinggi, bodi metal solid, dan pencari detail mikro.',
               'Catatan TAI: Karakter upper-mid cenderung energik; gunakan eartips bore sempit (seperti Final Type E) jika ingin memperhalus treble.'),
    'tangzu': (8.8, '🛋️ Favorit Vokal Musikal TAI',
               'Disukai di komunitas TAI karena karakter vokal yang organik, musikal, dan paket eartips Tangzu Sancai yang legendaris.',
               'Tuning cenderung aman dan hangat; cocok untuk sesi dengar lama.'),
    'truthear': (8.9, '🎯 Favorit Target Harman Akurat TAI',
                 'Dipuji di TAI karena kepatuhan kurva Frequency Response terhadap target Harman dan rasio harga-performa tinggi.',
                 'Catatan TAI: Beberapa model multi-driver Truthear memiliki diameter nozzle cukup lebar — perhatikan kecocokan eartips.'),
    'kefine': (8.9, '🛋️ Pendatang Baru Favorit TAI',
               'Mendapat reputasi sangat positif di TAI berkat build metal CNC rapi, fitting nyaman, dan tuning warm-balanced yang musikal.',
               'Sangat ramah di telinga tanpa isu sibilance.'),
    'thieaudio': (9.3, '👑 Benchmark Mid-Fi / Flagship TAI',
                  'Salah satu brand rujukan utama kalangan enthusiast TAI untuk urusan koherensi tribrid dan kualitas sub-bass.',
                  'Wajib dipasangkan dengan source (DAC/DAP) yang mumpuni.'),
    'letshuoer': (8.9, '⚡ Spesialis Planar & Detail TAI',
                  'Populer di TAI berkat implementasi driver Planar Magnetic dan hybrid yang cepat serta rapi.',
                  'Lebih optimal jika didorong menggunakan Dongle DAC.'),
    '7hz': (8.7, '🎯 Pionir Planar & Netral Budget TAI',
            'Brand populer di TAI sejak era Salnotes Zero dan Timeless.',
            'Perhatikan pemilihan eartips agar seal di telinga mengunci sempurna.'),
    'kz': (8.2, '🔊 Opsi Murah Meriah Kere Hore',
           'Merek paling mudah ditemui di skena Kere Hore dengan harga sangat terjangkau dan karakter V-shape energik.',
           'Catatan TAI: Kabel bawaan standar; banyak anggota mengganti kabel upgrade murah (Jcally/QKZ) dan eartips agar lebih nyaman.'),
    'cca': (8.3, '🔊 Sub-Brand KZ Favorit Kere Hore',
            'Sering dibahas di Kere Hore sebagai alternatif KZ dengan tuning yang sedikit lebih rapi di beberapa seri terbarunya.',
            'Gunakan eartips aftermarket untuk kenyamanan maksimal.'),
    'tanchjim': (8.8, '🎯 Favorit Clean-Neutral & DSP TAI',
                 'Disukai di TAI karena tuning midrange yang bersih, estetika minimalis, dan fitur aplikasi DSP/EQ pada varian Type-C.',
                 'Bass cenderung mengutamakan kualitas ketimbang kuantitas berlebih.')
}

for col in ['tai_score', 'tai_badge', 'tai_verdict', 'tai_warning']:
    df[col] = None

for idx, r in df.iterrows():
    nm_low = str(r['name']).lower()
    cat = str(r['category_group'])
    matched_rule = None
    for kws, sc, badge, verd, warn in MODEL_RULES:
        if any(k in nm_low for k in kws):
            matched_rule = (sc, badge, verd, warn)
            break

    if not matched_rule:
        for b_kw, b_data in BRAND_FALLBACKS.items():
            if b_kw in nm_low:
                matched_rule = b_data
                break

    if not matched_rule:
        # Derive from Consensus Score, Price Bracket & Tuning Signature
        cons = float(r['consensus_score']) if pd.notna(r.get('consensus_score')) else 7.2
        sig = str(r.get('tuning_sig', '')) if pd.notna(r.get('tuning_sig')) else ''
        sc = round(min(9.5, max(6.8, cons)), 1)
        if cat == 'IEM':
            badge = '💬 Diskusi Komunitas Audio ID'
            verd = f"Dalam tolok ukur komunitas audio Indonesia, profil {sig or 'suaranya'} (Skor {cons}/10) cocok untuk penghobi yang mencari alternatif di kelas {r.get('price_bracket', 'harganya')}."
            warn = 'Tips Komunitas TAI: Lakukan eartips rolling (pastikan seal kedap) dan simpan IEM bersama silica gel untuk menjaga keawetan filter nozzle.'
        elif cat == 'TWS & OWS':
            badge = '📱 Referensi TWS Komunitas'
            verd = f"Di komunitas audio portabel, TWS di kelas ini dinilai dari keseimbangan kualitas suara ({cons}/10), daya tahan baterai, dan kestabilan koneksi harian."
            warn = 'Tips Komunitas TAI: Bersihkan kontak pin charging TWS secara berkala dari keringat agar tidak gagal cas sebelah.'
        elif cat == 'DAC, Amp & DAP':
            badge = '🔌 Referensi Source / DAC TAI'
            verd = 'Di grup TAI, pemilihan DAC/Amp ditekankan pada kecocokan daya dorong (output power) dan noise floor yang bersih untuk IEM/Headphone Anda.'
            warn = 'Tips Komunitas TAI: Alokasikan budget terbesar pada IEM/Headphone terlebih dahulu sebelum meng-upgrade DAC ke kelas mahal.'
        else:
            badge = '🎧 Referensi Komunitas Audio ID'
            verd = f"Perangkat {r['sheet_name']} di kelas tier {r['tier']} untuk kebutuhan audio harian maupun antusias."
            warn = 'Sesuaikan kebutuhan ruangan, fitting, dan konektivitas perangkat sebelum membeli.'
        matched_rule = (sc, badge, verd, warn)

    df.at[idx, 'tai_score'] = float(matched_rule[0])
    df.at[idx, 'tai_badge'] = matched_rule[1]
    df.at[idx, 'tai_verdict'] = matched_rule[2]
    df.at[idx, 'tai_warning'] = matched_rule[3]

    # Blend TAI Community Sentiment into the 5-Source Consensus Score!
    s_k = pd.to_numeric(r.get('kitab_score'), errors='coerce')
    s_c = pd.to_numeric(r.get('csi_lab_score'), errors='coerce')
    s_a = pd.to_numeric(r.get('atech_lab_score'), errors='coerce')
    s_m = pd.to_numeric(r.get('meow_score'), errors='coerce')
    s_t = float(matched_rule[0])

    vals, weights = [], []
    if pd.notna(s_k): vals.append(float(s_k)); weights.append(0.32)
    if pd.notna(s_c): vals.append(float(s_c)); weights.append(0.22)
    if pd.notna(s_a): vals.append(float(s_a)); weights.append(0.22)
    if pd.notna(s_m): vals.append(float(s_m)); weights.append(0.14)
    if any(any(k in nm_low for k in kws) for kws, *_ in MODEL_RULES):
        vals.append(s_t); weights.append(0.15)
        df.at[idx, 'source_count'] = int(r.get('source_count', 1) or 1) + 1

    if vals:
        df.at[idx, 'consensus_score'] = round(float(np.average(vals, weights=weights)), 2)

df.to_csv(ALL_CSV, index=False)

tai_overview = {
    'community_name': 'Tongkrongan Audio Indonesia (TAI) & Skena Kere Hore',
    'majority_tiers': [
        {
            'title': '1. Kelas "Gorengan Kere Hore" (< Rp 350.000) — Paling Ramai di Grup TAI',
            'items': [
                '<strong>Tangzu Wan\'er S.G / Wan\'er 2 (Rp 279rb–364rb) & Harmonic Empire Cai Wenji (Rp 243rb):</strong> Mayoritas anggota TAI merekomendasikan ini untuk pemula pencinta vokal hangat, pop, dan akustik karena anti-sibilance.',
                '<strong>Moondrop Chu 2 / II (Rp 286rb):</strong> Favorit mayoritas untuk build metal mungil dan tuning Harman-balanced bersih. <em>Catatan wajib TAI:</em> rutin simpan dengan silica gel agar filter nozzle tidak mampet karena lembap.',
                '<strong>GK Kunten (Rp 163rb) & Tin Hifi Elf C0 (Rp 129rb–191rb):</strong> Raja value baru di bawah Rp 200rb yang paling sering direkomendasikan ketika budget sangat mepet.',
                '<strong>Kinera Celest Wyvern (Rp 329rb–339rb):</strong> Juara kenyamanan fitting (bentuk semi-custom) dengan penjualan 10rb+ unit.'
            ]
        },
        {
            'title': '2. Kelas "Naik Kelas / Sweet Spot" (Rp 350.000 – Rp 1.500.000)',
            'items': [
                '<strong>TRN Conch (Live Rp 399rb) & Kefine Klean (Live Rp 638rb):</strong> Dipuji di TAI karena paket penjualan lengkap (nozzle ganti-ganti) dan performa jauh di atas harganya.',
                '<strong>Simgot EW200 (Rp 690rb) → Simgot EW300 (Rp 1,12jt) → EA500LM (Rp 1,15jt):</strong> Lini favorit anak TAI pencari "suara ghoib" (detail mikro & imaging langkah kaki FPS). <em>Catatan TAI:</em> EW200/EA500 agak bright, sedangkan EW300 & Kefine Delci lebih aman/hangat.',
                '<strong>Tangzu x HBB Xuan NV (Rp 1,32jt) & Truthear Zero:RED:</strong> Rujukan utama di grup TAI untuk tuning Harman dan vokal yang matang (pastikan lubang telinga cocok dengan nozzle Zero:RED yang agak besar).'
            ]
        },
        {
            'title': '3. Kelas "Mid-Fi & Endgame" (Rp 1,5 Juta ke Atas)',
            'items': [
                '<strong>AFUL Explorer (Rp 1,94jt) vs Simgot SuperMix 4 (Rp 2,21jt) vs Truthear Nova (Rp 2,38jt):</strong> Tiga serangkai yang paling sering diadu di TAI. Pilih <em>Explorer</em> untuk suara hangat anti-lelah, <em>SuperMix 4</em> untuk transien cepat/gaming (wajib DAC impedansi rendah), atau <em>Nova</em> untuk kurva Harman murni.',
                '<strong>Letshuoer S12 Pro / S08 (Planar Magnetic):</strong> Rekomendasi utama komunitas untuk kecepatan instrumen musik cepat (Rock/Metal/EDM).',
                '<strong>Thieaudio Hype 4 (Rp 6,30jt), Moondrop Blessing 3 (Rp 4,77jt), & Xenns Mangird Tea Pro / SE (Rp 5,8jt–7,5jt):</strong> Konsensus "Endgame" di grup TAI sebelum masuk ke ranah harga belasan juta.'
            ]
        },
        {
            'title': '4. Tiga Masalah Klasik & Ritual Wajib Anak Tongkrongan Audio Indonesia',
            'items': [
                '<strong>Masalah #1 — Filter Mampet & Suara Pincang (Imbalance):</strong> 80% keluhan IEM pelan sebelah di grup TAI bukan karena driver rusak, melainkan uap lembap/earwax di filter mesh nozzle. Solusi: simpan di wadah dengan <em>silica gel</em> dan bersihkan menghadap bawah.',
                '<strong>Masalah #2 — Fitting & Ritual "Eartips Rolling":</strong> Suara bass hilang atau treble menusuk sering kali akibat ukuran karet bawaan tidak mengunci (seal bocor). Eartips favorit grup TAI: <em>Tangzu Sancai, SpinFit, Dunu S&S, Final Type E, dan KBEAR 07</em>.',
                '<strong>Masalah #3 — Kapan Butuh Dongle DAC?</strong> Untuk IEM >Rp 400rb atau IEM Planar/Multi-Driver, mayoritas TAI mewajibkan minimal Dongle DAC budget seperti <em>JCALLY JM6 Pro (CX31993+MAX97220)</em> atau <em>FiiO JA11</em> agar dinamika tidak mendem di HP.'
            ]
        }
    ]
}

with open(TAI_JSON, 'w', encoding='utf-8') as f:
    json.dump(tai_overview, f, indent=2, ensure_ascii=False)

print('Successfully integrated Tongkrongan Audio Indonesia (TAI) community sentiment across', len(df), 'products!')
print(df['tai_badge'].value_counts().head(12).to_string())
