import json
import os
import re
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX_PATH = os.path.join(BASE_DIR, 'data', 'iem_spreadsheet.xlsx')

CATEGORY_GROUP_MAP = {
    'IEM': 'IEM',
    'TWS': 'TWS & OWS',
    'TWS NO KARET': 'TWS & OWS',
    'OWS': 'TWS & OWS',
    'W. Headphone': 'Headphone & Headset',
    'Headphone': 'Headphone & Headset',
    'Headset Normies': 'Headphone & Headset',
    'Gaming': 'Headphone & Headset',
    'Speaker 2 unit': 'Speaker & Soundbar',
    'Blutut Speaker': 'Speaker & Soundbar',
    'Soundbar': 'Speaker & Soundbar',
    'Dongle DAC': 'DAC, Amp & DAP',
    'Blutut DAC': 'DAC, Amp & DAP',
    'Desktop DAC': 'DAC, Amp & DAP',
    'Headphone Amp': 'DAC, Amp & DAP',
    'DAP': 'DAC, Amp & DAP',
    'Soundcard': 'DAC, Amp & DAP',
    'Mic': 'Mic & Aksesoris',
    'Clip On Wireless': 'Mic & Aksesoris',
    'Eartips': 'Mic & Aksesoris',
    'Kabel': 'Mic & Aksesoris',
    'Charger': 'Mic & Aksesoris',
}

def parse_price(val):
    if pd.isna(val):
        return np.nan
    s = str(val).strip()
    if not s or s in ['-', '???']:
        return np.nan
    # Check first line or full string for numbers >= 10,000
    for line in s.split('\n'):
        # Remove common text like (diskon), Link 2, etc., look for digit sequences with , or .
        matches = re.findall(r'\d[\d,\.]*', line)
        for m in matches:
            cleaned = m.replace(',', '').replace('.', '')
            if cleaned.isdigit():
                v = float(cleaned)
                if 10_000 <= v <= 500_000_000:
                    return v
    return np.nan

def parse_name_notes(val):
    if pd.isna(val):
        return '', ''
    lines = [l.strip() for l in str(val).split('\n') if l.strip()]
    if not lines:
        return '', ''
    return lines[0], ' | '.join(lines[1:]) if len(lines) > 1 else ''

def clean_tier(val):
    if pd.isna(val):
        return '-'
    s = re.sub(r'\s+', '', str(val).strip().upper())
    return s if s and s not in ['NAN', 'NONE'] else '-'

def simplify_tier(t):
    if not t or t == '-':
        return 'Unknown'
    if t.startswith('S'):
        return 'S-Tier'
    if t.startswith('A'):
        return 'A-Tier'
    if t.startswith('B'):
        return 'B-Tier'
    if t.startswith('C'):
        return 'C-Tier'
    return 'D/E-Tier'

def find_header_row(df_raw, sheet_name):
    if sheet_name == 'IEM':
        return 1, 2  # special 2-row header
    keywords = ['tws', 'headphone', 'speaker', 'microphone', 'dac', 'dap', 'soundcard', 'eartips', 'kabel', 'name', 'rank', 'tier', 'value']
    for r in range(min(5, len(df_raw))):
        row_str = ' '.join([str(x).lower() for x in df_raw.iloc[r].values if pd.notna(x)])
        hits = sum(1 for k in keywords if k in row_str)
        if hits >= 2:
            return r, r + 1
    return 0, 1

def pick_col(cols, candidates, exclude=()):
    cols_lower = {c: str(c).lower().replace('\n', ' ').strip() for c in cols}
    # First pass: exact match
    for cand in candidates:
        for orig, low in cols_lower.items():
            if any(ex in low for ex in exclude):
                continue
            if low == cand:
                return orig
    # Second pass: substring match
    for cand in candidates:
        for orig, low in cols_lower.items():
            if any(ex in low for ex in exclude):
                continue
            if cand in low:
                return orig
    return None

xl = pd.ExcelFile(XLSX_PATH)
all_records = []

for sheet in xl.sheet_names:
    if sheet == 'BACA INI DULU WOI':
        continue
    df_raw = pd.read_excel(xl, sheet_name=sheet, header=None)
    if len(df_raw) < 2:
        continue

    if sheet == 'IEM':
        # Use already-cleaned IEM CSV for 100% consistency
        iem_df = pd.read_csv(os.path.join(BASE_DIR, 'data', 'iem_cleaned.csv'))
        for _, r in iem_df.iterrows():
            all_records.append({
                'category_group': 'IEM',
                'sheet_name': 'IEM',
                'name': r['IEM_Name'],
                'highlight': r['IEM_Highlight'] if pd.notna(r['IEM_Highlight']) else '',
                'tier': r['Value_Tier'] if pd.notna(r['Value_Tier']) else '-',
                'tier_group': r['Value_Group'] if pd.notna(r['Value_Group']) else 'Unknown',
                'price_idr': float(r['Price_IDR']) if pd.notna(r['Price_IDR']) else None,
                'sound_score': round(float(r['Total_Sound']), 2) if pd.notna(r['Total_Sound']) else None,
                'bass': float(r['Bass']) if pd.notna(r['Bass']) else None,
                'lo_mid': float(r['Lo_Mid']) if pd.notna(r['Lo_Mid']) else None,
                'hi_mid': float(r['Hi_Mid']) if pd.notna(r['Hi_Mid']) else None,
                'treble': float(r['Treble']) if pd.notna(r['Treble']) else None,
                'voc': float(r['Voc']) if pd.notna(r['Voc']) else None,
                'specs': f"{r['Driver_Category']} | {r['Driver_Clean']}",
                'review': str(r['Review'])[:400] if pd.notna(r['Review']) else ''
            })
        continue

    hdr_idx, data_start = find_header_row(df_raw, sheet)
    headers = []
    for i, val in enumerate(df_raw.iloc[hdr_idx].values):
        h = str(val).replace('\n', ' ').strip() if pd.notna(val) else f'col_{i}'
        if h in headers:
            h = f'{h}_{i}'
        headers.append(h)

    df = df_raw.iloc[data_start:].copy()
    df.columns = headers
    df = df.dropna(how='all').reset_index(drop=True)

    name_col = pick_col(headers, ['speaker', 'headphone amp', 'headphone', 'microphone', 'tws', 'dac', 'dap', 'soundcard', 'eartips', 'kabel', 'name'], exclude=('headphone out',))
    tier_col = pick_col(headers, ['value 4 money', 'value money', 'value rank', 'value', 'tier', 'rank'])
    price_col = pick_col(headers, ['price link', 'price +', 'link + price', 'link and price', 'harga', 'price tokped', 'link shopee', 'price'], exclude=('sound 4 the price',))
    shopee_col = pick_col(headers, ['shopee'])
    score_col = pick_col(headers, ['overall sound', 'total sound', 'sound rate subjective'])
    review_col = pick_col(headers, ['fitur dan review', 'review', 'sound description', 'karakter', 'notes'])

    # Audio dimension columns
    bass_col = pick_col(headers, ['bass'])
    lomid_col = pick_col(headers, ['lo mid', 'low mid'])
    himid_col = pick_col(headers, ['hi mid', 'high mid'])
    treble_col = pick_col(headers, ['treble'])
    voc_col = pick_col(headers, ['voc'])

    # Spec columns
    spec_candidates = ['driver', 'bluetooth codec', 'anc', 'type', 'chip', 'connection', 'input', 'output', 'bahan', 'battery']
    spec_cols = []
    for sc in spec_candidates:
        c = pick_col(headers, [sc])
        if c and c not in spec_cols and c != name_col and c != review_col:
            spec_cols.append(c)

    for _, r in df.iterrows():
        raw_name = r[name_col] if name_col else None
        name, highlight = parse_name_notes(raw_name)
        if not name or name.lower() in ['nan', 'none']:
            continue

        tier = clean_tier(r[tier_col]) if tier_col else '-'
        price = parse_price(r[price_col]) if price_col else np.nan
        if pd.isna(price) and shopee_col:
            price = parse_price(r[shopee_col])

        bass = pd.to_numeric(r[bass_col], errors='coerce') if bass_col else np.nan
        lomid = pd.to_numeric(r[lomid_col], errors='coerce') if lomid_col else np.nan
        himid = pd.to_numeric(r[himid_col], errors='coerce') if himid_col else np.nan
        treble = pd.to_numeric(r[treble_col], errors='coerce') if treble_col else np.nan
        voc = pd.to_numeric(r[voc_col], errors='coerce') if voc_col else np.nan

        score = pd.to_numeric(r[score_col], errors='coerce') if score_col else np.nan
        if pd.isna(score):
            dim_vals = [x for x in [bass, lomid, himid, treble, voc] if pd.notna(x) and 0 < x <= 10]
            if len(dim_vals) >= 3:
                score = float(np.mean(dim_vals))

        specs_parts = []
        for sc in spec_cols[:3]:
            v = r[sc]
            if pd.notna(v) and str(v).strip() not in ['-', '']:
                specs_parts.append(f"{sc}: {str(v).replace(chr(10), ' ').strip()}")
        specs = ' | '.join(specs_parts)[:140]

        review = str(r[review_col]).replace('\n', ' ').strip()[:400] if (review_col and pd.notna(r[review_col])) else ''

        all_records.append({
            'category_group': CATEGORY_GROUP_MAP.get(sheet, 'Lainnya'),
            'sheet_name': sheet,
            'name': name,
            'highlight': highlight,
            'tier': tier,
            'tier_group': simplify_tier(tier),
            'price_idr': float(price) if pd.notna(price) else None,
            'sound_score': round(float(score), 2) if pd.notna(score) and 0 < score <= 10.5 else None,
            'bass': float(bass) if pd.notna(bass) and 0 < bass <= 10 else None,
            'lo_mid': float(lomid) if pd.notna(lomid) and 0 < lomid <= 10 else None,
            'hi_mid': float(himid) if pd.notna(himid) and 0 < himid <= 10 else None,
            'treble': float(treble) if pd.notna(treble) and 0 < treble <= 10 else None,
            'voc': float(voc) if pd.notna(voc) and 0 < voc <= 10 else None,
            'specs': specs,
            'review': review
        })

out_df = pd.DataFrame(all_records)
bins = [0, 300_000, 1_000_000, 3_000_000, 7_000_000, 1_000_000_000]
labels = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)']
out_df['price_bracket'] = pd.cut(out_df['price_idr'], bins=bins, labels=labels, right=True).astype(object).fillna('Tanpa Harga')

# Per-category log-linear regression for Value Residual (Giant Killer metric)
from scipy import stats
out_df['predicted_score'] = np.nan
out_df['value_residual'] = np.nan
cat_reg_stats = {}

for cat_name, grp in out_df.groupby('category_group'):
    valid = grp.dropna(subset=['price_idr', 'sound_score'])
    valid = valid[valid['price_idr'] > 0]
    if len(valid) >= 10:
        log_p = np.log10(valid['price_idr'])
        slope, intercept, r_val, p_val, _ = stats.linregress(log_p, valid['sound_score'])
        rho, rho_p = stats.spearmanr(valid['price_idr'], valid['sound_score'])
        pred = intercept + slope * log_p
        resid = valid['sound_score'] - pred
        out_df.loc[valid.index, 'predicted_score'] = pred.round(2)
        out_df.loc[valid.index, 'value_residual'] = resid.round(2)
        cat_reg_stats[cat_name] = {
            'n': int(len(valid)),
            'slope_per_10x': round(float(slope), 3),
            'r_squared': round(float(r_val**2), 3),
            'spearman_rho': round(float(rho), 3),
            'p_value': float(p_val)
        }

out_df.to_csv(os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv'), index=False)

cat_summary = out_df.groupby('category_group').agg(
    count=('name', 'count'),
    priced=('price_idr', lambda s: int(s.notna().sum())),
    median_price=('price_idr', 'median'),
    mean_score=('sound_score', 'mean')
).round(2).reset_index()

with open(os.path.join(BASE_DIR, 'data', 'all_audio_summary.json'), 'w', encoding='utf-8') as f:
    json.dump({'categories': cat_summary.to_dict('records'), 'regressions': cat_reg_stats}, f, indent=2)

print('=== ALL CATEGORIES SUMMARY ===')
print(cat_summary.to_string(index=False))
print('\n=== PER-CATEGORY REGRESSION (Value Residual Model) ===')
for k, v in cat_reg_stats.items():
    print(f'  {k:22s}: N={v["n"]:3d} | rho={v["spearman_rho"]:.3f} | R2={v["r_squared"]:.3f} | +{v["slope_per_10x"]:.2f} pts/10x price')
print(f'\nTotal products parsed: {len(out_df)} across {out_df["sheet_name"].nunique()} sheets')
