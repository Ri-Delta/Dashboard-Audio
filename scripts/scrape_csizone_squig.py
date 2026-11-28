import concurrent.futures
import json
import os
import re
import urllib.parse
import urllib.request
import numpy as np
import pandas as pd
from scipy import stats

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PB_PATH = os.path.join(BASE_DIR, 'data', 'csizone_phone_book.json')
ALL_CSV = os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv')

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

def parse_idr(val):
    if not val:
        return None
    s = str(val).strip()
    if 'discont' in s.lower() or 'free' in s.lower():
        return None
    digits = re.sub(r'[^\d]', '', s)
    if digits.isdigit():
        v = float(digits)
        if 10_000 <= v <= 500_000_000:
            return v
    return None

def norm_name(s):
    s = str(s).lower()
    s = s.replace('7hz-salnotes', '7hz').replace('salnotes', '7hz')
    s = s.replace("wan'er", 'waner').replace('wan er', 'waner')
    s = s.replace('d-fi', 'dfi').replace('dawn-ms', 'dawn ms')
    s = s.replace('mk.ii', 'mk2').replace('mkii', 'mk2').replace('mk ii', 'mk2')
    s = s.replace('mk.iii', 'mk3').replace('mkiii', 'mk3').replace('mk.iv', 'mk4').replace('mkiv', 'mk4')
    s = re.sub(r'\biii\b', '3', s)
    s = re.sub(r'\bii\b', '2', s)
    # Split letters and digits like supermix4 -> supermix 4
    s = re.sub(r'([a-z])(\d)', r'\1 \2', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s).strip()
    return s

STOP_WORDS = {
    'iem', 'tws', 'new', 'the', 'and', 'with', 'dsp', 'mic', 'edition', 'version',
    'audio', 'ear', 'ears', 'crinacle', 'hbb', 'celest', 'sg', 's', 'g', 'x',
    'non', 'switch', 'ver', 'putih', 'hitam', 'blue', 'red'
}

def token_set(s):
    return {t for t in norm_name(s).split() if (len(t) > 1 or t.isdigit()) and t not in STOP_WORDS}

with open(PB_PATH, 'r', encoding='utf-8') as f:
    pb = json.load(f)

csi_models = []
all_variants = []

for b in pb:
    bname = b.get('name', '').strip()
    for p in b.get('phones', []):
        pname = p.get('name', '').strip()
        f_val = p.get('file', '')
        files = f_val if isinstance(f_val, list) else ([f_val] if f_val else [])
        if not files:
            continue
        full = f"{bname} {pname}".strip()
        price_val = parse_idr(p.get('price', ''))
        price_raw = str(p.get('price', '')).strip()
        shop_link = str(p.get('shopLink', '')).strip()

        model_entry = {
            'brand': bname,
            'model': pname,
            'full_name': full,
            'primary_file': str(files[0]).strip(),
            'variant_files': [str(x).strip() for x in files],
            'variant_count': len(files),
            'csi_price': price_val,
            'csi_price_raw': price_raw,
            'shop_link': shop_link,
            'squig_url': f"https://csi-zone.squig.link/?share={urllib.parse.quote(str(files[0]).strip().replace(' ', '_'))}"
        }
        csi_models.append(model_entry)
        for vf in files:
            all_variants.append({
                'brand': bname,
                'model': pname,
                'full_name': full if len(files) == 1 else f"{full} [{vf}]",
                'base_name': full,
                'file': str(vf).strip(),
                'csi_price': price_val,
                'csi_price_raw': price_raw,
                'shop_link': shop_link,
                'squig_url': f"https://csi-zone.squig.link/?share={urllib.parse.quote(str(vf).strip().replace(' ', '_'))}"
            })

def download_and_analyze_fr(file_name):
    for suffix in [' L.txt', ' R.txt', '.txt']:
        url = 'https://csi-zone.squig.link/data/' + urllib.parse.quote(file_name + suffix)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        try:
            raw = urllib.request.urlopen(req, timeout=12).read().decode('utf-8', errors='replace')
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
            if len(freqs) >= 50:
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
                # Smoothness metric: std of second differences across curve
                roughness = float(np.std(np.diff(interp_db, n=2)))
                lab_score = round(max(5.0, min(9.7, 9.85 - 0.38 * rmse - 0.12 * roughness)), 2)

                # Derive 0-10 sub-scores from FR curve relative to ideal bands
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
                    'fr_curve': [round(float(x), 2) for x in interp_db],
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
                    'est_voc': voc_sc
                }
        except Exception:
            continue
    return None

CACHE_PATH = os.path.join(BASE_DIR, 'data', 'csizone_fr_cache.json')
unique_files = list({v['file'] for v in all_variants})
if os.path.exists(CACHE_PATH):
    with open(CACHE_PATH, 'r', encoding='utf-8') as f:
        fr_results = json.load(f)
    print(f'Loaded {len(fr_results)} cached FR files from {CACHE_PATH}')
else:
    print(f'Scraping {len(unique_files)} unique FR files across {len(csi_models)} CSI-Zone IEM models...')
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
        fr_results = dict(zip(unique_files, ex.map(download_and_analyze_fr, unique_files)))
    with open(CACHE_PATH, 'w', encoding='utf-8') as f:
        json.dump(fr_results, f)

valid_fr_count = sum(1 for v in fr_results.values() if v is not None)
print(f'Successfully scraped and analyzed {valid_fr_count} / {len(unique_files)} FR measurement files!')

# Attach primary FR metrics to csi_models and all_variants
for m in csi_models:
    res = fr_results.get(m['primary_file'])
    if res:
        m.update(res)

catalog_variants = []
for v in all_variants:
    res = fr_results.get(v['file'])
    if res:
        v_copy = dict(v)
        v_copy.update(res)
        catalog_variants.append(v_copy)

# Reload clean Kitab Audio dataset (before any previous CSI-Zone rows were appended)
# First re-run or filter only original Kitab Audio rows
df_orig = pd.read_csv(ALL_CSV)
if 'data_source' in df_orig.columns:
    df_orig = df_orig[df_orig['data_source'] != 'CSI-Zone Squiglink Lab'].copy()
df_orig['data_source'] = 'Kitab Audio'

with_fr_models = [m for m in csi_models if 'fr_curve' in m]

def match_csi_enhanced(row):
    if row['category_group'] not in ['IEM', 'TWS & OWS', 'Headphone & Headset']:
        return None
    name = str(row['name'])
    n_norm = norm_name(name)
    n_toks = token_set(name)
    best_item, best_score = None, 0.0

    for c in with_fr_models:
        c_full = norm_name(c['full_name'])
        c_mod = norm_name(c['model'])
        if n_norm == c_full or (len(c_mod) >= 3 and (n_norm == c_mod or n_norm.endswith(' ' + c_mod)) and norm_name(c['brand']).split()[0] in n_norm):
            return c
        c_toks = token_set(c['full_name'])
        m_toks = token_set(c['model'])
        if not m_toks:
            continue
        inter = len(n_toks & c_toks)
        mod_inter = len(n_toks & m_toks)
        if mod_inter == len(m_toks) and inter >= 2:
            sc = inter / max(len(n_toks), len(c_toks)) + 0.5
            if sc > best_score:
                best_score = sc
                best_item = c
    return best_item if best_score >= 0.85 else None

for col in ['csi_name', 'csi_price', 'csi_shop_link', 'csi_squig_url', 'lab_tonal_score', 'target_rmse_db', 'tuning_sig', 'sub_bass_db', 'mid_bass_db', 'upper_mid_db', 'sibilance_pk_db', 'treble_air_db', 'validation_status', 'consensus_score']:
    df_orig[col] = None

matched_csi_names = set()
for idx, r in df_orig.iterrows():
    m = match_csi_enhanced(r)
    if m:
        matched_csi_names.add(m['full_name'])
        df_orig.at[idx, 'data_source'] = 'Kitab Audio + CSI-Zone Lab'
        df_orig.at[idx, 'csi_name'] = m['full_name']
        df_orig.at[idx, 'csi_price'] = m['csi_price']
        if pd.isna(r['price_idr']) and m['csi_price']:
            df_orig.at[idx, 'price_idr'] = m['csi_price']
        df_orig.at[idx, 'csi_shop_link'] = m['shop_link']
        df_orig.at[idx, 'csi_squig_url'] = m['squig_url']
        df_orig.at[idx, 'lab_tonal_score'] = m['lab_tonal_score']
        df_orig.at[idx, 'target_rmse_db'] = m['target_rmse_db']
        df_orig.at[idx, 'tuning_sig'] = m['tuning_sig']
        df_orig.at[idx, 'sub_bass_db'] = m['sub_bass_db']
        df_orig.at[idx, 'mid_bass_db'] = m['mid_bass_db']
        df_orig.at[idx, 'upper_mid_db'] = m['upper_mid_db']
        df_orig.at[idx, 'sibilance_pk_db'] = m['sibilance_pk_db']
        df_orig.at[idx, 'treble_air_db'] = m['treble_air_db']

        subj = r['sound_score']
        lab = m['lab_tonal_score']
        if pd.notna(subj) and lab is not None:
            df_orig.at[idx, 'consensus_score'] = round(0.60 * float(subj) + 0.40 * float(lab), 2)
            df_orig.at[idx, 'validation_status'] = 'Tervalidasi Silang (Kitab + Lab FR)'
        else:
            df_orig.at[idx, 'consensus_score'] = lab
            df_orig.at[idx, 'validation_status'] = 'Terukur di Squiglink'
    else:
        df_orig.at[idx, 'consensus_score'] = r['sound_score'] if pd.notna(r['sound_score']) else None

# Now add all unmatched CSI-Zone IEM models directly to the master dataset!
tws_keywords = ['tw', 'space travel', 'moca', 'ceramics', 'earfree', 'quietsea', 'mtw200', 'robin']
new_rows = []
for m in with_fr_models:
    if m['full_name'] in matched_csi_names:
        continue
    is_tws = any(k in m['full_name'].lower() for k in tws_keywords)
    cat_grp = 'TWS & OWS' if is_tws else 'IEM'
    sheet_nm = 'TWS (CSI-Zone Lab)' if is_tws else 'IEM (CSI-Zone Lab)'

    lab_sc = m['lab_tonal_score']
    if lab_sc >= 8.95:
        tier, t_grp = 'S (Lab)', 'S-Tier'
    elif lab_sc >= 8.65:
        tier, t_grp = 'A (Lab)', 'A-Tier'
    elif lab_sc >= 8.30:
        tier, t_grp = 'B (Lab)', 'B-Tier'
    else:
        tier, t_grp = 'C (Lab)', 'C-Tier'

    specs_str = f"FR: {m['tuning_sig']} | RMSE Target: {m['target_rmse_db']} dB | {m['variant_count']} Kurva FR"
    rev_str = (
        f"Data Pengukuran Lab CSI-Zone Squiglink ({m['variant_count']} varian pengukuran). "
        f"Karakter: {m['tuning_sig']} (Sub-Bass {m['sub_bass_db']:+.1f} dB, Mid-Bass {m['mid_bass_db']:+.1f} dB, "
        f"Pinna/Upper-Mid {m['upper_mid_db']:+.1f} dB, Sibilance Peak {m['sibilance_pk_db']:+.1f} dB, "
        f"Deviasi Target RMSE {m['target_rmse_db']} dB)."
    )

    new_rows.append({
        'category_group': cat_grp,
        'sheet_name': sheet_nm,
        'name': m['full_name'],
        'highlight': f"Lab Tonal {lab_sc}/10 • {m['tuning_sig']}",
        'tier': tier,
        'tier_group': t_grp,
        'price_idr': m['csi_price'],
        'sound_score': lab_sc,
        'bass': m['est_bass'],
        'lo_mid': m['est_lo_mid'],
        'hi_mid': m['est_hi_mid'],
        'treble': m['est_treble'],
        'voc': m['est_voc'],
        'specs': specs_str,
        'review': rev_str,
        'data_source': 'CSI-Zone Squiglink Lab',
        'csi_name': m['full_name'],
        'csi_price': m['csi_price'],
        'csi_shop_link': m['shop_link'],
        'csi_squig_url': m['squig_url'],
        'lab_tonal_score': lab_sc,
        'target_rmse_db': m['target_rmse_db'],
        'tuning_sig': m['tuning_sig'],
        'sub_bass_db': m['sub_bass_db'],
        'mid_bass_db': m['mid_bass_db'],
        'upper_mid_db': m['upper_mid_db'],
        'sibilance_pk_db': m['sibilance_pk_db'],
        'treble_air_db': m['treble_air_db'],
        'validation_status': 'Pengukuran Lab CSI-Zone',
        'consensus_score': lab_sc
    })

df_merged = pd.concat([df_orig, pd.DataFrame(new_rows)], ignore_index=True)

# Recompute price brackets and per-category Value Residuals across the merged dataset
bins = [0, 300_000, 1_000_000, 3_000_000, 7_000_000, 1_000_000_000]
labels = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)']
df_merged['price_bracket'] = pd.cut(df_merged['price_idr'], bins=bins, labels=labels, right=True).astype(object).fillna('Tanpa Harga')

df_merged['consensus_score'] = pd.to_numeric(df_merged['consensus_score'], errors='coerce')
df_merged['lab_tonal_score'] = pd.to_numeric(df_merged['lab_tonal_score'], errors='coerce')
df_merged['price_idr'] = pd.to_numeric(df_merged['price_idr'], errors='coerce')
df_merged['sound_score'] = pd.to_numeric(df_merged['sound_score'], errors='coerce')

df_merged['predicted_score'] = np.nan
df_merged['value_residual'] = np.nan
for cat_name, grp in df_merged.groupby('category_group'):
    base = grp[grp['data_source'] != 'CSI-Zone Squiglink Lab'].dropna(subset=['price_idr', 'sound_score'])
    base = base[base['price_idr'] > 0]
    if len(base) >= 10:
        slope, intercept, _, _, _ = stats.linregress(np.log10(base['price_idr']), base['sound_score'])
        valid_all = grp.dropna(subset=['price_idr', 'consensus_score'])
        valid_all = valid_all[valid_all['price_idr'] > 0]
        pred = (intercept + slope * np.log10(valid_all['price_idr'])).round(2)
        resid = (valid_all['consensus_score'] - pred).round(2)
        df_merged.loc[valid_all.index, 'predicted_score'] = pred.astype(float)
        df_merged.loc[valid_all.index, 'value_residual'] = resid.astype(float)

df_merged.to_csv(ALL_CSV, index=False)

# Compute Best IEM Analysis Summary
iems = df_merged[df_merged['category_group'] == 'IEM'].copy()
dual_iems = iems[iems['data_source'] == 'Kitab Audio + CSI-Zone Lab'].copy()

print(f'\n=== MERGED DATASET SUMMARY ===')
print(f'Total Products Now: {len(df_merged)} (IEMs: {len(iems)})')
print('IEMs by Data Source:')
print(iems['data_source'].value_counts().to_string())

print('\n=== 1. TOP 10 BEST CONSENSUS IEMs (Kitab Audio + CSI-Zone Lab Verified) ===')
top_cons = dual_iems.sort_values('consensus_score', ascending=False).head(10)
print(top_cons[['name', 'tier', 'price_idr', 'sound_score', 'lab_tonal_score', 'consensus_score', 'tuning_sig']].to_string(index=False))

print('\n=== 2. TOP 10 BEST VALUE / GIANT KILLER IEMs (Dual Verified) ===')
top_val_dual = dual_iems.dropna(subset=['value_residual']).sort_values('value_residual', ascending=False).head(10)
print(top_val_dual[['name', 'tier', 'price_idr', 'sound_score', 'lab_tonal_score', 'consensus_score', 'value_residual', 'tuning_sig']].to_string(index=False))

print('\n=== 3. TOP 10 BEST OBJECTIVE HARMAN/BALANCED TARGET IEMs (All 193 CSI-Zone Lab) ===')
top_lab = iems[iems['lab_tonal_score'].notna()].sort_values(['lab_tonal_score', 'target_rmse_db'], ascending=[False, True]).head(12)
print(top_lab[['name', 'data_source', 'price_idr', 'lab_tonal_score', 'target_rmse_db', 'tuning_sig']].to_string(index=False))

print('\n=== 4. BEST IEM PER PRICE BRACKET (By Consensus Score & By Value Residual) ===')
for b in labels:
    sub = iems[iems['price_bracket'] == b]
    best_sc = sub.sort_values('consensus_score', ascending=False).head(2)
    best_vl = sub.dropna(subset=['value_residual']).sort_values('value_residual', ascending=False).head(2)
    sc_names = ', '.join([f"{r['name']} ({r['consensus_score']})" for _, r in best_sc.iterrows()])
    vl_names = ', '.join([f"{r['name']} (+{r['value_residual']})" for _, r in best_vl.iterrows()])
    print(f'  {b:28s} | Best Score: {sc_names} | Best Value: {vl_names}')

# Save updated squig JSON (with all 432 variants in catalog_variants and 193 models in catalog)
out_squig = {
    'std_freqs': STD_FREQS,
    'target_db': TARGET_DB,
    'matched_count': int(len(dual_iems)),
    'total_csizone_models': len(with_fr_models),
    'total_fr_variants': len(catalog_variants),
    'catalog': with_fr_models,
    'variants': catalog_variants
}
with open(os.path.join(BASE_DIR, 'data', 'csizone_squig_data.json'), 'w', encoding='utf-8') as f:
    json.dump(out_squig, f)
