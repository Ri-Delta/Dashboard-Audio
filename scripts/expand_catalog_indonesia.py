import ast
import concurrent.futures
import json
import os
import re
import urllib.parse
import urllib.request

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
ALL_CSV = os.path.join(DATA_DIR, 'all_audio_cleaned.csv')
SUMMARY_JSON = os.path.join(DATA_DIR, 'all_audio_summary.json')
SOUNDMEOW_CSV = os.path.join(DATA_DIR, 'soundmeow_ratings.csv')
SQUIG_JSON = os.path.join(DATA_DIR, 'csizone_squig_data.json')

AFTERSOUND_XLSX = os.path.join(DATA_DIR, 'aftersound_workbook.xlsx')
AFTERSOUND_PB = os.path.join(DATA_DIR, 'aftersound_phone_book.json')
AFTERSOUND_FR_CACHE = os.path.join(DATA_DIR, 'aftersound_fr_cache.json')
SQUIG_PRICES_CACHE = os.path.join(DATA_DIR, 'squig_prices_cache.json')
SPINORAMA_CACHE = os.path.join(DATA_DIR, 'spinorama_speakers_cache.json')

USD_TO_IDR = 16200.0

EXPANSION_SHEETS = {
    'IEM (Aftersound ID)',
    'TWS (Aftersound ID)',
    'IEM (Soundmeow Global)',
    'IEM (Aftersound Lab)',
    'Speaker Aktif & Monitor (Spinorama)',
    'Speaker Pasif & Hi-Fi (Spinorama)',
    'Speaker & Soundbar (Kurasi ID)',
    'Speaker (Spinorama Lab)',
}

STD_FREQS = [
    20, 25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630,
    800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6000, 6300, 7000, 8000,
    9000, 10000, 11200, 12500, 14000, 16000, 18000
]

TARGET_DB = [
    7.5, 7.3, 7.0, 6.6, 6.1, 5.4, 4.5, 3.5, 2.4, 1.4, 0.7, 0.2, -0.1, -0.2, -0.2, -0.1,
    0.0, 0.0, 1.2, 3.2, 5.8, 8.2, 9.2, 8.0, 5.8, 4.5, 4.0, 3.5, 3.2,
    2.5, 1.8, 0.8, 0.0, -1.5, -3.5, -6.0
]

STOP_WORDS = {
    'iem', 'tws', 'new', 'the', 'and', 'with', 'dsp', 'mic', 'edition', 'version',
    'audio', 'ear', 'ears', 'crinacle', 'hbb', 'celest', 'sg', 's', 'g', 'x',
    'non', 'switch', 'ver', 'putih', 'hitam', 'blue', 'red', 'hifi', 'in', 'monitor',
    '2021', '2025', '7th', 'gen', '2nd', 'pair', 'each', 'speaker', 'speakers'
}

GENRE_LABELS = {
    'genre_pop': 'Pop / Top 40 / Modern',
    'genre_rock': 'Rock / Metal / Alternative',
    'genre_edm': 'EDM / Hip-Hop / R&B (Bass)',
    'genre_jpop': 'J-Pop / K-Pop / Anisong',
    'genre_acoustic': 'Acoustic / Ballad / Vocal',
    'genre_classical': 'Jazz / Classical / Orchestra',
    'genre_gaming': 'Competitive Gaming (FPS)'
}


def fetch_bytes(url, timeout=25):
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def clean_join_brand_model(brand, model):
    b = str(brand or '').strip()
    m = str(model or '').strip()
    if not b:
        return m
    if not m:
        return b
    bl, ml = b.lower(), m.lower()
    if ml == bl or ml.startswith(bl + ' ') or ml.startswith(bl + '-'):
        return m
    return f'{b} {m}'.strip()


def norm_name(s):
    s = str(s).lower()
    s = re.sub(r'(\d+)\s*/\s*(?:ii|iii|iv)\b', r'\1', s)
    s = s.replace('7hz-salnotes', '7hz').replace('salnotes', '7hz')
    s = s.replace('mangird', 'xenns').replace('xenns xenns', 'xenns')
    s = s.replace('letshuoer', 'shuoer').replace('shuoer', 'letshuoer')
    s = s.replace("wan'er", 'waner').replace('wan er', 'waner')
    s = s.replace('d-fi', 'dfi').replace('dawn-ms', 'dawn ms')
    s = s.replace('mk.ii', 'mk2').replace('mkii', 'mk2').replace('mk ii', 'mk2')
    s = s.replace('mk.iii', 'mk3').replace('mkiii', 'mk3').replace('mk iii', 'mk3')
    s = s.replace('mk.iv', 'mk4').replace('mkiv', 'mk4').replace('mk iv', 'mk4')
    s = re.sub(r'\biii\b', '3', s)
    s = re.sub(r'\bii\b', '2', s)
    s = re.sub(r'([a-z])(\d)', r'\1 \2', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s).strip()
    return s


def token_set(s):
    return {t for t in norm_name(s).split() if (len(t) > 1 or t.isdigit()) and t not in STOP_WORDS}


def build_candidate_index(candidates):
    exact_map = {}
    tok_list = []
    for c in candidates:
        fn = norm_name(c['full_name'])
        mn = norm_name(c.get('model', ''))
        if fn and fn not in exact_map:
            exact_map[fn] = c
        if mn and len(mn) >= 4 and mn not in exact_map:
            exact_map[mn] = c
        toks = token_set(c['full_name'])
        mtoks = token_set(c.get('model', ''))
        nums = {t for t in toks if t.isdigit()}
        tok_list.append((c, toks, mtoks, nums))
    return exact_map, tok_list


def match_indexed(name, index_pair):
    exact_map, tok_list = index_pair
    n_norm = norm_name(name)
    if not n_norm:
        return None
    if n_norm in exact_map:
        return exact_map[n_norm]
    n_toks = token_set(name)
    if not n_toks:
        return None
    n_nums = {t for t in n_toks if t.isdigit()}
    best, best_sc = None, 0.0
    for c, c_toks, m_toks, c_nums in tok_list:
        if n_nums != c_nums or not m_toks:
            continue
        inter = n_toks & c_toks
        if len(n_toks & m_toks) == len(m_toks) and len(inter) >= 2:
            sc = len(inter) / max(len(n_toks), len(c_toks)) + 0.5
            if sc > best_sc:
                best_sc = sc
                best = c
    return best if best_sc >= 0.85 else None


def parse_usd(val):
    if val is None:
        return None
    s = str(val).strip().replace(',', '')
    if not s or 'discont' in s.lower() or 'free' in s.lower():
        return None
    m = re.search(r'(\d+(?:\.\d+)?)', s)
    if not m:
        return None
    v = float(m.group(1))
    if 5 <= v <= 30000:
        return v
    return None


def parse_idr_val(val):
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return None
    if isinstance(val, (int, float)):
        v = float(val)
        return v if 15_000 <= v <= 500_000_000 else None
    s = str(val).strip()
    if not s or 'discont' in s.lower():
        return None
    digits = re.sub(r'[^\d]', '', s)
    if digits.isdigit():
        v = float(digits)
        if 15_000 <= v <= 500_000_000:
            return v
    return None


def score_to_tier(sc):
    if sc is None or np.isnan(sc):
        return '-', 'Unknown'
    if sc >= 9.0:
        return 'S', 'S-Tier'
    if sc >= 8.35:
        return 'A', 'A-Tier'
    if sc >= 7.65:
        return 'B', 'B-Tier'
    if sc >= 6.8:
        return 'C', 'C-Tier'
    return 'D', 'D-Tier'


def calc_price_bracket(p):
    if p is None or pd.isna(p) or float(p) <= 0:
        return 'Tanpa Harga'
    p = float(p)
    if p <= 300_000:
        return '< Rp 300rb (Ultra Budget)'
    if p <= 1_000_000:
        return 'Rp 300rb - 1jt (Budget)'
    if p <= 3_000_000:
        return 'Rp 1jt - 3jt (Mid-Fi)'
    if p <= 7_000_000:
        return 'Rp 3jt - 7jt (Upper-Mid)'
    return '> Rp 7jt (Flagship)'


def analyze_fr_text(raw):
    freqs, spls = [], []
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith('*') or line.startswith('Freq'):
            continue
        parts = re.split(r'[\s,;]+', line)
        if len(parts) >= 2:
            try:
                f_hz, db = float(parts[0]), float(parts[1])
                if 18 <= f_hz <= 22000:
                    freqs.append(f_hz)
                    spls.append(db)
            except ValueError:
                continue
    if len(freqs) < 50:
        return None
    freqs = np.array(freqs)
    spls = np.array(spls)
    order = np.argsort(freqs)
    freqs, spls = freqs[order], spls[order]
    ref_1k = float(np.interp(1000.0, freqs, spls))
    rel_spl = spls - ref_1k
    interp_db = np.interp(STD_FREQS, freqs, rel_spl)

    def band_mean(f_lo, f_hi):
        mask = (freqs >= f_lo) & (freqs <= f_hi)
        return float(np.mean(rel_spl[mask])) if np.any(mask) else 0.0

    def band_max(f_lo, f_hi):
        mask = (freqs >= f_lo) & (freqs <= f_hi)
        return float(np.max(rel_spl[mask])) if np.any(mask) else 0.0

    sub_bass = round(band_mean(20, 80), 2)
    mid_bass = round(band_mean(80, 250), 2)
    low_mid = round(band_mean(250, 600), 2)
    upper_mid = round(band_mean(1500, 4000), 2)
    pinna_peak = round(band_max(2000, 4500), 2)
    sibilance_pk = round(band_max(5000, 8500), 2)
    treble_air = round(band_mean(8500, 16000), 2)

    diffs = interp_db - np.array(TARGET_DB)
    rmse = round(float(np.sqrt(np.mean(diffs ** 2))), 2)
    roughness = float(np.std(np.diff(interp_db, n=2)))
    lab_score = round(max(5.0, min(9.7, 9.85 - 0.38 * rmse - 0.12 * roughness)), 2)

    bass_sc = round(max(5.0, min(9.8, 9.4 - 0.25 * abs(sub_bass - 7.0) - 0.2 * abs(mid_bass - 2.5))), 1)
    lomid_sc = round(max(5.0, min(9.8, 9.3 - 0.35 * abs(low_mid - 0.2))), 1)
    himid_sc = round(max(5.0, min(9.8, 9.5 - 0.30 * abs(upper_mid - 6.5))), 1)
    treble_sc = round(max(5.0, min(9.8, 9.3 - 0.22 * abs(sibilance_pk - 4.5) - 0.15 * abs(treble_air - 0.0))), 1)
    voc_sc = round(max(5.0, min(9.8, 9.5 - 0.28 * abs(pinna_peak - 9.0) - 0.15 * abs(low_mid - 0.2))), 1)

    if sub_bass >= 8.5 and upper_mid >= 7.5:
        sig = 'V-Shape / Energetic'
    elif sub_bass >= 8.5 and upper_mid < 7.5:
        sig = 'Warm / Basshead'
    elif sub_bass < 4.5 and upper_mid >= 7.5:
        sig = 'Bright / Vocal-Forward'
    elif abs(sub_bass - 6.5) <= 2.3 and 5.5 <= upper_mid <= 9.0:
        sig = 'Harman / Balanced Natural'
    else:
        sig = 'Neutral / Mild U-Shape'

    return {
        'fr_curve': [round(float(x), 1) for x in interp_db],
        'sub_bass_db': sub_bass,
        'mid_bass_db': mid_bass,
        'low_mid_db': low_mid,
        'upper_mid_db': upper_mid,
        'pinna_peak_db': pinna_peak,
        'sibilance_pk_db': sibilance_pk,
        'treble_air_db': treble_air,
        'target_rmse_db': rmse,
        'lab_tonal_score': lab_score,
        'tuning_sig': sig,
        'est_bass': bass_sc,
        'est_lo_mid': lomid_sc,
        'est_hi_mid': himid_sc,
        'est_treble': treble_sc,
        'est_voc': voc_sc,
    }


def download_aftersound_fr(file_name):
    for suffix in [' L.txt', ' R.txt', '.txt']:
        url = 'https://aftersound.squig.link/data/' + urllib.parse.quote(str(file_name) + suffix)
        try:
            raw = fetch_bytes(url, timeout=12).decode('utf-8', errors='replace')
            res = analyze_fr_text(raw)
            if res:
                return res
        except Exception:
            continue
    return None


def compute_genre_scores_for_row(row):
    cons = float(row['consensus_score']) if pd.notna(row.get('consensus_score')) else 7.0
    bass = float(row['bass']) if pd.notna(row.get('bass')) else cons
    lomid = float(row['lo_mid']) if pd.notna(row.get('lo_mid')) else cons
    himid = float(row['hi_mid']) if pd.notna(row.get('hi_mid')) else cons
    treble = float(row['treble']) if pd.notna(row.get('treble')) else cons
    voc = float(row['voc']) if pd.notna(row.get('voc')) else cons
    lab = float(row['lab_tonal_score']) if pd.notna(row.get('lab_tonal_score')) else cons

    sb_db = float(row['sub_bass_db']) if pd.notna(row.get('sub_bass_db')) else 6.8
    mb_db = float(row['mid_bass_db']) if pd.notna(row.get('mid_bass_db')) else 2.2
    um_db = float(row['upper_mid_db']) if pd.notna(row.get('upper_mid_db')) else 6.8
    sib_db = float(row['sibilance_pk_db']) if pd.notna(row.get('sibilance_pk_db')) else 4.5
    air_db = float(row['treble_air_db']) if pd.notna(row.get('treble_air_db')) else 0.0

    anti_fatigue = max(-0.8, min(0.5, (5.5 - sib_db) * 0.15 + (7.5 - um_db) * 0.10))
    sub_rumble = max(-0.6, min(0.8, (sb_db - 6.5) * 0.18))
    mid_punch = max(-0.5, min(0.6, (mb_db - 2.0) * 0.18))
    clean_sep = max(-0.7, min(0.5, (2.8 - mb_db) * 0.20))
    fem_vocal = max(-0.5, min(0.6, 0.5 - abs(um_db - 7.8) * 0.18))

    g_map = {
        'genre_pop': round(min(9.9, 0.25 * voc + 0.22 * bass + 0.20 * himid + 0.23 * lab + 0.10 * cons + 0.2 * anti_fatigue), 2),
        'genre_rock': round(min(9.9, 0.25 * lomid + 0.25 * bass + 0.20 * cons + 0.15 * treble + 0.15 * lab + mid_punch + anti_fatigue), 2),
        'genre_edm': round(min(9.9, 0.40 * bass + 0.20 * treble + 0.20 * cons + 0.20 * lomid + sub_rumble + 0.5 * mid_punch), 2),
        'genre_jpop': round(min(9.9, 0.30 * voc + 0.28 * himid + 0.22 * treble + 0.20 * cons + fem_vocal + 0.5 * clean_sep), 2),
        'genre_acoustic': round(min(9.9, 0.35 * voc + 0.25 * lomid + 0.20 * lab + 0.20 * cons + anti_fatigue + 0.3 * clean_sep), 2),
        'genre_classical': round(min(9.9, 0.30 * treble + 0.25 * himid + 0.25 * cons + 0.20 * lab + clean_sep + max(-0.3, min(0.4, air_db * 0.08))), 2),
        'genre_gaming': round(min(9.9, 0.30 * himid + 0.25 * treble + 0.25 * cons + 0.20 * lab + clean_sep), 2),
    }
    top2 = sorted(g_map.items(), key=lambda x: x[1], reverse=True)[:2]
    g_map['best_genres'] = ' • '.join([GENRE_LABELS[k].split(' / ')[0] for k, _ in top2])
    return g_map


# ---------------------------------------------------------------------------
# PART 1: LOAD & CACHE OPEN IEM SOURCES (Aftersound Sheet, Aftersound Squig, Squig Prices)
# ---------------------------------------------------------------------------
def load_aftersound_workbook():
    if not os.path.exists(AFTERSOUND_XLSX):
        print('Downloading Aftersound Google Sheet xlsx...')
        raw = fetch_bytes('https://docs.google.com/spreadsheets/d/1jnCbA3VLPJ13KDJE46IQhpvo1E_vmwr9OolH8AQslfE/export?format=xlsx')
        with open(AFTERSOUND_XLSX, 'wb') as f:
            f.write(raw)
    wb = openpyxl.load_workbook(AFTERSOUND_XLSX, read_only=True, data_only=True)
    items = []
    seen = set()

    # Sheet 1: FORMULA (IEM) - dynamically locate header row containing 'BRAND' and 'MODEL'
    ws_f = wb['FORMULA (IEM)']
    rows_f = list(ws_f.iter_rows(values_only=True))
    hdr_idx_f = next(i for i, r in enumerate(rows_f) if 'BRAND' in [str(c).strip() if c else '' for c in r])
    hdr_f = [str(c).strip() if c else '' for c in rows_f[hdr_idx_f]]
    idx_f = {h: i for i, h in enumerate(hdr_f)}

    def cell(row, idx_map, col):
        pos = idx_map.get(col)
        if pos is None or pos >= len(row):
            return None
        return row[pos]

    for r in rows_f[hdr_idx_f + 1:]:
        brand = str(cell(r, idx_f, 'BRAND') or '').strip()
        model = str(cell(r, idx_f, 'MODEL') or '').strip()
        if not model:
            continue
        full = clean_join_brand_model(brand, model)
        k = norm_name(full)
        if not k or k in seen:
            continue
        seen.add(k)
        kind = str(cell(r, idx_f, 'TWS/IEM') or 'IEM').strip().upper()
        harga = parse_idr_val(cell(r, idx_f, 'HARGA'))
        if not harga:
            usd_fallback = parse_usd(cell(r, idx_f, 'PRICE'))
            if usd_fallback:
                harga = round(usd_fallback * USD_TO_IDR, -3)
        tot_raw = pd.to_numeric(cell(r, idx_f, 'TOTAL SCORE'), errors='coerce')
        sc10 = round(min(9.65, max(5.2, 4.5 + (float(tot_raw) / 15.0) * 5.0)), 2) if pd.notna(tot_raw) and tot_raw > 0 else np.nan
        rank = str(cell(r, idx_f, 'FINAL RANK') or '-').strip()
        drv = str(cell(r, idx_f, 'DRIVER CONFIG') or '').strip()
        note = str(cell(r, idx_f, 'PENJELASAN') or '').strip()
        link = str(cell(r, idx_f, 'LINK') or '').strip()
        if link and not link.startswith('http'):
            link = ''
        items.append({
            'brand': brand, 'model': model, 'full_name': full,
            'cat': 'TWS & OWS' if 'TWS' in kind else 'IEM',
            'price_idr': harga, 'score_10': sc10, 'rank': rank,
            'driver': drv, 'note': note, 'toped_url': link, 'from': 'Aftersound FORMULA'
        })

    # Sheet 2: Old IEM (add missing historical entries)
    ws_o = wb['Old IEM']
    rows_o = list(ws_o.iter_rows(values_only=True))
    hdr_idx_o = next(i for i, r in enumerate(rows_o) if 'Brand' in [str(c).strip() if c else '' for c in r])
    hdr_o = [str(c).strip() if c else '' for c in rows_o[hdr_idx_o]]
    idx_o = {h: i for i, h in enumerate(hdr_o)}
    for r in rows_o[hdr_idx_o + 1:]:
        brand = str(cell(r, idx_o, 'Brand') or '').strip()
        model = str(cell(r, idx_o, 'Type') or '').strip()
        if not model:
            continue
        full = clean_join_brand_model(brand, model)
        k = norm_name(full)
        if not k or k in seen:
            continue
        seen.add(k)
        tot_raw = pd.to_numeric(cell(r, idx_o, 'FINAL SCORE'), errors='coerce')
        sc10 = round(min(9.65, max(5.2, 4.5 + (float(tot_raw) / 15.0) * 5.0)), 2) if pd.notna(tot_raw) and tot_raw > 0 else np.nan
        rank = str(cell(r, idx_o, 'Final Rank') or '-').strip()
        drv = str(cell(r, idx_o, 'DRIVER CONFIG') or '').strip()
        link = str(cell(r, idx_o, 'LINK TOKPED') or '').strip()
        if link and not link.startswith('http'):
            link = ''
        items.append({
            'brand': brand, 'model': model, 'full_name': full,
            'cat': 'IEM', 'price_idr': None, 'score_10': sc10, 'rank': rank,
            'driver': drv, 'note': '', 'toped_url': link, 'from': 'Aftersound Old IEM'
        })

    print(f'Aftersound Workbook loaded: {len(items)} unique entries')
    return items


def load_aftersound_pb():
    if not os.path.exists(AFTERSOUND_PB):
        print('Downloading Aftersound Squiglink phone_book...')
        raw = fetch_bytes('https://aftersound.squig.link/data/phone_book.json')
        with open(AFTERSOUND_PB, 'wb') as f:
            f.write(raw)
    with open(AFTERSOUND_PB, 'r', encoding='utf-8') as f:
        pb = json.load(f)
    models = []
    for b in pb:
        bname = str(b.get('name', '')).strip()
        for p in b.get('phones', []):
            pname = str(p.get('name', '')).strip()
            fv = p.get('file')
            files = fv if isinstance(fv, list) else ([fv] if fv else [])
            if not files:
                continue
            pfile = str(files[0]).strip()
            models.append({
                'brand': bname,
                'model': pname,
                'full_name': clean_join_brand_model(bname, pname),
                'primary_file': pfile,
                'squig_url': f'https://aftersound.squig.link/?share={urllib.parse.quote(pfile.replace(" ", "_"))}'
            })
    print(f'Aftersound Squiglink phone_book loaded: {len(models)} models')
    return models


def load_squig_price_dicts():
    if os.path.exists(SQUIG_PRICES_CACHE):
        with open(SQUIG_PRICES_CACHE, 'r', encoding='utf-8') as f:
            return json.load(f)
    print('Fetching open Squiglink price dictionaries (CSI-Zone, Super* Review, Hangout)...')
    csi_list, usd_list = [], []
    # CSI-Zone
    try:
        csi_pb = json.loads(fetch_bytes('https://csi-zone.squig.link/data/phone_book.json').decode('utf-8'))
        for b in csi_pb:
            bname = str(b.get('name', '')).strip()
            for p in b.get('phones', []):
                pr = parse_idr_val(p.get('price'))
                if pr:
                    csi_list.append({
                        'brand': bname, 'model': str(p.get('name', '')).strip(),
                        'full_name': clean_join_brand_model(bname, p.get('name', '')),
                        'price_idr': pr, 'shop_link': str(p.get('shopLink', '')).strip()
                    })
    except Exception as e:
        print('  CSI-Zone phone_book warn:', e)

    for src_name, url in [
        ('Super* Review', 'https://squig.link/data/phone_book.json'),
        ('Hangout 5128', 'https://graph.hangout.audio/iem/5128/data/phone_book.json'),
    ]:
        try:
            pb = json.loads(fetch_bytes(url).decode('utf-8'))
            for b in pb:
                bname = str(b.get('name', '')).strip()
                for p in b.get('phones', []):
                    usd = parse_usd(p.get('price'))
                    if usd:
                        usd_list.append({
                            'brand': bname, 'model': str(p.get('name', '')).strip(),
                            'full_name': clean_join_brand_model(bname, p.get('name', '')),
                            'usd': usd, 'price_idr_est': round(usd * USD_TO_IDR, -3),
                            'shop_link': str(p.get('shopLink', '')).strip(),
                            'src': src_name
                        })
        except Exception as e:
            print(f'  {src_name} warn:', e)

    payload = {'csi_idr': csi_list, 'global_usd': usd_list}
    with open(SQUIG_PRICES_CACHE, 'w', encoding='utf-8') as f:
        json.dump(payload, f)
    print(f'Cached Squiglink prices: CSI IDR={len(csi_list)}, Global USD={len(usd_list)}')
    return payload


def load_soundmeow():
    sm_df = pd.read_csv(SOUNDMEOW_CSV, skiprows=1)
    out = []
    for _, r in sm_df.iterrows():
        if pd.isna(r.get('Model')):
            continue
        b = str(r.get('Brand', '')).strip() if pd.notna(r.get('Brand')) else ''
        m = str(r.get('Model', '')).strip()
        full = clean_join_brand_model(b, m)
        p_usd = pd.to_numeric(r.get('Price (USD)'), errors='coerce')
        meow = pd.to_numeric(r.get('Meowscore'), errors='coerce')
        revc = pd.to_numeric(r.get('Review Count'), errors='coerce')
        out.append({
            'brand': b, 'model': m, 'full_name': full,
            'price_usd': float(p_usd) if (pd.notna(p_usd) and p_usd > 0) else None,
            'price_idr_est': round(float(p_usd) * USD_TO_IDR, -3) if (pd.notna(p_usd) and p_usd > 0) else None,
            'meow_10': round(float(meow) / 10.0, 2) if (pd.notna(meow) and meow > 0) else None,
            'rev_count': int(revc) if pd.notna(revc) else 0,
        })
    print(f'Soundmeow loaded: {len(out)} IEMs')
    return out


# ---------------------------------------------------------------------------
# PART 2: LOAD & CACHE SPINORAMA SPEAKERS (AST SAFE PARSER + PREFERENCE SCORE)
# ---------------------------------------------------------------------------
ALLOWED_SPEAKER_BRANDS = {
    'edifier', 'kali audio', 'kali', 'presonus', 'krk', 'jbl', 'yamaha', 'adam audio', 'adam',
    'audioengine', 'kef', 'wharfedale', 'polk audio', 'polk', 'focal', 'genelec', 'mackie',
    'm-audio', 'behringer', 'dynaudio', 'elac', 'q acoustics', 'monitor audio', 'klipsch',
    'bowers & wilkins', 'b&w', 'dali', 'triangle', 'tannoy', 'swans', 'hivi', 'sony', 'bose',
    'sonos', 'harman kardon', 'marshall', 'neumi', 'micca', 'emotiva', 'neumann', 'eve audio',
    'fluid audio', 'ik multimedia', 'acoustic energy', 'mission', 'cambridge audio', 'svs',
    'pioneer', 'aiyima', 'fosi', 'logitech', 'razer', 'creative', 'apple', 'amazon', 'google',
    'ikea', 'kanto', 'vanatoo', 'fluance', 'monoprice', 'revel', 'arendal', 'arendal sound',
    'buchardt', 'buchardt audio', 'nht', 'paradigm', 'psb', 'definitive technology',
    'bang & olufsen', 'devialet', 'sennheiser', 'samsung', 'lg', 'wharfedale pro', 'swissonic',
    'tascam', 'fostex', 'alesis', 'samson', 'avantone', 'amphion', 'atc', 'pmc', 'ascend',
    'ascend acoustics', 'canton', 'heco', 'magnat', 'jamo', 'boston acoustics', 'energy'
}

ALLOWED_SPEAKER_SHAPES = {
    'bookshelves', 'floorstanders', 'center', 'monitors', 'desktop', 'surround',
    'omnidirectional', 'soundbar', 'bluetooth', 'smartspeaker'
}


def safe_eval_ast_node(node, env):
    try:
        return ast.literal_eval(node)
    except Exception:
        pass
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, ast.Dict):
        out = {}
        for k_node, v_node in zip(node.keys, node.values):
            if k_node is None:
                sub = safe_eval_ast_node(v_node, env)
                if isinstance(sub, dict):
                    out.update(sub)
            else:
                k = safe_eval_ast_node(k_node, env)
                v = safe_eval_ast_node(v_node, env)
                out[k] = v
        return out
    if isinstance(node, ast.List):
        return [safe_eval_ast_node(x, env) for x in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(safe_eval_ast_node(x, env) for x in node.elts)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = safe_eval_ast_node(node.left, env)
        right = safe_eval_ast_node(node.right, env)
        if isinstance(left, str) and isinstance(right, str):
            return left + right
    return None


def parse_spinorama_file(src_text):
    tree = ast.parse(src_text)
    env = {'gll_data_acquisition_std': {'via': 'gll'}}
    speakers_dict = {}
    for stmt in tree.body:
        target_name = None
        val_node = None
        if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
            target_name = stmt.targets[0].id
            val_node = stmt.value
        elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name) and stmt.value is not None:
            target_name = stmt.target.id
            val_node = stmt.value
        if not target_name or val_node is None:
            continue
        if target_name.startswith('speakers_info_') and isinstance(val_node, ast.Dict):
            for k_node, v_node in zip(val_node.keys, val_node.values):
                if k_node is None:
                    continue
                sp_key = safe_eval_ast_node(k_node, env)
                if not isinstance(sp_key, str) or not isinstance(v_node, ast.Dict):
                    continue
                meta = {}
                for mk, mv in zip(v_node.keys, v_node.values):
                    if mk is None:
                        continue
                    mk_s = safe_eval_ast_node(mk, env)
                    if mk_s in ('brand', 'model', 'type', 'price', 'shape', 'amount', 'default_measurement'):
                        meta[mk_s] = safe_eval_ast_node(mv, env)
                    elif mk_s == 'measurements' and isinstance(mv, ast.Dict):
                        origins = {}
                        for meas_k, meas_v in zip(mv.keys, mv.values):
                            mk_name = safe_eval_ast_node(meas_k, env)
                            orig_val = ''
                            if isinstance(meas_v, ast.Dict):
                                for mfk, mfv in zip(meas_v.keys, meas_v.values):
                                    if safe_eval_ast_node(mfk, env) == 'origin':
                                        orig_val = str(safe_eval_ast_node(mfv, env) or '')
                                        break
                            if isinstance(mk_name, str):
                                origins[mk_name] = orig_val
                        meta['origins'] = origins
                speakers_dict[sp_key] = meta
        else:
            val = safe_eval_ast_node(val_node, env)
            if val is not None:
                env[target_name] = val
    return speakers_dict


def fetch_spinorama_pref(speaker_key):
    url = f'https://raw.githubusercontent.com/spinorama-org/spinorama/main/datas/eq/{urllib.parse.quote(speaker_key)}/iir-autoeq.txt'
    try:
        txt = fetch_bytes(url, timeout=12).decode('utf-8', errors='replace')
        m = re.search(r'Preference Score\s+([-+]?\d+(?:\.\d+)?)\s+with EQ\s+([-+]?\d+(?:\.\d+)?)', txt)
        if m:
            return {'pref_base': float(m.group(1)), 'pref_eq': float(m.group(2))}
        m2 = re.search(r'Preference Score\s+([-+]?\d+(?:\.\d+)?)', txt)
        if m2:
            return {'pref_base': float(m2.group(1)), 'pref_eq': None}
    except Exception:
        pass
    return None


def load_spinorama_speakers():
    if os.path.exists(SPINORAMA_CACHE):
        with open(SPINORAMA_CACHE, 'r', encoding='utf-8') as f:
            cached = json.load(f)
        print(f'Loaded cached Spinorama speakers: {len(cached)}')
        return cached

    print('Fetching Spinorama speaker metadata (speaker_a..z.py)...')
    letters = [chr(c) for c in range(ord('a'), ord('z') + 1)]

    def dl_py(ch):
        url = f'https://raw.githubusercontent.com/spinorama-org/spinorama/main/datas/speaker_{ch}.py'
        try:
            txt = fetch_bytes(url, timeout=20).decode('utf-8', errors='replace')
            return parse_spinorama_file(txt)
        except Exception:
            return {}

    raw_all = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for res in ex.map(dl_py, letters):
            raw_all.update(res)

    candidates = []
    for sp_key, m in raw_all.items():
        brand = str(m.get('brand') or '').strip()
        model = str(m.get('model') or '').strip()
        sp_type = str(m.get('type') or '').strip().lower()
        shape = str(m.get('shape') or '').strip().lower()
        amount = str(m.get('amount') or '').strip().lower()
        price_usd = parse_usd(m.get('price'))
        if not price_usd or price_usd > 4000:
            continue
        if brand.lower() not in ALLOWED_SPEAKER_BRANDS:
            continue
        if shape not in ALLOWED_SPEAKER_SHAPES:
            continue
        def_m = str(m.get('default_measurement') or '')
        origins = m.get('origins') or {}
        origin = origins.get(def_m) or (next(iter(origins.values())) if origins else '')
        candidates.append({
            'key': sp_key,
            'brand': brand,
            'model': model,
            'full_name': clean_join_brand_model(brand, model) if brand.lower() not in sp_key.lower() else sp_key,
            'type': sp_type,
            'shape': shape,
            'amount': amount,
            'price_usd': price_usd,
            'origin': origin,
        })

    print(f'Filtered Spinorama candidates: {len(candidates)} -> fetching Preference Scores...')
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        prefs = list(ex.map(lambda c: fetch_spinorama_pref(c['key']), candidates))

    final_sp = []
    for c, pr in zip(candidates, prefs):
        if pr is None:
            continue
        c.update(pr)
        final_sp.append(c)

    with open(SPINORAMA_CACHE, 'w', encoding='utf-8') as f:
        json.dump(final_sp, f)
    print(f'Cached Spinorama speakers with Preference Scores: {len(final_sp)}')
    return final_sp


# Curated popular Indonesian retail speakers & soundbars not in Kitab Audio or Spinorama
CURATED_ID_SPEAKERS = [
    # Bluetooth Speakers
    {'name': 'JBL Go 4', 'sheet': 'Blutut Speaker', 'price': 649000, 'score': 7.5, 'specs': 'Ultra Portable Bluetooth 5.3 | IP67 | 7 Jam Baterai', 'review': 'Speaker mini paling laris di Indonesia. Bass cukup terasa untuk ukurannya, tahan air IP67, dan sudah mendukung Auracast.'},
    {'name': 'JBL Clip 5', 'sheet': 'Blutut Speaker', 'price': 899000, 'score': 7.6, 'specs': 'Portable Carabiner Bluetooth 5.3 | IP67 | 12 Jam', 'review': 'Praktis digantung di tas, vokal cukup lantang di ruang terbuka, cocok untuk traveling dan kegiatan luar ruangan.'},
    {'name': 'JBL Flip 6', 'sheet': 'Blutut Speaker', 'price': 1699000, 'score': 8.0, 'specs': '2-Way Portable Bluetooth | Woofer + Tweeter | IP67', 'review': 'Salah satu standar speaker Bluetooth Rp 1,5 jutaan di Indonesia. Punchy, vokal bersih, dan tahan air serta debu.'},
    {'name': 'JBL Charge 5', 'sheet': 'Blutut Speaker', 'price': 2499000, 'score': 8.2, 'specs': '2-Way Bluetooth | Powerbank 7500mAh | IP67', 'review': 'Tenaga jauh lebih berisi daripada Flip 6 dengan sub-bass lebih dalam dan baterai 20 jam yang bisa mengisi daya ponsel.'},
    {'name': 'JBL Xtreme 4', 'sheet': 'Blutut Speaker', 'price': 4799000, 'score': 8.4, 'specs': 'Dual Woofer + Dual Tweeter | 24 Jam | AI Sound Boost', 'review': 'Speaker portabel bertenaga besar untuk acara luar ruangan dengan baterai yang dapat diganti dan dentuman bass solid.'},
    {'name': 'JBL Boombox 3', 'sheet': 'Blutut Speaker', 'price': 6999000, 'score': 8.6, 'specs': '3-Way Portable Subwoofer + Mid + Tweeter | IP67', 'review': 'Subwoofer khusus di bagian tengah menghasilkan getaran bass dalam untuk pesta atau ruangan besar.'},
    {'name': 'JBL PartyBox Encore Essential', 'sheet': 'Blutut Speaker', 'price': 3999000, 'score': 8.3, 'specs': '100W RMS | Lightshow | Mic Input Karaoke', 'review': 'Speaker pesta ringkas dengan output 100W, dentuman bass kuat, dan input mikrofon kabel untuk karaoke.'},
    {'name': 'Marshall Emberton II', 'sheet': 'Blutut Speaker', 'price': 2399000, 'score': 8.0, 'specs': '360 True Stereophonic | 30 Jam | IP67', 'review': 'Desain klasik ikonik dengan sebaran suara 360 derajat yang hangat dan baterai hingga 30 jam.'},
    {'name': 'Marshall Acton III', 'sheet': 'Blutut Speaker', 'price': 4499000, 'score': 8.3, 'specs': 'AC Powered Home Bluetooth | 60W Class-D | Bass/Treble Knob', 'review': 'Speaker meja bergaya amplifier klasik dengan kontrol kenop analog bass dan treble serta panggung suara lebar.'},
    {'name': 'Marshall Stanmore III', 'sheet': 'Blutut Speaker', 'price': 6299000, 'score': 8.5, 'specs': 'AC Powered Home Bluetooth | 80W Class-D | RCA + 3.5mm', 'review': 'Mengisi ruang keluarga berukuran sedang hingga besar dengan karakter hangat dan vokal gitar rock yang hidup.'},
    {'name': 'Harman Kardon Onyx Studio 8', 'sheet': 'Blutut Speaker', 'price': 3499000, 'score': 8.2, 'specs': '50W RMS | Dual Tweeter + 120mm Woofer | Auto Room Tuning', 'review': 'Suara hangat dengan bass dalam yang empuk untuk ruangan tidur atau ruang tamu minimalis.'},
    {'name': 'Harman Kardon Aura Studio 4', 'sheet': 'Blutut Speaker', 'price': 4299000, 'score': 8.3, 'specs': '360 Sound | 130W RMS (100W Sub) | Ambient Diamond Light', 'review': 'Subwoofer down-firing 100W memberikan bass tebal merata ke seluruh ruangan dengan lampu ambient kubah.'},
    {'name': 'Harman Kardon Go + Play 3', 'sheet': 'Blutut Speaker', 'price': 4999000, 'score': 8.5, 'specs': '3-Way Portable | 160W RMS | Down-firing Subwoofer', 'review': 'Kualitas suara sangat matang untuk kelas speaker baterai, jernih di vokal serta berwibawa di nada rendah.'},
    {'name': 'Sony ULT Field 1', 'sheet': 'Blutut Speaker', 'price': 1799000, 'score': 7.9, 'specs': 'ULT Bass Boost | IP67 Waterproof | Multi-position', 'review': 'Pilihan ringkas dari Sony dengan tombol ULT untuk ekstra hentakan bass di ukuran saku besar.'},
    {'name': 'Bose SoundLink Flex Gen 2', 'sheet': 'Blutut Speaker', 'price': 2299000, 'score': 8.2, 'specs': 'PositionIQ DSP | IP67 | Snapdragon Sound', 'review': 'Karakter vokal tebal dan natural khas Bose dengan koreksi posisi otomatis saat diletakkan berdiri atau telentang.'},
    {'name': 'Anker Soundcore Motion 300', 'sheet': 'Blutut Speaker', 'price': 1099000, 'score': 8.1, 'specs': '30W Stereo | LDAC Hi-Res | Custom 9-Band EQ | IPX7', 'review': 'Value tinggi di kelas 1 jutaan karena mendukung codec LDAC dan EQ kustom 9-band lewat aplikasi.'},
    {'name': 'Anker Soundcore Boom 2', 'sheet': 'Blutut Speaker', 'price': 1699000, 'score': 8.2, 'specs': '80W Max Output | Racetrack Subwoofer + 2 Tweeter | IPX7', 'review': 'Menawarkan output tenaga besar dan bass berdentum jauh melampaui harganya di pasar Indonesia.'},
    # Desktop 2.0 / 2.1 & Studio Monitor
    {'name': 'Edifier R1280DBs', 'sheet': 'Speaker 2 unit', 'price': 1599000, 'score': 8.1, 'specs': '42W RMS | Bluetooth + Optical + RCA + Sub-Out', 'review': 'Speaker meja legendaris sejuta umat di Indonesia; sudah punya Sub-Out dan Optical dibanding versi lama.'},
    {'name': 'Edifier R1700BTs', 'sheet': 'Speaker 2 unit', 'price': 1899000, 'score': 8.3, 'specs': '66W RMS | Bluetooth aptX HD + Sub-Out | Angled Cabinet', 'review': 'Kabinet miring mengarah tepat ke telinga di meja kerja, vokal dan separasi lebih rapi dari R1280DBs.'},
    {'name': 'Edifier R1855DB', 'sheet': 'Speaker 2 unit', 'price': 2099000, 'score': 8.3, 'specs': '70W RMS | Bluetooth 5.1 + Optical + Coaxial + Sub-Out', 'review': 'Penerus R1850DB dengan tenaga lebih besar, bass tegas, dan konektivitas lengkap untuk TV maupun PC.'},
    {'name': 'Edifier MR3', 'sheet': 'Speaker 2 unit', 'price': 1349000, 'score': 8.4, 'specs': '36W RMS | Hi-Res Certified | TRS Balanced + BT 5.4', 'review': 'Penerus MR4 dengan respons lebih halus, dukungan Bluetooth 5.4 bawaan, dan kontrol lewat aplikasi Edifier ConneX.'},
    {'name': 'Edifier S350DB', 'sheet': 'Speaker 2 unit', 'price': 4499000, 'score': 8.5, 'specs': '2.1 System 150W RMS | 8-inch Subwoofer + Titanium Tweeter', 'review': 'Paket 2.1 paling populer untuk film dan game dengan subwoofer 8 inci bertenaga namun mid-high tetap bening.'},
    {'name': 'Edifier S1000MKII', 'sheet': 'Speaker 2 unit', 'price': 4799000, 'score': 8.6, 'specs': '120W RMS | 5.5" Aluminum Woofer + Titanium Tweeter | aptX HD', 'review': 'Speaker aktif 2.0 kelas menengah atas dengan detail vokal tajam, suara besar, dan input optikal Hi-Res.'},
    {'name': 'PreSonus Eris 3.5 Gen 2', 'sheet': 'Speaker 2 unit', 'price': 1750000, 'score': 8.0, 'specs': 'Studio Monitor 50W Class-AB | TRS + RCA + Acoustic Tuning', 'review': 'Monitor meja ringkas favorit kreator pemula dengan opsi pengaturan Low/High tuning di panel belakang.'},
    {'name': 'Kali Audio LP-UNF', 'sheet': 'Speaker 2 unit', 'price': 4990000, 'score': 9.0, 'specs': 'Ultra Nearfield Studio Monitor | USB-C + TRS + Bluetooth | 80W/ch', 'review': 'Monitor jarak dekat paling akurat di kelas desktop Rp 5 jutaan dengan dispersi sangat merata dan port depan.'},
    {'name': 'Audioengine A2+ Wireless', 'sheet': 'Speaker 2 unit', 'price': 4299000, 'score': 8.1, 'specs': 'Desktop 2.0 60W Peak | Built-in USB DAC + Bluetooth aptX', 'review': 'Sangat ringkas untuk meja minimalis dengan finishing premium dan DAC USB terintegrasi.'},
    {'name': 'Audioengine A5+ Wireless', 'sheet': 'Speaker 2 unit', 'price': 6999000, 'score': 8.4, 'specs': 'Powered Bookshelf 150W Peak | Kevlar Woofer + aptX HD', 'review': 'Versi lebih besar dari A2+ dengan ekstensi bass jauh lebih mantap untuk ruang kerja maupun ruang keluarga.'},
    {'name': 'Swans HiVi OS-10', 'sheet': 'Speaker 2 unit', 'price': 1990000, 'score': 8.4, 'specs': '62W RMS | 4" Woofer + Isodynamic-style Silk Dome | Touch Control', 'review': 'Speaker desktop bersuara musikal, vokal intim dan detail tinggi halus dengan bodi kayu elegan.'},
    {'name': 'Microlab B77BT', 'sheet': 'Speaker 2 unit', 'price': 1150000, 'score': 7.8, 'specs': '64W RMS | 4" Woofer + 0.75" Tweeter | Bluetooth', 'review': 'Alternatif budget selain Edifier dengan karakter suara hangat dan output suara cukup lantang.'},
    {'name': 'Logitech Z407', 'sheet': 'Speaker 2 unit', 'price': 1399000, 'score': 7.7, 'specs': '2.1 System 80W Peak | Wireless Control Dial | BT + USB + 3.5mm', 'review': 'Keunggulan utama ada pada dial kontrol nirkabelnya dan subwoofer ringkas untuk pemakaian harian PC.'},
    {'name': 'Logitech Z623', 'sheet': 'Speaker 2 unit', 'price': 2499000, 'score': 7.9, 'specs': 'THX Certified 2.1 | 200W RMS | 7" Subwoofer', 'review': 'Mengutamakan dentuman sub-bass kuat untuk film aksi dan gaming di meja komputer.'},
    {'name': 'Creative Pebble V3', 'sheet': 'Speaker 2 unit', 'price': 549000, 'score': 7.8, 'specs': 'USB-C Audio + Power | Bluetooth 5.0 | Clear Dialog', 'review': 'Speaker budget terbaik di bawah Rp 600 ribu untuk meja kecil, cukup colok satu kabel USB-C ke laptop.'},
    {'name': 'Creative Pebble Pro', 'sheet': 'Speaker 2 unit', 'price': 999000, 'score': 8.0, 'specs': 'Up to 30W RMS (PD) | RGB + Bluetooth 5.3 + USB-C', 'review': 'Upgrade dari Pebble V3 dengan separasi vokal lebih jelas serta dukungan daya USB PD agar lebih bertenaga.'},
    # Soundbars
    {'name': 'Samsung HW-C450', 'sheet': 'Soundbar', 'price': 1799000, 'score': 7.9, 'specs': '2.1 Channel 300W | Wireless Subwoofer | DTS Virtual:X', 'review': 'Soundbar entry-level paling populer untuk upgrade suara TV bawaan dengan subwoofer nirkabel.'},
    {'name': 'Samsung HW-Q600C', 'sheet': 'Soundbar', 'price': 4499000, 'score': 8.4, 'specs': '3.1.2 Channel Dolby Atmos | Acoustic Beam | eARC', 'review': 'Menambahkan kanal tengah khusus untuk dialog film agar tidak tenggelam oleh efek ledakan.'},
    {'name': 'Samsung HW-Q800D', 'sheet': 'Soundbar', 'price': 7499000, 'score': 8.8, 'specs': '5.1.2 Channel True Dolby Atmos | SpaceFit Sound Pro | eARC', 'review': 'Performa film dan bass berkelas dengan kalibrasi ruangan otomatis serta dukungan Q-Symphony.'},
    {'name': 'Samsung HW-Q990D', 'sheet': 'Soundbar', 'price': 13999000, 'score': 9.4, 'specs': '11.1.4 Channel Flagship | Rear Surround + HDMI 2.1 4K120Hz', 'review': 'Referensi soundbar bioskop rumahan paling lengkap dengan speaker belakang nirkabel dan surround Atmos nyata.'},
    {'name': 'JBL Bar 2.1 Deep Bass MK2', 'sheet': 'Soundbar', 'price': 3699000, 'score': 8.2, 'specs': '2.1 Channel 300W | 6.5" Wireless Subwoofer | HDMI ARC', 'review': 'Sesuai namanya, fokus pada hentakan bass tebal untuk menonton film aksi di ruang keluarga.'},
    {'name': 'JBL Bar 500', 'sheet': 'Soundbar', 'price': 6999000, 'score': 8.5, 'specs': '5.1 Channel 590W | 10" Wireless Subwoofer | MultiBeam Atmos', 'review': 'Subwoofer 10 inci menghasilkan dentuman sinematik yang menggetarkan ruangan tanpa perlu speaker belakang.'},
    {'name': 'Sony HT-S40R', 'sheet': 'Soundbar', 'price': 4199000, 'score': 8.3, 'specs': '5.1 Real Surround 600W | Wireless Rear Amplifier + Subwoofer', 'review': 'Soundbar harga 4 jutaan yang sudah menyertakan dua speaker belakang fisik untuk efek surround nyata.'},
    {'name': 'Sonos Beam Gen 2', 'sheet': 'Soundbar', 'price': 8499000, 'score': 8.7, 'specs': '5.0 Compact Dolby Atmos | Trueplay Tuning | AirPlay 2 + eARC', 'review': 'Ukurannya ringkas tetapi suaranya sangat jernih untuk dialog maupun musik, dengan ekosistem multiroom Sonos.'},
]


def main():
    df_base = pd.read_csv(ALL_CSV)
    orig_count = len(df_base)
    df_base = df_base[~df_base['sheet_name'].isin(EXPANSION_SHEETS)].copy().reset_index(drop=True)
    print(f'Loaded base catalog: {len(df_base)} rows (cleaned {orig_count - len(df_base)} old expansion rows)')

    # Load open sources
    after_items = load_aftersound_workbook()
    after_pb = load_aftersound_pb()
    squig_prices = load_squig_price_dicts()
    sm_list = load_soundmeow()
    spin_speakers = load_spinorama_speakers()

    after_item_idx = build_candidate_index(after_items)
    after_pb_idx = build_candidate_index(after_pb)
    csi_price_idx = build_candidate_index(squig_prices['csi_idr'])
    global_price_idx = build_candidate_index(squig_prices['global_usd'])
    sm_idx = build_candidate_index(sm_list)

    # Track matched items to avoid duplicating existing catalog rows
    matched_after_keys = set()
    matched_sm_keys = set()
    matched_pb_files = set()

    backfilled_prices = 0
    matched_existing_after = 0

    # 1. Backfill existing IEM / TWS rows (never overwrite existing valid real_price_idr!)
    for idx, r in df_base.iterrows():
        cat = str(r['category_group'])
        if cat not in ('IEM', 'TWS & OWS', 'Headphone & Headset'):
            continue
        name = str(r['name'])

        ah = match_indexed(name, after_item_idx)
        pbh = match_indexed(name, after_pb_idx)
        sh = match_indexed(name, sm_idx)
        cp_hit = match_indexed(name, csi_price_idx)
        gp_hit = match_indexed(name, global_price_idx)

        if ah:
            matched_after_keys.add(norm_name(ah['full_name']))
            matched_existing_after += 1
            if (pd.isna(r.get('toped_url')) or not str(r.get('toped_url')).strip()) and ah.get('toped_url'):
                df_base.at[idx, 'toped_url'] = ah['toped_url']
            if (pd.isna(r.get('specs')) or not str(r.get('specs')).strip()) and ah.get('driver'):
                df_base.at[idx, 'specs'] = ah['driver']

        if pbh:
            matched_pb_files.add(pbh['primary_file'])

        if sh:
            matched_sm_keys.add(norm_name(sh['full_name']))
            if pd.isna(r.get('meow_score')) and sh.get('meow_10'):
                df_base.at[idx, 'meow_score'] = sh['meow_10']

        cur_rp = pd.to_numeric(r.get('real_price_idr'), errors='coerce')
        if pd.isna(cur_rp) or cur_rp <= 0:
            new_p, new_src = None, None
            if ah and ah.get('price_idr'):
                new_p, new_src = ah['price_idr'], 'Aftersound Indonesia (IDR)'
            elif cp_hit and cp_hit.get('price_idr'):
                new_p, new_src = cp_hit['price_idr'], 'CSI-Zone Official Price'
            elif sh and sh.get('price_idr_est'):
                new_p, new_src = sh['price_idr_est'], 'Estimasi Retail Global (USD->IDR)'
            elif gp_hit and gp_hit.get('price_idr_est'):
                new_p, new_src = gp_hit['price_idr_est'], 'Estimasi Retail Global (USD->IDR)'
            if new_p:
                df_base.at[idx, 'real_price_idr'] = float(new_p)
                df_base.at[idx, 'price_idr'] = float(new_p)
                df_base.at[idx, 'old_price_idr'] = float(new_p)
                df_base.at[idx, 'price_source'] = new_src
                backfilled_prices += 1

    print(f'Existing rows cross-matched Aftersound={matched_existing_after}, backfilled missing prices={backfilled_prices}')

    # Build quick lookup index of existing products by category to prevent any duplicates
    existing_norm_by_cat = {}
    existing_toks_by_cat = {}
    for _, r in df_base.iterrows():
        c = str(r['category_group'])
        existing_norm_by_cat.setdefault(c, set()).add(norm_name(r['name']))
        existing_toks_by_cat.setdefault(c, []).append({
            'full_name': str(r['name']),
            'model': str(r['name']),
        })
    existing_idx_by_cat = {c: build_candidate_index(v) for c, v in existing_toks_by_cat.items()}

    def is_duplicate(cat, name):
        nn = norm_name(name)
        if not nn:
            return True
        if nn in existing_norm_by_cat.get(cat, set()):
            return True
        idx_p = existing_idx_by_cat.get(cat)
        if idx_p and match_indexed(name, idx_p) is not None:
            return True
        return False

    def register_added(cat, name):
        existing_norm_by_cat.setdefault(cat, set()).add(norm_name(name))
        lst = existing_toks_by_cat.setdefault(cat, [])
        lst.append({'full_name': name, 'model': name})
        existing_idx_by_cat[cat] = build_candidate_index(lst)

    new_rows = []
    after_fr_targets = []  # (new_row_idx_placeholder, pfile)

    # 2. Add missing IEMs/TWS from Aftersound Workbook
    added_after = 0
    for it in after_items:
        cat = it['cat']
        if norm_name(it['full_name']) in matched_after_keys or is_duplicate(cat, it['full_name']):
            continue

        sh = match_indexed(it['full_name'], sm_idx)
        cp_hit = match_indexed(it['full_name'], csi_price_idx)
        gp_hit = match_indexed(it['full_name'], global_price_idx)
        pbh = match_indexed(it['full_name'], after_pb_idx)

        pr = it['price_idr']
        psrc = 'Aftersound Indonesia (IDR)' if pr else None
        if not pr and cp_hit and cp_hit.get('price_idr'):
            pr, psrc = cp_hit['price_idr'], 'CSI-Zone Official Price'
        elif not pr and sh and sh.get('price_idr_est'):
            pr, psrc = sh['price_idr_est'], 'Estimasi Retail Global (USD->IDR)'
        elif not pr and gp_hit and gp_hit.get('price_idr_est'):
            pr, psrc = gp_hit['price_idr_est'], 'Estimasi Retail Global (USD->IDR)'

        sc = it['score_10']
        if pd.isna(sc) and sh and sh.get('meow_10'):
            sc = sh['meow_10']

        meow_sc = sh['meow_10'] if (sh and sh.get('meow_10')) else np.nan
        if sh:
            matched_sm_keys.add(norm_name(sh['full_name']))
        if pbh:
            matched_pb_files.add(pbh['primary_file'])

        tier_s, tier_g = score_to_tier(sc if pd.notna(sc) else np.nan)
        if it['rank'] and it['rank'] not in ('-', '#N/A', 'None'):
            tier_display = f"{it['rank']} (AS)"
        else:
            tier_display = tier_s

        src_cnt = 1 + (1 if (sh and sh.get('meow_10')) else 0) + (1 if pbh else 0)
        dsrc = 'Aftersound Indonesia' + (' + Squig Lab' if pbh else '') + (' + Soundmeow' if (sh and sh.get('meow_10')) else '')

        row_dict = {
            'category_group': cat,
            'sheet_name': 'TWS (Aftersound ID)' if cat == 'TWS & OWS' else 'IEM (Aftersound ID)',
            'name': it['full_name'],
            'highlight': (it['note'][:80] if it['note'] else (f"Rank {it['rank']} Aftersound • {it['driver']}" if it['driver'] else f"Rank {it['rank']} Aftersound Indonesia")),
            'tier': tier_display,
            'tier_group': tier_g,
            'price_idr': pr if pr else np.nan,
            'old_price_idr': pr if pr else np.nan,
            'real_price_idr': pr if pr else np.nan,
            'price_source': psrc or 'Tanpa Harga',
            'sound_score': sc if pd.notna(sc) else np.nan,
            'kitab_score': np.nan,
            'meow_score': meow_sc,
            'consensus_score': sc if pd.notna(sc) else np.nan,
            'specs': f"{it['driver']} | Rank {it['rank']} Aftersound".strip(' |'),
            'review': it['note'] or f"Kurasi Aftersound Indonesia (Rank Tonal/Teknikal: {it['rank']}).",
            'data_source': dsrc,
            'source_count': src_cnt,
            'toped_url': it['toped_url'] or (cp_hit['shop_link'] if cp_hit else ''),
            'csi_squig_url': pbh['squig_url'] if pbh else '',
            'atech_squig_url': '',
            '_pb_file': pbh['primary_file'] if pbh else None,
        }
        new_rows.append(row_dict)
        register_added(cat, it['full_name'])
        added_after += 1

    # 3. Add remaining unmatched IEMs from Soundmeow Global (140+ global consensus IEMs!)
    added_sm = 0
    for sm in sm_list:
        if norm_name(sm['full_name']) in matched_sm_keys or is_duplicate('IEM', sm['full_name']):
            continue
        pbh = match_indexed(sm['full_name'], after_pb_idx)
        gp_hit = match_indexed(sm['full_name'], global_price_idx)
        pr = sm['price_idr_est'] or (gp_hit['price_idr_est'] if gp_hit else None)
        sc = sm['meow_10']
        if pd.isna(sc) and not pr:
            continue
        tier_s, tier_g = score_to_tier(sc if sc is not None else np.nan)
        if pbh:
            matched_pb_files.add(pbh['primary_file'])
        row_dict = {
            'category_group': 'IEM',
            'sheet_name': 'IEM (Soundmeow Global)',
            'name': sm['full_name'],
            'highlight': f"Meowscore {sc}/10 ({sm['rev_count']} reviewer global)" if sc else 'Soundmeow Global IEM',
            'tier': f'{tier_s} (Global)' if tier_s != '-' else '-',
            'tier_group': tier_g,
            'price_idr': pr if pr else np.nan,
            'old_price_idr': pr if pr else np.nan,
            'real_price_idr': pr if pr else np.nan,
            'price_source': 'Estimasi Retail Global (USD->IDR)' if pr else 'Tanpa Harga',
            'sound_score': sc if sc is not None else np.nan,
            'kitab_score': np.nan,
            'meow_score': sc if sc is not None else np.nan,
            'consensus_score': sc if sc is not None else np.nan,
            'specs': f"Konsensus {sm['rev_count']} Reviewer Audio Global" if sm['rev_count'] else 'Soundmeow Global Index',
            'review': f"Agregasi ulasan komunitas & reviewer internasional (Soundmeow Global, {sm['rev_count']} pengulas).",
            'data_source': 'Soundmeow Global' + (' + Aftersound Lab' if pbh else ''),
            'source_count': 1 + (1 if pbh else 0),
            'toped_url': '',
            'csi_squig_url': pbh['squig_url'] if pbh else '',
            'atech_squig_url': '',
            '_pb_file': pbh['primary_file'] if pbh else None,
        }
        new_rows.append(row_dict)
        register_added('IEM', sm['full_name'])
        added_sm += 1

    # 4. Add Aftersound Squiglink models that have real price match (CSI-Zone / Super* Review / Hangout)
    added_pb = 0
    for pb in after_pb:
        if pb['primary_file'] in matched_pb_files or is_duplicate('IEM', pb['full_name']):
            continue
        # Skip variant suffixes like "(Foam)", "(Filter B)", "(Switch 1100)" to keep catalog clean
        if re.search(r'\((?:foam|narrow|wide|balanced|bass|treble|red|black|silver|blue|gold|brass|ti|copper|0\d|1\d|stock|shallow|deep|mod)\b', pb['model'].lower()):
            continue
        cp_hit = match_indexed(pb['full_name'], csi_price_idx)
        gp_hit = match_indexed(pb['full_name'], global_price_idx)
        pr = cp_hit['price_idr'] if (cp_hit and cp_hit.get('price_idr')) else (gp_hit['price_idr_est'] if gp_hit else None)
        if not pr:
            continue
        psrc = 'CSI-Zone Official Price' if (cp_hit and cp_hit.get('price_idr')) else 'Estimasi Retail Global (USD->IDR)'
        row_dict = {
            'category_group': 'IEM',
            'sheet_name': 'IEM (Aftersound Lab)',
            'name': pb['full_name'],
            'highlight': 'Pengukuran FR Lab Aftersound Squiglink',
            'tier': '-',
            'tier_group': 'Unknown',
            'price_idr': pr,
            'old_price_idr': pr,
            'real_price_idr': pr,
            'price_source': psrc,
            'sound_score': np.nan,
            'kitab_score': np.nan,
            'meow_score': np.nan,
            'consensus_score': np.nan,
            'specs': 'Kurva FR Aftersound Squiglink',
            'review': 'Data pengukuran respons frekuensi dari database Aftersound Indonesia Squiglink.',
            'data_source': 'Aftersound Squiglink Lab',
            'source_count': 1,
            'toped_url': cp_hit['shop_link'] if cp_hit else '',
            'csi_squig_url': pb['squig_url'],
            'atech_squig_url': '',
            '_pb_file': pb['primary_file'],
        }
        new_rows.append(row_dict)
        register_added('IEM', pb['full_name'])
        added_pb += 1

    print(f'New IEM/TWS candidates queued: Aftersound={added_after}, Soundmeow={added_sm}, Aftersound Lab Priced={added_pb}')

    # 5. Fetch/Load Aftersound FR curves in parallel for new rows & existing uncurved rows
    if os.path.exists(AFTERSOUND_FR_CACHE):
        with open(AFTERSOUND_FR_CACHE, 'r', encoding='utf-8') as f:
            after_fr_cache = json.load(f)
    else:
        after_fr_cache = {}

    needed_files = set()
    for r in new_rows:
        if r.get('_pb_file'):
            needed_files.add(r['_pb_file'])
    for _, r in df_base.iterrows():
        if r['category_group'] in ('IEM', 'TWS & OWS') and (pd.isna(r.get('fr_curve_json')) or not str(r.get('fr_curve_json')).startswith('[')):
            pbh = match_indexed(str(r['name']), after_pb_idx)
            if pbh:
                needed_files.add(pbh['primary_file'])

    to_fetch = [fn for fn in sorted(needed_files) if fn not in after_fr_cache]
    if to_fetch:
        print(f'Fetching {len(to_fetch)} Aftersound FR measurement files in parallel...')
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            fetched = dict(zip(to_fetch, ex.map(download_aftersound_fr, to_fetch)))
        after_fr_cache.update(fetched)
        with open(AFTERSOUND_FR_CACHE, 'w', encoding='utf-8') as f:
            json.dump(after_fr_cache, f)

    valid_as_fr = sum(1 for k in needed_files if after_fr_cache.get(k) is not None)
    print(f'Aftersound FR ready: {valid_as_fr} / {len(needed_files)} files')

    # Attach Aftersound FR to existing uncurved rows if matched
    attached_existing_fr = 0
    for idx, r in df_base.iterrows():
        if r['category_group'] in ('IEM', 'TWS & OWS') and (pd.isna(r.get('fr_curve_json')) or not str(r.get('fr_curve_json')).startswith('[')):
            pbh = match_indexed(str(r['name']), after_pb_idx)
            if pbh:
                fr = after_fr_cache.get(pbh['primary_file'])
                if fr:
                    df_base.at[idx, 'lab_tonal_score'] = fr['lab_tonal_score']
                    df_base.at[idx, 'target_rmse_db'] = fr['target_rmse_db']
                    df_base.at[idx, 'tuning_sig'] = fr['tuning_sig']
                    df_base.at[idx, 'sub_bass_db'] = fr['sub_bass_db']
                    df_base.at[idx, 'mid_bass_db'] = fr['mid_bass_db']
                    df_base.at[idx, 'low_mid_db'] = fr['low_mid_db']
                    df_base.at[idx, 'upper_mid_db'] = fr['upper_mid_db']
                    df_base.at[idx, 'sibilance_pk_db'] = fr['sibilance_pk_db']
                    df_base.at[idx, 'treble_air_db'] = fr['treble_air_db']
                    df_base.at[idx, 'fr_curve_json'] = json.dumps(fr['fr_curve'])
                    if pd.isna(r.get('csi_squig_url')) or not str(r.get('csi_squig_url')).strip():
                        df_base.at[idx, 'csi_squig_url'] = pbh['squig_url']
                    for sub_k, est_k in [('bass', 'est_bass'), ('lo_mid', 'est_lo_mid'), ('hi_mid', 'est_hi_mid'), ('treble', 'est_treble'), ('voc', 'est_voc')]:
                        if pd.isna(r.get(sub_k)):
                            df_base.at[idx, sub_k] = fr[est_k]
                    attached_existing_fr += 1

    # Enrich new IEM rows with FR + multi-source consensus + 7 genres
    for r in new_rows:
        pfile = r.pop('_pb_file', None)
        fr = after_fr_cache.get(pfile) if pfile else None
        if fr:
            r['lab_tonal_score'] = fr['lab_tonal_score']
            r['target_rmse_db'] = fr['target_rmse_db']
            r['tuning_sig'] = fr['tuning_sig']
            r['sub_bass_db'] = fr['sub_bass_db']
            r['mid_bass_db'] = fr['mid_bass_db']
            r['low_mid_db'] = fr['low_mid_db']
            r['upper_mid_db'] = fr['upper_mid_db']
            r['sibilance_pk_db'] = fr['sibilance_pk_db']
            r['treble_air_db'] = fr['treble_air_db']
            r['fr_curve_json'] = json.dumps(fr['fr_curve'])
            r['bass'] = fr['est_bass']
            r['lo_mid'] = fr['est_lo_mid']
            r['hi_mid'] = fr['est_hi_mid']
            r['treble'] = fr['est_treble']
            r['voc'] = fr['est_voc']
            if pd.isna(r.get('sound_score')):
                r['sound_score'] = fr['lab_tonal_score']
                tier_s, tier_g = score_to_tier(fr['lab_tonal_score'])
                r['tier'] = f'{tier_s} (Lab)'
                r['tier_group'] = tier_g
                r['highlight'] = f"Lab Tonal {fr['lab_tonal_score']}/10 • {fr['tuning_sig']}"

        # Consensus score blending reviewer + Soundmeow + Aftersound Lab FR
        vals, wts = [], []
        if r['sheet_name'].startswith(('IEM (Aftersound ID)', 'TWS (Aftersound ID)')) and pd.notna(r.get('sound_score')):
            vals.append(float(r['sound_score'])); wts.append(0.45)
        if pd.notna(r.get('meow_score')):
            vals.append(float(r['meow_score'])); wts.append(0.30)
        if pd.notna(r.get('lab_tonal_score')):
            vals.append(float(r['lab_tonal_score'])); wts.append(0.30)
        if vals:
            cons = round(float(np.average(vals, weights=wts)), 2)
            r['consensus_score'] = cons
            if len(vals) >= 2:
                spread = float(np.std(vals))
                r['agreement_pct'] = round(max(65.0, min(99.5, 100.0 - spread * 14.0)), 1)

        if r['category_group'] in ('IEM', 'TWS & OWS', 'Headphone & Headset'):
            r.update(compute_genre_scores_for_row(r))

    # 6. Expand Speakers: Spinorama Lab + Curated Indonesia Mainstream
    added_spin = 0
    for sp in spin_speakers:
        name = sp['full_name']
        if is_duplicate('Speaker & Soundbar', name):
            continue
        pref_b = sp['pref_base']
        pref_eq = sp.get('pref_eq')
        score_10 = round(min(9.6, max(4.8, 4.2 + pref_b * 0.72)), 2)
        tier_s, tier_g = score_to_tier(score_10)

        amt = sp['amount']
        shape = sp['shape']
        mult = 2.0 if (amt == 'each' and shape in ('bookshelves', 'floorstanders', 'monitors', 'surround')) else 1.0
        pr_idr = round(sp['price_usd'] * mult * USD_TO_IDR, -4)
        pair_note = 'harga per pasang (2 unit)' if mult == 2.0 else ('harga sepasang/unit' if amt == 'pair' else 'harga per unit')

        if shape == 'soundbar':
            sh_name = 'Soundbar'
        elif shape in ('bluetooth', 'smartspeaker'):
            sh_name = 'Blutut Speaker'
        elif sp['type'] == 'active' and shape in ('bookshelves', 'monitors', 'desktop'):
            sh_name = 'Speaker Aktif & Monitor (Spinorama)'
        else:
            sh_name = 'Speaker Pasif & Hi-Fi (Spinorama)'

        eq_str = f" | Skor dg EQ {pref_eq:.2f}" if pref_eq is not None else ''
        orig_str = f" | Lab: {sp['origin']}" if sp.get('origin') else ''
        sp_type_id = 'Aktif / Powered' if sp['type'] == 'active' else 'Pasif (Butuh Amplifier)'

        new_rows.append({
            'category_group': 'Speaker & Soundbar',
            'sheet_name': sh_name,
            'name': name,
            'highlight': f"Harman Score {pref_b:.2f}{eq_str} • {sp_type_id}",
            'tier': f'{tier_s} (Lab)',
            'tier_group': tier_g,
            'price_idr': pr_idr,
            'old_price_idr': pr_idr,
            'real_price_idr': pr_idr,
            'price_source': 'Spinorama Global (USD->IDR)',
            'sound_score': score_10,
            'kitab_score': np.nan,
            'consensus_score': score_10,
            'lab_tonal_score': score_10,
            'specs': f"{sp_type_id} | {shape.title()} | Pref. {pref_b:.2f}{eq_str} ({pair_note}){orig_str}",
            'review': f"Pengukuran laboratorium CEA-2034 (Spinorama.org). Skor preferensi Harman {pref_b:.2f}/10{' (naik ke ' + f'{pref_eq:.2f}' + ' setelah EQ)' if pref_eq else ''}. Estimasi {pair_note}.",
            'data_source': 'Spinorama Lab (CEA-2034)',
            'source_count': 1,
        })
        register_added('Speaker & Soundbar', name)
        added_spin += 1

    added_curated_sp = 0
    for csp in CURATED_ID_SPEAKERS:
        if is_duplicate('Speaker & Soundbar', csp['name']):
            continue
        tier_s, tier_g = score_to_tier(csp['score'])
        new_rows.append({
            'category_group': 'Speaker & Soundbar',
            'sheet_name': csp['sheet'],
            'name': csp['name'],
            'highlight': csp['specs'].split('|')[0].strip(),
            'tier': tier_s,
            'tier_group': tier_g,
            'price_idr': float(csp['price']),
            'old_price_idr': float(csp['price']),
            'real_price_idr': float(csp['price']),
            'price_source': 'Referensi Pasar Indonesia',
            'sound_score': csp['score'],
            'kitab_score': np.nan,
            'consensus_score': csp['score'],
            'specs': csp['specs'],
            'review': csp['review'],
            'data_source': 'Kurasi Pasar Indonesia',
            'source_count': 1,
        })
        register_added('Speaker & Soundbar', csp['name'])
        added_curated_sp += 1

    print(f'Attached FR to existing rows: {attached_existing_fr}')
    print(f'New Speaker rows queued: Spinorama={added_spin}, Curated ID={added_curated_sp}')

    # 7. Merge DataFrame, ensure all columns align cleanly
    df_new = pd.DataFrame(new_rows)
    for col in df_base.columns:
        if col not in df_new.columns:
            df_new[col] = np.nan
    df_new = df_new[df_base.columns]
    df_all = pd.concat([df_base, df_new], ignore_index=True)

    # Recompute price brackets
    df_all['price_bracket'] = df_all['real_price_idr'].apply(calc_price_bracket)

    # Recompute OLS regressions per category (>= 10 priced & scored rows)
    df_all['predicted_score'] = np.nan
    df_all['value_residual'] = np.nan
    regressions = {}

    for cat_name, grp in df_all.groupby('category_group'):
        valid = grp.dropna(subset=['real_price_idr', 'consensus_score'])
        valid = valid[valid['real_price_idr'] > 0]
        if len(valid) >= 10:
            x = np.log10(valid['real_price_idr'].astype(float))
            y = valid['consensus_score'].astype(float)
            slope, intercept, r_val, _, _ = stats.linregress(x, y)
            rho, _ = stats.spearmanr(x, y)
            pred = (intercept + slope * x).round(2)
            resid = (y - pred).round(2)
            df_all.loc[valid.index, 'predicted_score'] = pred
            df_all.loc[valid.index, 'value_residual'] = resid
            regressions[str(cat_name)] = {
                'slope_per_10x': round(float(slope), 3),
                'intercept': round(float(intercept), 3),
                'r_squared': round(float(r_val ** 2), 3),
                'spearman_rho': round(float(rho), 3),
            }

    df_all.to_csv(ALL_CSV, index=False)

    # Update all_audio_summary.json keeping exact list-of-dicts contract
    with open(SUMMARY_JSON, 'r', encoding='utf-8') as f:
        summ = json.load(f)

    cat_rows = []
    for cat_name, grp in sorted(df_all.groupby('category_group'), key=lambda kv: str(kv[0])):
        priced = grp['real_price_idr'].dropna()
        priced = priced[priced > 0]
        sc_col = grp['consensus_score'].fillna(grp['sound_score']).dropna()
        live_cnt = int(grp['price_source'].astype(str).str.contains('Live|CSI-Zone', case=False, na=False).sum())
        cat_rows.append({
            'category_group': str(cat_name),
            'count': int(len(grp)),
            'priced': int(len(priced)),
            'live_verified': live_cnt,
            'median_price': round(float(priced.median()), 1) if len(priced) else None,
            'mean_score': round(float(sc_col.mean()), 2) if len(sc_col) else None,
        })

    summ['categories'] = cat_rows
    summ['regressions'] = regressions
    with open(SUMMARY_JSON, 'w', encoding='utf-8') as f:
        json.dump(summ, f, indent=2, ensure_ascii=False)

    # Update csizone_squig_data.json with unique Aftersound FR variants (idempotent!)
    with open(SQUIG_JSON, 'r', encoding='utf-8') as f:
        sq = json.load(f)
    base_variants = [v for v in sq.get('variants', sq.get('catalog', [])) if v.get('lab_source') != 'Aftersound']
    existing_sq_names = {norm_name(v.get('full_name') or v.get('base_name') or '') for v in base_variants}
    as_added_sq = 0
    for pb in after_pb:
        fr = after_fr_cache.get(pb['primary_file'])
        if not fr:
            continue
        if norm_name(pb['full_name']) in existing_sq_names:
            continue
        existing_sq_names.add(norm_name(pb['full_name']))
        cp_hit = match_indexed(pb['full_name'], csi_price_idx)
        gp_hit = match_indexed(pb['full_name'], global_price_idx)
        pr = cp_hit['price_idr'] if (cp_hit and cp_hit.get('price_idr')) else (gp_hit['price_idr_est'] if gp_hit else None)
        entry = {
            'brand': pb['brand'],
            'model': pb['model'],
            'full_name': pb['full_name'],
            'base_name': pb['full_name'],
            'file': pb['primary_file'],
            'csi_price': pr,
            'csi_price_raw': '',
            'shop_link': cp_hit['shop_link'] if cp_hit else '',
            'squig_url': pb['squig_url'],
            'lab_source': 'Aftersound',
        }
        entry.update(fr)
        base_variants.append(entry)
        as_added_sq += 1

    sq['variants'] = base_variants
    sq['total_fr_variants'] = len(base_variants)
    with open(SQUIG_JSON, 'w', encoding='utf-8') as f:
        json.dump(sq, f)

    print('\n=== CATALOG EXPANSION COMPLETE ===')
    print(f'Total products: {len(df_all)} (was {len(df_base)})')
    print('Category distribution:')
    for cr in cat_rows:
        print(f"  {cr['category_group']:22s}: {cr['count']:4d} total | {cr['priced']:4d} priced | mean={cr['mean_score']}")
    print('Regressions:', list(regressions.keys()))
    print(f'Squig FR variants: {len(base_variants)} (+{as_added_sq} Aftersound)')


if __name__ == '__main__':
    main()
