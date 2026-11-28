import json
import os
import re
import numpy as np
import pandas as pd
from scipy import stats

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATECH_PB = os.path.join(BASE_DIR, 'data', 'atech_phone_book.json')
ATECH_CACHE = os.path.join(BASE_DIR, 'data', 'atech_fr_cache.json')
CSI_PB = os.path.join(BASE_DIR, 'data', 'csizone_phone_book.json')
CSI_CACHE = os.path.join(BASE_DIR, 'data', 'csizone_fr_cache.json')
CSI_SQUIG = os.path.join(BASE_DIR, 'data', 'csizone_squig_data.json')
SOUNDMEOW_CSV = os.path.join(BASE_DIR, 'data', 'soundmeow_ratings.csv')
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

def norm_name(s):
    s = str(s).lower()
    # Remove slash duplicate numerals like "chu 2 / ii" or "space travel 2 / ii"
    s = re.sub(r'(\d+)\s*/\s*(?:ii|iii|iv)\b', r'\1', s)
    s = s.replace('7hz-salnotes', '7hz').replace('salnotes', '7hz')
    s = s.replace('tangzu', 'tangzu').replace('mangird', 'xenns').replace('xenns xenns', 'xenns')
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

STOP_WORDS = {
    'iem', 'tws', 'new', 'the', 'and', 'with', 'dsp', 'mic', 'edition', 'version',
    'audio', 'ear', 'ears', 'crinacle', 'hbb', 'celest', 'sg', 's', 'g', 'x',
    'non', 'switch', 'ver', 'putih', 'hitam', 'blue', 'red', 'hifi', 'in', 'monitor',
    '2021', '2025', '7th', 'gen', '2nd'
}

def token_set(s):
    return {t for t in norm_name(s).split() if (len(t) > 1 or t.isdigit()) and t not in STOP_WORDS}

def match_candidate(name, candidates):
    n_norm = norm_name(name)
    n_toks = token_set(name)
    n_nums = {t for t in n_toks if t.isdigit()}
    best, best_sc = None, 0.0
    for c in candidates:
        c_full = norm_name(c['full_name'])
        c_mod = norm_name(c['model'])
        c_toks = token_set(c['full_name'])
        m_toks = token_set(c['model'])
        c_nums = {t for t in c_toks if t.isdigit()}
        if n_nums != c_nums:
            continue
        if n_norm == c_full or (len(c_mod) >= 3 and (n_norm == c_mod or n_norm.endswith(' ' + c_mod))):
            return c
        if not m_toks:
            continue
        if len(n_toks & m_toks) == len(m_toks) and len(n_toks & c_toks) >= 2:
            sc = len(n_toks & c_toks) / max(len(n_toks), len(c_toks)) + 0.5
            if sc > best_sc:
                best_sc = sc
                best = c
    return best if best_sc >= 0.82 else None

# 1. Load cached CSI-Zone & ATechReviews FR databases
with open(CSI_PB, 'r', encoding='utf-8') as f:
    csi_pb = json.load(f)
with open(CSI_CACHE, 'r', encoding='utf-8') as f:
    csi_cache = json.load(f)

csi_models = []
for b in csi_pb:
    bname = b.get('name', '').strip()
    for p in b.get('phones', []):
        pname = p.get('name', '').strip()
        fl = p.get('file')
        files = fl if isinstance(fl, list) else ([fl] if fl else [])
        if not files: continue
        pfile = str(files[0]).strip()
        res = csi_cache.get(pfile)
        if not res: continue
        pr_digits = re.sub(r'[^\d]', '', str(p.get('price', '')))
        pr_val = float(pr_digits) if (pr_digits.isdigit() and 10000 <= float(pr_digits) <= 500000000) else None
        m = {
            'brand': bname, 'model': pname, 'full_name': f"{bname} {pname}".strip(),
            'primary_file': pfile, 'variant_count': len(files),
            'csi_price': pr_val, 'shop_link': str(p.get('shopLink', '')).strip(),
            'squig_url': f"https://csi-zone.squig.link/?share={pfile.replace(' ', '_')}"
        }
        m.update(res)
        csi_models.append(m)

with open(ATECH_PB, 'r', encoding='utf-8') as f:
    atech_pb = json.load(f)
with open(ATECH_CACHE, 'r', encoding='utf-8') as f:
    atech_cache = json.load(f)

atech_models = []
for b in atech_pb:
    bname = b.get('name', '').strip()
    for p in b.get('phones', []):
        pname = p.get('name', '').strip()
        fl = p.get('file')
        files = fl if isinstance(fl, list) else ([fl] if fl else [])
        if not files: continue
        pfile = str(files[0]).strip()
        res = atech_cache.get(pfile)
        if not res: continue
        m = {
            'brand': bname, 'model': pname, 'full_name': f"{bname} {pname}".strip(),
            'primary_file': pfile, 'variant_count': len(files),
            'squig_url': f"https://atechreviews.squig.link/?share={pfile.replace(' ', '_')}"
        }
        m.update(res)
        atech_models.append(m)

# 2. Load Soundmeow Global Consensus & USD Prices
sm_df = pd.read_csv(SOUNDMEOW_CSV, skiprows=1)
sm_list = []
for _, r in sm_df.iterrows():
    if pd.isna(r.get('Model')): continue
    b = str(r.get('Brand', '')).strip() if pd.notna(r.get('Brand')) else ''
    m = str(r.get('Model', '')).strip()
    full = f"{b} {m}".strip()
    p_usd = pd.to_numeric(r.get('Price (USD)'), errors='coerce')
    meow = pd.to_numeric(r.get('Meowscore'), errors='coerce')
    atech_sc = pd.to_numeric(r.get('ATech Reviews'), errors='coerce')
    sm_list.append({
        'full_name': full, 'model': m, 'brand': b,
        'price_idr_est': round(float(p_usd) * 16200.0, -3) if (pd.notna(p_usd) and p_usd > 0) else None,
        'meow_10': round(float(meow) / 10.0, 2) if (pd.notna(meow) and meow > 0) else None,
        'atech_rev_10': round(float(atech_sc) / 10.0, 2) if (pd.notna(atech_sc) and atech_sc > 0) else None,
    })

# 3. Start from Kitab Audio rows in all_audio_cleaned.csv and re-fuse all 4 sources cleanly
df_all = pd.read_csv(ALL_CSV)
df_kitab = df_all[~df_all['sheet_name'].astype(str).str.contains('Lab', na=False)].copy().reset_index(drop=True)

# Preserve original Kitab Audio scores before fusion
if 'kitab_score' not in df_kitab.columns:
    df_kitab['kitab_score'] = df_kitab['sound_score']
else:
    df_kitab['kitab_score'] = df_kitab['kitab_score'].combine_first(df_kitab['sound_score'])

for col in [
    'csi_name', 'csi_squig_url', 'csi_lab_score',
    'atech_name', 'atech_squig_url', 'atech_lab_score',
    'meow_score', 'lab_tonal_score', 'target_rmse_db', 'tuning_sig',
    'sub_bass_db', 'mid_bass_db', 'low_mid_db', 'upper_mid_db', 'sibilance_pk_db', 'treble_air_db',
    'source_count', 'agreement_pct', 'fr_curve_json'
]:
    df_kitab[col] = None

matched_csi = set()
matched_atech = set()

def fuse_fr_objects(c_obj, a_obj):
    if c_obj and a_obj:
        c_curve = np.array(c_obj['fr_curve'])
        a_curve = np.array(a_obj['fr_curve'])
        avg_curve = [round(float(x), 2) for x in (0.5 * c_curve + 0.5 * a_curve)]
        return {
            'fr_curve': avg_curve,
            'lab_tonal_score': round(0.5 * c_obj['lab_tonal_score'] + 0.5 * a_obj['lab_tonal_score'], 2),
            'target_rmse_db': round(0.5 * c_obj['target_rmse_db'] + 0.5 * a_obj['target_rmse_db'], 2),
            'sub_bass_db': round(0.5 * c_obj['sub_bass_db'] + 0.5 * a_obj['sub_bass_db'], 2),
            'mid_bass_db': round(0.5 * c_obj['mid_bass_db'] + 0.5 * a_obj['mid_bass_db'], 2),
            'low_mid_db': round(0.5 * c_obj.get('low_mid_db', 0) + 0.5 * a_obj.get('low_mid_db', 0), 2),
            'upper_mid_db': round(0.5 * c_obj['upper_mid_db'] + 0.5 * a_obj['upper_mid_db'], 2),
            'sibilance_pk_db': round(0.5 * c_obj['sibilance_pk_db'] + 0.5 * a_obj['sibilance_pk_db'], 2),
            'treble_air_db': round(0.5 * c_obj['treble_air_db'] + 0.5 * a_obj['treble_air_db'], 2),
            'tuning_sig': c_obj['tuning_sig'],
            'est_bass': round(0.5 * c_obj['est_bass'] + 0.5 * a_obj['est_bass'], 1),
            'est_lo_mid': round(0.5 * c_obj['est_lo_mid'] + 0.5 * a_obj['est_lo_mid'], 1),
            'est_hi_mid': round(0.5 * c_obj['est_hi_mid'] + 0.5 * a_obj['est_hi_mid'], 1),
            'est_treble': round(0.5 * c_obj['est_treble'] + 0.5 * a_obj['est_treble'], 1),
            'est_voc': round(0.5 * c_obj['est_voc'] + 0.5 * a_obj['est_voc'], 1),
        }
    return c_obj or a_obj

for idx, r in df_kitab.iterrows():
    if r['category_group'] not in ['IEM', 'TWS & OWS', 'Headphone & Headset']:
        df_kitab.at[idx, 'data_source'] = 'Kitab Audio'
        df_kitab.at[idx, 'source_count'] = 1
        continue

    c_hit = match_candidate(r['name'], csi_models)
    a_hit = match_candidate(r['name'], atech_models)
    s_hit = match_candidate(r['name'], sm_list)

    if c_hit:
        matched_csi.add(c_hit['full_name'])
        df_kitab.at[idx, 'csi_name'] = c_hit['full_name']
        df_kitab.at[idx, 'csi_squig_url'] = c_hit['squig_url']
        df_kitab.at[idx, 'csi_lab_score'] = c_hit['lab_tonal_score']
        if pd.isna(r.get('csi_price')) and c_hit['csi_price']:
            df_kitab.at[idx, 'csi_price'] = c_hit['csi_price']
        if (pd.isna(r.get('csi_shop_link')) or not str(r.get('csi_shop_link')).strip()) and c_hit['shop_link']:
            df_kitab.at[idx, 'csi_shop_link'] = c_hit['shop_link']

    if a_hit:
        matched_atech.add(a_hit['full_name'])
        df_kitab.at[idx, 'atech_name'] = a_hit['full_name']
        df_kitab.at[idx, 'atech_squig_url'] = a_hit['squig_url']
        df_kitab.at[idx, 'atech_lab_score'] = a_hit['lab_tonal_score']

    if s_hit:
        if s_hit['meow_10']:
            df_kitab.at[idx, 'meow_score'] = s_hit['meow_10']
        if pd.isna(r.get('old_price_idr')) and s_hit['price_idr_est']:
            df_kitab.at[idx, 'old_price_idr'] = s_hit['price_idr_est']

    fused_lab = fuse_fr_objects(c_hit, a_hit)
    if fused_lab:
        df_kitab.at[idx, 'lab_tonal_score'] = fused_lab['lab_tonal_score']
        df_kitab.at[idx, 'target_rmse_db'] = fused_lab['target_rmse_db']
        df_kitab.at[idx, 'tuning_sig'] = fused_lab['tuning_sig']
        df_kitab.at[idx, 'sub_bass_db'] = fused_lab['sub_bass_db']
        df_kitab.at[idx, 'mid_bass_db'] = fused_lab['mid_bass_db']
        df_kitab.at[idx, 'low_mid_db'] = fused_lab.get('low_mid_db', 0.0)
        df_kitab.at[idx, 'upper_mid_db'] = fused_lab['upper_mid_db']
        df_kitab.at[idx, 'sibilance_pk_db'] = fused_lab['sibilance_pk_db']
        df_kitab.at[idx, 'treble_air_db'] = fused_lab['treble_air_db']
        df_kitab.at[idx, 'fr_curve_json'] = json.dumps(fused_lab['fr_curve'])

        # Fuse Bass..Voc sub-scores: 55% Subjective Reviewer + 45% Lab Objective FR!
        for sub_k, est_k in [('bass', 'est_bass'), ('lo_mid', 'est_lo_mid'), ('hi_mid', 'est_hi_mid'), ('treble', 'est_treble'), ('voc', 'est_voc')]:
            sv = pd.to_numeric(r.get(sub_k), errors='coerce')
            lv = fused_lab.get(est_k)
            if pd.notna(sv) and lv is not None:
                df_kitab.at[idx, sub_k] = round(0.55 * float(sv) + 0.45 * float(lv), 1)
            elif lv is not None:
                df_kitab.at[idx, sub_k] = float(lv)

    srcs = ['Kitab']
    if c_hit: srcs.append('CSI Lab')
    if a_hit: srcs.append('ATech Lab')
    if s_hit and s_hit['meow_10']: srcs.append('Soundmeow')
    df_kitab.at[idx, 'source_count'] = len(srcs)
    if c_hit and a_hit:
        df_kitab.at[idx, 'data_source'] = '3-Source Verified (Kitab + CSI + ATech)'
    elif c_hit:
        df_kitab.at[idx, 'data_source'] = 'Kitab Audio + CSI-Zone Lab'
    elif a_hit:
        df_kitab.at[idx, 'data_source'] = 'Kitab Audio + ATech Lab'
    elif s_hit and s_hit['meow_10']:
        df_kitab.at[idx, 'data_source'] = 'Kitab Audio + Soundmeow Global'
    else:
        df_kitab.at[idx, 'data_source'] = 'Kitab Audio'

# 4. Now add remaining CSI-Zone models (and cross-match them against ATechReviews & Soundmeow!)
tws_keywords = ['tw', 'space travel', 'moca', 'ceramics', 'earfree', 'quietsea', 'mtw200', 'robin']
extra_rows = []

for c in csi_models:
    if c['full_name'] in matched_csi:
        continue
    a_hit = match_candidate(c['full_name'], atech_models)
    s_hit = match_candidate(c['full_name'], sm_list)
    if a_hit:
        matched_atech.add(a_hit['full_name'])
    fused = fuse_fr_objects(c, a_hit)
    is_tws = any(k in c['full_name'].lower() for k in tws_keywords)
    cat_grp = 'TWS & OWS' if is_tws else 'IEM'
    sheet_nm = 'TWS (Multi-Lab)' if is_tws else ('IEM (CSI + ATech Lab)' if a_hit else 'IEM (CSI-Zone Lab)')
    d_src = 'Dual-Lab Verified (CSI + ATech)' if a_hit else 'CSI-Zone Squiglink Lab'
    src_cnt = 1 + (1 if a_hit else 0) + (1 if (s_hit and s_hit['meow_10']) else 0)

    lab_sc = fused['lab_tonal_score']
    tier = 'S (Lab)' if lab_sc >= 8.95 else ('A (Lab)' if lab_sc >= 8.65 else ('B (Lab)' if lab_sc >= 8.30 else 'C (Lab)'))
    t_grp = tier.split()[0] + '-Tier'
    pr = c['csi_price'] or (s_hit['price_idr_est'] if s_hit else np.nan)

    extra_rows.append({
        'category_group': cat_grp, 'sheet_name': sheet_nm, 'name': c['full_name'],
        'highlight': f"Lab Tonal {lab_sc}/10 • {fused['tuning_sig']}",
        'tier': tier, 'tier_group': t_grp, 'price_idr': pr, 'old_price_idr': pr,
        'sound_score': lab_sc, 'kitab_score': np.nan,
        'bass': fused['est_bass'], 'lo_mid': fused['est_lo_mid'], 'hi_mid': fused['est_hi_mid'],
        'treble': fused['est_treble'], 'voc': fused['est_voc'],
        'specs': f"FR: {fused['tuning_sig']} | RMSE: {fused['target_rmse_db']} dB | {src_cnt} Sumber",
        'review': f"Data Lab {'CSI-Zone + ATechReviews' if a_hit else 'CSI-Zone'} Squiglink. Karakter: {fused['tuning_sig']} (Sub-Bass {fused['sub_bass_db']:+.1f} dB, Mid-Bass {fused['mid_bass_db']:+.1f} dB, Pinna {fused['upper_mid_db']:+.1f} dB, Sibilance {fused['sibilance_pk_db']:+.1f} dB).",
        'data_source': d_src, 'source_count': src_cnt,
        'csi_name': c['full_name'], 'csi_price': c['csi_price'], 'csi_shop_link': c['shop_link'],
        'csi_squig_url': c['squig_url'], 'csi_lab_score': c['lab_tonal_score'],
        'atech_name': a_hit['full_name'] if a_hit else None,
        'atech_squig_url': a_hit['squig_url'] if a_hit else None,
        'atech_lab_score': a_hit['lab_tonal_score'] if a_hit else np.nan,
        'meow_score': s_hit['meow_10'] if (s_hit and s_hit['meow_10']) else np.nan,
        'lab_tonal_score': lab_sc, 'target_rmse_db': fused['target_rmse_db'], 'tuning_sig': fused['tuning_sig'],
        'sub_bass_db': fused['sub_bass_db'], 'mid_bass_db': fused['mid_bass_db'], 'low_mid_db': fused.get('low_mid_db', 0.0),
        'upper_mid_db': fused['upper_mid_db'], 'sibilance_pk_db': fused['sibilance_pk_db'], 'treble_air_db': fused['treble_air_db'],
        'fr_curve_json': json.dumps(fused['fr_curve'])
    })

# 5. Add remaining ATechReviews models (and cross-match against Soundmeow!)
for a in atech_models:
    if a['full_name'] in matched_atech:
        continue
    s_hit = match_candidate(a['full_name'], sm_list)
    src_cnt = 1 + (1 if (s_hit and s_hit['meow_10']) else 0)
    d_src = 'ATech Lab + Soundmeow Global' if (s_hit and s_hit['meow_10']) else 'ATechReviews Squiglink Lab'
    lab_sc = a['lab_tonal_score']
    tier = 'S (Lab)' if lab_sc >= 8.95 else ('A (Lab)' if lab_sc >= 8.65 else ('B (Lab)' if lab_sc >= 8.30 else 'C (Lab)'))
    t_grp = tier.split()[0] + '-Tier'
    pr = s_hit['price_idr_est'] if s_hit else np.nan

    extra_rows.append({
        'category_group': 'IEM', 'sheet_name': 'IEM (ATechReviews Lab)', 'name': a['full_name'],
        'highlight': f"ATech Lab {lab_sc}/10 • {a['tuning_sig']}",
        'tier': tier, 'tier_group': t_grp, 'price_idr': pr, 'old_price_idr': pr,
        'sound_score': lab_sc, 'kitab_score': np.nan,
        'bass': a['est_bass'], 'lo_mid': a['est_lo_mid'], 'hi_mid': a['est_hi_mid'],
        'treble': a['est_treble'], 'voc': a['est_voc'],
        'specs': f"FR ATech: {a['tuning_sig']} | RMSE: {a['target_rmse_db']} dB | {src_cnt} Sumber",
        'review': f"Data Lab ATechReviews Squiglink. Karakter: {a['tuning_sig']} (Sub-Bass {a['sub_bass_db']:+.1f} dB, Mid-Bass {a['mid_bass_db']:+.1f} dB, Pinna {a['upper_mid_db']:+.1f} dB, Sibilance {a['sibilance_pk_db']:+.1f} dB).",
        'data_source': d_src, 'source_count': src_cnt,
        'csi_name': None, 'csi_price': np.nan, 'csi_shop_link': '', 'csi_squig_url': '', 'csi_lab_score': np.nan,
        'atech_name': a['full_name'], 'atech_squig_url': a['squig_url'], 'atech_lab_score': lab_sc,
        'meow_score': s_hit['meow_10'] if (s_hit and s_hit['meow_10']) else np.nan,
        'lab_tonal_score': lab_sc, 'target_rmse_db': a['target_rmse_db'], 'tuning_sig': a['tuning_sig'],
        'sub_bass_db': a['sub_bass_db'], 'mid_bass_db': a['mid_bass_db'], 'low_mid_db': a.get('low_mid_db', 0.0),
        'upper_mid_db': a['upper_mid_db'], 'sibilance_pk_db': a['sibilance_pk_db'], 'treble_air_db': a['treble_air_db'],
        'fr_curve_json': json.dumps(a['fr_curve'])
    })

df = pd.concat([df_kitab, pd.DataFrame(extra_rows)], ignore_index=True)

# 6. Compute Multi-Source Consensus Score & Inter-Source Agreement %
for idx, r in df.iterrows():
    s_k = pd.to_numeric(r.get('kitab_score'), errors='coerce')
    s_c = pd.to_numeric(r.get('csi_lab_score'), errors='coerce')
    s_a = pd.to_numeric(r.get('atech_lab_score'), errors='coerce')
    s_m = pd.to_numeric(r.get('meow_score'), errors='coerce')

    vals, weights = [], []
    if pd.notna(s_k): vals.append(float(s_k)); weights.append(0.35)
    if pd.notna(s_c): vals.append(float(s_c)); weights.append(0.25)
    if pd.notna(s_a): vals.append(float(s_a)); weights.append(0.25)
    if pd.notna(s_m): vals.append(float(s_m)); weights.append(0.20)

    if vals:
        cons = round(float(np.average(vals, weights=weights)), 2)
        df.at[idx, 'consensus_score'] = cons
        if len(vals) >= 2:
            spread = float(np.std(vals))
            agree = round(max(65.0, min(99.5, 100.0 - spread * 14.0)), 1)
            df.at[idx, 'agreement_pct'] = agree
        else:
            df.at[idx, 'agreement_pct'] = np.nan
    else:
        df.at[idx, 'consensus_score'] = pd.to_numeric(r.get('sound_score'), errors='coerce')

    # Price resolution
    lp = pd.to_numeric(r.get('live_price_idr'), errors='coerce')
    cp = pd.to_numeric(r.get('csi_price'), errors='coerce')
    op = pd.to_numeric(r.get('old_price_idr'), errors='coerce')
    if pd.notna(lp) and lp > 0:
        rp, psrc = float(lp), 'Live Tokopedia/Shopee/CSI'
    elif pd.notna(cp) and cp > 0:
        rp, psrc = float(cp), 'CSI-Zone Official Price'
    elif pd.notna(op) and op > 0:
        rp = float(op)
        psrc = 'Estimasi Retail Global (USD→IDR)' if 'Lab' in str(r.get('sheet_name')) else 'Harga Spreadsheet'
    else:
        rp, psrc = np.nan, 'Tanpa Harga'
    df.at[idx, 'real_price_idr'] = rp
    df.at[idx, 'price_idr'] = rp
    df.at[idx, 'price_source'] = psrc
    if pd.notna(rp) and pd.notna(op) and op > 0 and rp != op:
        df.at[idx, 'price_diff_idr'] = round(rp - op, 0)
        df.at[idx, 'price_diff_pct'] = round(((rp - op) / op) * 100.0, 1)
    else:
        df.at[idx, 'price_diff_idr'] = 0.0 if (pd.notna(rp) and pd.notna(op)) else np.nan
        df.at[idx, 'price_diff_pct'] = 0.0 if (pd.notna(rp) and pd.notna(op)) else np.nan

bins = [0, 300_000, 1_000_000, 3_000_000, 7_000_000, 1_000_000_000]
labels = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)']
df['price_bracket'] = pd.cut(df['real_price_idr'], bins=bins, labels=labels, right=True).astype(object).fillna('Tanpa Harga')

# Re-compute Value Residuals using Multi-Source Consensus Score vs log10(real_price_idr)
df['predicted_score'] = np.nan
df['value_residual'] = np.nan
for cat_name, grp in df.groupby('category_group'):
    base = grp.dropna(subset=['real_price_idr', 'kitab_score'])
    base = base[base['real_price_idr'] > 0]
    if len(base) >= 10:
        slope, intercept, _, _, _ = stats.linregress(np.log10(base['real_price_idr']), base['kitab_score'])
        valid_all = grp.dropna(subset=['real_price_idr', 'consensus_score'])
        valid_all = valid_all[valid_all['real_price_idr'] > 0]
        pred = (intercept + slope * np.log10(valid_all['real_price_idr'])).round(2)
        resid = (valid_all['consensus_score'] - pred).round(2)
        df.loc[valid_all.index, 'predicted_score'] = pred.astype(float)
        df.loc[valid_all.index, 'value_residual'] = resid.astype(float)

# 7. Re-compute 7-Genre Psychoacoustic Scores using FUSED sub-scores + Multi-Lab FR + Consensus
GENRE_LABELS = {
    'genre_pop': 'Pop / Top 40 / Modern',
    'genre_rock': 'Rock / Metal / Alternative',
    'genre_edm': 'EDM / Hip-Hop / R&B (Bass)',
    'genre_jpop': 'J-Pop / K-Pop / Anisong',
    'genre_acoustic': 'Acoustic / Ballad / Vocal',
    'genre_classical': 'Jazz / Classical / Orchestra',
    'genre_gaming': 'Competitive Gaming (FPS)'
}

for idx, r in df.iterrows():
    if r['category_group'] not in ['IEM', 'TWS & OWS', 'Headphone & Headset']:
        continue
    cons = float(r['consensus_score']) if pd.notna(r.get('consensus_score')) else 7.0
    bass = float(r['bass']) if pd.notna(r.get('bass')) else cons
    lomid = float(r['lo_mid']) if pd.notna(r.get('lo_mid')) else cons
    himid = float(r['hi_mid']) if pd.notna(r.get('hi_mid')) else cons
    treble = float(r['treble']) if pd.notna(r.get('treble')) else cons
    voc = float(r['voc']) if pd.notna(r.get('voc')) else cons
    lab = float(r['lab_tonal_score']) if pd.notna(r.get('lab_tonal_score')) else cons

    sb_db = float(r['sub_bass_db']) if pd.notna(r.get('sub_bass_db')) else 6.8
    mb_db = float(r['mid_bass_db']) if pd.notna(r.get('mid_bass_db')) else 2.2
    um_db = float(r['upper_mid_db']) if pd.notna(r.get('upper_mid_db')) else 6.8
    sib_db = float(r['sibilance_pk_db']) if pd.notna(r.get('sibilance_pk_db')) else 4.5
    air_db = float(r['treble_air_db']) if pd.notna(r.get('treble_air_db')) else 0.0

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
        'genre_gaming': round(min(9.9, 0.30 * himid + 0.25 * treble + 0.25 * cons + 0.20 * lab + clean_sep), 2)
    }
    for k, v in g_map.items():
        df.at[idx, k] = v
    top2 = sorted(g_map.items(), key=lambda x: x[1], reverse=True)[:2]
    df.at[idx, 'best_genres'] = ' • '.join([GENRE_LABELS[k].split(' / ')[0] for k, _ in top2])

df.to_csv(ALL_CSV, index=False)
print('=== MULTI-SOURCE FUSION SUMMARY ===')
print(f'Total Products: {len(df)} | IEMs: {len(df[df["category_group"]=="IEM"])}')
print(df[df['category_group']=='IEM']['data_source'].value_counts().to_string())
print('Multi-source validated products (source_count >= 2):', int((df['source_count'] >= 2).sum()))
