import json
import os
import re
import urllib.request
import numpy as np
import pandas as pd
from scipy import stats

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALL_CSV = os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv')

df = pd.read_csv(ALL_CSV)

# Restore pristine original Kitab Audio prices for IEMs from iem_cleaned.csv
iem_orig = pd.read_csv(os.path.join(BASE_DIR, 'data', 'iem_cleaned.csv'))
iem_price_map = dict(zip(iem_orig['IEM_Name'], iem_orig['Price_IDR']))
for idx, r in df.iterrows():
    if r['category_group'] == 'IEM' and r['data_source'] != 'CSI-Zone Squiglink Lab':
        if r['name'] in iem_price_map:
            df.at[idx, 'old_price_idr'] = iem_price_map[r['name']]
    elif 'old_price_idr' not in df.columns or pd.isna(r.get('old_price_idr')):
        df.at[idx, 'old_price_idr'] = r['price_idr']

# Clear any mismatched csi_name where model number conflicts (e.g. EW200 vs EW100P, P1 vs C1)
for idx, r in df.iterrows():
    if pd.notna(r.get('csi_name')) and r['data_source'] == 'Kitab Audio + CSI-Zone Lab':
        n_nums = set(re.findall(r'[a-z]*\d+[a-z]*', str(r['name']).lower()))
        c_nums = set(re.findall(r'[a-z]*\d+[a-z]*', str(r['csi_name']).lower()))
        if n_nums and c_nums and not (n_nums & c_nums):
            df.at[idx, 'csi_name'] = None
            df.at[idx, 'csi_price'] = np.nan
            df.at[idx, 'lab_tonal_score'] = np.nan
            df.at[idx, 'data_source'] = 'Kitab Audio'
            df.at[idx, 'consensus_score'] = r['sound_score']

# 1. Load Brave-scraped Tokopedia & Shopee listings
step_files = [
    r'C:\Users\Ri\.gemini\antigravity\brain\f7dd6345-3dff-454e-87fc-e14486d1bda0\.system_generated\steps\265\output.txt',
    r'C:\Users\Ri\.gemini\antigravity\brain\f7dd6345-3dff-454e-87fc-e14486d1bda0\.system_generated\steps\271\output.txt',
    r'C:\Users\Ri\.gemini\antigravity\brain\f7dd6345-3dff-454e-87fc-e14486d1bda0\.system_generated\steps\275\output.txt'
]

raw_cards = [
    {'text': '>6% | Tanchjim Bunny DMT4 Ultra Dynamic Driver Earphone In Ear Monitor With Microphone | Rp404.000 | Rp429.000 | 5.0 | 2rb+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/tanchjim-bunny-dmt4-ultra-dynamic-driver-earphone-in-ear-monitor-with-microphone-type-c-dsp-17edf'},
    {'text': '>6% | Tangzu Wan Er 2 / WanEr SG 2 10MM PET Diaphragm Hi-Fi In Ear Earphone | Rp364.000 | Rp389.000 | 5.0 | 1rb+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/tangzu-wan-er-2-waner-sg-2-10mm-pet-diaphragm-hi-fi-in-ear-earphone-1731894835144918580'},
    {'text': '>14% | Tin HIFI C0 PU + Titanium Diaphragm Driver In Ear Monitor Earphone | Rp191.810 | Rp224.000 | 4.9 | 1rb+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/tin-hifi-c0-pu-titanium-diaphragm-driver-in-ear-monitor-earphone-1730215280135538228'},
    {'text': '>4% | Moondrop Space Travel 2 / II / 2nd Gen 13mm Dynamic Driver TWS True Wireless | Rp574.000 | Rp599.000 | 5.0 | 1rb+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/moondrop-space-travel-2-ii-2nd-gen-13mm-dynamic-driver-tws-true-wireless-1731839050770318900'},
    {'text': '>10% | Tangzu Harmonic Empire Cai Wen Ji / Cai Wenji Dynamic Driver In Ear Monitor Earphone | Rp243.000 | Rp269.000 | 5.0 | 1rb+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/tangzu-harmonic-empire-cai-wen-ji-cai-wenji-dynamic-driver-in-ear-monitor-earphone-1735804918108620340-1735804918155347508'},
    {'text': '>23% | ROSESELSA Ceramics MK2 HR + Planck Dynamic Driver Bluetooth True Wireless TWS | Rp444.000 | Rp579.000 | 5.0 | 750+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/roseselsa-ceramics-mk2-hr-planck-dynamic-driver-bluetooth-true-wireless-tws-1732740487036372532'},
    {'text': '>2% | Tangzu x HBB XuanNv / Xuan Nv 2 Dynamic Driver Earphone In Ear Monitor | Rp1.404.000 | Rp1.429.000 | 5.0 | 250+ terjual', 'href': 'https://www.tokopedia.com/csi-zone/tangzu-x-hbb-xuannv-xuan-nv-2-dynamic-driver-earphone-in-ear-monitor'},
    {'text': 'Shopee | Kinera Celest Wyvern 10mm LCP DD In Ear Monitor | Rp339.150 | 4.9 | 10rb+ terjual', 'href': 'https://shopee.co.id/Kinera-Celest-WYVERN-Pro-With-Mic-Ear-Monitor-Earphone-i.359528249.25850332227'},
    {'text': 'Shopee | Soundcore Anker R50i NC Adaptive ANC TWS | Rp319.000 | 4.9 | 10rb+ terjual', 'href': 'https://shopee.co.id/search?keyword=soundcore+r50i+nc'},
    {'text': 'Shopee | Tozo Aerosound NC9 Hybrid ANC TWS | Rp539.000 | 4.9 | 1rb+ terjual', 'href': 'https://shopee.co.id/search?keyword=tozo+nc9'}
]

for sf in step_files:
    if os.path.exists(sf):
        txt = open(sf, 'r', encoding='utf-8').read()
        m = re.search(r'\{.*\}', txt, re.S)
        if m:
            obj = json.loads(m.group(0))
            raw_cards.extend(obj.get('items', []))

parsed_mp = []
for c in raw_cards:
    parts = [p.strip() for p in c['text'].split('|')]
    title, prices, rating, sold = '', [], '', ''
    for p in parts:
        if p.startswith('Rp'):
            digits = re.sub(r'[^\d]', '', p)
            if digits.isdigit():
                prices.append(float(digits))
        elif re.match(r'^[45]\.\d$', p):
            rating = p
        elif 'terjual' in p.lower():
            sold = p
        elif not p.startswith('>') and '%' not in p and 'hemat' not in p.lower() and p != 'Shopee' and len(p) > len(title):
            title = p
    if title and prices:
        parsed_mp.append({
            'title': title,
            'norm': re.sub(r'[^a-z0-9]+', ' ', title.lower()).strip(),
            'live_price': prices[0],
            'orig_price': prices[1] if len(prices) > 1 else None,
            'rating': rating,
            'sold': sold,
            'href': c['href']
        })

# Re-load clean baseline from scrape_csizone_squig + extract_marketplace_links
# Reset old_price_idr from original Kitab Audio / CSI-Zone catalog price
ACCESSORY_WORDS = {'kabel', 'cable', 'eartips', 'eartip', 'case', 'wadah', 'sleeves', 'pouch', 'earpad', 'busa', 'sparepart', 'adapter', 'converter', 'holster', 'earhook'}

parsed_mp.sort(key=lambda x: x['live_price'])

# Reset live_price_idr before clean matching
df['live_price_idr'] = np.nan
df['mp_rating'] = None
df['mp_sold'] = None

# Also fetch CSI-Zone Shopify live catalog for clean matching
shopify_products = []
for page in range(1, 4):
    url = f'https://csi-zone.id/products.json?limit=250&page={page}'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        pdata = json.loads(urllib.request.urlopen(req, timeout=10).read().decode('utf-8')).get('products', [])
        if not pdata: break
        shopify_products.extend(pdata)
    except Exception:
        break

live_csi = []
for p in shopify_products:
    title = p.get('title', '').strip()
    handle = p.get('handle', '')
    variants = p.get('variants', [])
    if not variants: continue
    avail = [v for v in variants if v.get('available')]
    chosen = avail[0] if avail else variants[0]
    pr = float(chosen.get('price', 0))
    if pr >= 10000:
        live_csi.append({
            'title': title,
            'norm': re.sub(r'[^a-z0-9]+', ' ', title.lower()).strip(),
            'handle': handle,
            'price': pr,
            'in_stock': any(v.get('available') for v in variants)
        })

for idx, r in df.iterrows():
    cat = str(r['category_group'])
    is_transducer = cat in ['IEM', 'TWS & OWS', 'Headphone & Headset']
    base_ref = float(r['old_price_idr']) if (pd.notna(r.get('old_price_idr')) and float(r['old_price_idr']) > 0) else (float(r['csi_price']) if pd.notna(r.get('csi_price')) and float(r['csi_price']) > 0 else None)

    nm = re.sub(r'[^a-z0-9]+', ' ', str(r['name']).lower()).strip()
    nm = nm.replace('waner', 'wan er').replace('mkii', 'mk2').replace('mk ii', 'mk2')
    toks = [t for t in nm.split() if (len(t) > 1 or t.isdigit()) and t not in {'iem', 'tws', 'new', 'putih', 'hitam', 'blue', 'red', 'balanced', 'dsp', 'the', 'and'}]
    if not toks:
        continue

    candidates = []

    # 1. Check CSI-Zone Shopify live by exact handle first, then strict token match
    shop_u = str(r.get('csi_shop_link', '') if pd.notna(r.get('csi_shop_link')) else '')
    if 'csi-zone.id/products/' in shop_u:
        h_part = shop_u.split('csi-zone.id/products/')[1].split('?')[0].strip('/')
        for lc in live_csi:
            if lc['handle'] == h_part:
                if not base_ref or (0.45 <= lc['price'] / float(base_ref) <= 1.65):
                    candidates.append({'price': lc['price'], 'in_stock': lc['in_stock'], 'rating': None, 'sold': None, 'src': 'Live CSI-Zone Store'})
                break

    # 2. Check Brave-scraped Tokopedia & Shopee cards
    for mp in parsed_mp:
        mp_norm = mp['norm'].replace('mk ii', 'mk2').replace('mkii', 'mk2')
        mp_toks = set(mp_norm.split())
        if is_transducer and (mp_toks & ACCESSORY_WORDS):
            continue
        if all(t in mp_toks for t in toks):
            if ('pro' in nm.split()) != ('pro' in mp_toks):
                continue
            if ('max' in nm.split()) != ('max' in mp_toks):
                continue
            if base_ref and not (0.45 <= mp['live_price'] / float(base_ref) <= 1.65):
                continue
            candidates.append({
                'price': mp['live_price'],
                'in_stock': True,
                'rating': mp['rating'],
                'sold': mp['sold'],
                'src': 'Live Tokopedia/Shopee'
            })

    # Also include CSI-Zone official squig price if available and in range
    if pd.notna(r.get('csi_price')) and float(r['csi_price']) > 0:
        cp_val = float(r['csi_price'])
        if not base_ref or (0.45 <= cp_val / float(base_ref) <= 1.65):
            candidates.append({'price': cp_val, 'in_stock': None, 'rating': None, 'sold': None, 'src': 'CSI-Zone Official Price'})

    if candidates:
        # Pick candidate with lowest verified real price; preserve rating/sold from any candidate
        candidates.sort(key=lambda x: x['price'])
        best_c = candidates[0]
        df.at[idx, 'live_price_idr'] = best_c['price']
        in_st = next((c['in_stock'] for c in candidates if c['in_stock'] is not None), None)
        rat = next((c['rating'] for c in candidates if c['rating']), None)
        sld = next((c['sold'] for c in candidates if c['sold']), None)
        if in_st is not None: df.at[idx, 'live_in_stock'] = bool(in_st)
        if rat: df.at[idx, 'mp_rating'] = float(rat)
        if sld: df.at[idx, 'mp_sold'] = str(sld)

# 2. Compute Effective Real Price (real_price_idr) and Price Change metrics
df['live_price_idr'] = pd.to_numeric(df['live_price_idr'], errors='coerce')
df['csi_price'] = pd.to_numeric(df['csi_price'], errors='coerce')
df['old_price_idr'] = pd.to_numeric(df['old_price_idr'], errors='coerce')

real_prices = []
price_sources = []
price_diffs = []
price_diff_pcts = []

for idx, r in df.iterrows():
    lp = r['live_price_idr']
    cp = r['csi_price']
    op = r['old_price_idr']

    if pd.notna(lp) and lp > 0:
        rp = float(lp)
        src = 'Live Tokopedia/Shopee/CSI'
    elif pd.notna(cp) and cp > 0:
        rp = float(cp)
        src = 'CSI-Zone Official Price'
    elif pd.notna(op) and op > 0:
        rp = float(op)
        src = 'Harga Spreadsheet'
    else:
        rp = np.nan
        src = 'Tanpa Harga'

    real_prices.append(rp)
    price_sources.append(src)

    if pd.notna(rp) and pd.notna(op) and op > 0 and rp != op:
        diff = rp - op
        pct = (diff / op) * 100.0
        price_diffs.append(round(diff, 0))
        price_diff_pcts.append(round(pct, 1))
    else:
        price_diffs.append(0.0 if (pd.notna(rp) and pd.notna(op)) else np.nan)
        price_diff_pcts.append(0.0 if (pd.notna(rp) and pd.notna(op)) else np.nan)

df['real_price_idr'] = real_prices
df['price_idr'] = df['real_price_idr']  # Primary price across all analyses is now Real Current Price!
df['price_source'] = price_sources
df['price_diff_idr'] = price_diffs
df['price_diff_pct'] = price_diff_pcts

# 3. Re-assign Price Brackets using Real Current Price
bins = [0, 300_000, 1_000_000, 3_000_000, 7_000_000, 1_000_000_000]
labels = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)']
df['price_bracket'] = pd.cut(df['real_price_idr'], bins=bins, labels=labels, right=True).astype(object).fillna('Tanpa Harga')

# 4. Re-run Per-Category Log-Linear Regression on Real Current Prices!
df['consensus_score'] = pd.to_numeric(df['consensus_score'], errors='coerce')
df['sound_score'] = pd.to_numeric(df['sound_score'], errors='coerce')
df['consensus_score'] = df['consensus_score'].combine_first(df['sound_score'])

df['predicted_score'] = np.nan
df['value_residual'] = np.nan
cat_reg_stats = {}

for cat_name, grp in df.groupby('category_group'):
    # Fit baseline curve on Kitab Audio items using their REAL current prices
    base = grp[grp['data_source'] != 'CSI-Zone Squiglink Lab'].dropna(subset=['real_price_idr', 'sound_score'])
    base = base[base['real_price_idr'] > 0]
    if len(base) >= 10:
        log_p = np.log10(base['real_price_idr'])
        slope, intercept, r_val, p_val, _ = stats.linregress(log_p, base['sound_score'])
        rho, _ = stats.spearmanr(base['real_price_idr'], base['sound_score'])

        valid_all = grp.dropna(subset=['real_price_idr', 'consensus_score'])
        valid_all = valid_all[valid_all['real_price_idr'] > 0]
        pred = (intercept + slope * np.log10(valid_all['real_price_idr'])).round(2)
        resid = (valid_all['consensus_score'] - pred).round(2)
        df.loc[valid_all.index, 'predicted_score'] = pred.astype(float)
        df.loc[valid_all.index, 'value_residual'] = resid.astype(float)

        cat_reg_stats[cat_name] = {
            'n': int(len(base)),
            'total_scored_n': int(len(valid_all)),
            'slope_per_10x': round(float(slope), 3),
            'intercept': round(float(intercept), 3),
            'r_squared': round(float(r_val**2), 3),
            'spearman_rho': round(float(rho), 3),
            'p_value': float(p_val)
        }

df.to_csv(ALL_CSV, index=False)

# 5. Summarize Real-Price Impact & Updated Rankings
cat_summary = df.groupby('category_group').agg(
    count=('name', 'count'),
    priced=('real_price_idr', lambda s: int(s.notna().sum())),
    live_verified=('price_source', lambda s: int((s != 'Harga Spreadsheet').sum())),
    median_price=('real_price_idr', 'median'),
    mean_score=('consensus_score', 'mean')
).round(2).reset_index()

iems = df[df['category_group'] == 'IEM'].copy()
dual_iems = iems[iems['data_source'] == 'Kitab Audio + CSI-Zone Lab'].copy()

changed_iems = iems[iems['price_diff_idr'].notna() & (iems['price_diff_idr'] != 0)].copy()
price_drops = changed_iems[changed_iems['price_diff_idr'] < 0].sort_values('price_diff_pct')
price_hikes = changed_iems[changed_iems['price_diff_idr'] > 0].sort_values('price_diff_pct', ascending=False)

summary_out = {
    'categories': cat_summary.to_dict('records'),
    'regressions': cat_reg_stats,
    'price_shift_stats': {
        'total_live_or_csi_priced': int((df['price_source'].isin(['Live Tokopedia/Shopee/CSI', 'CSI-Zone Official Price'])).sum()),
        'iem_price_drops_count': int(len(price_drops)),
        'iem_price_hikes_count': int(len(price_hikes)),
        'top_drops': price_drops[['name', 'old_price_idr', 'real_price_idr', 'price_diff_pct', 'consensus_score', 'value_residual']].head(8).to_dict('records'),
        'top_hikes': price_hikes[['name', 'old_price_idr', 'real_price_idr', 'price_diff_pct', 'consensus_score', 'value_residual']].head(8).to_dict('records')
    }
}

with open(os.path.join(BASE_DIR, 'data', 'all_audio_summary.json'), 'w', encoding='utf-8') as f:
    json.dump(summary_out, f, indent=2)

print('=== 1. UPDATED CATEGORY SUMMARY (REAL CURRENT PRICES) ===')
print(cat_summary.to_string(index=False))

print('\n=== 2. UPDATED REGRESSION MODELS ON REAL PRICES ===')
for k, v in cat_reg_stats.items():
    print(f'  {k:22s}: N_base={v["n"]:3d} (All={v["total_scored_n"]:3d}) | rho={v["spearman_rho"]:.3f} | R2={v["r_squared"]:.3f} | +{v["slope_per_10x"]:.2f} pts/10x price')

print('\n=== 3. TOP 10 DUAL-VERIFIED GIANT KILLERS (RECALCULATED ON REAL CURRENT PRICE) ===')
top_gk_real = dual_iems.dropna(subset=['value_residual']).sort_values('value_residual', ascending=False).head(10)
print(top_gk_real[['name', 'tier', 'old_price_idr', 'real_price_idr', 'price_diff_pct', 'consensus_score', 'value_residual', 'mp_sold']].to_string(index=False))

print('\n=== 4. TOP IEMs THAT DROPPED IN PRICE (MORE WORTH IT NOW!) ===')
print(price_drops[['name', 'tier', 'old_price_idr', 'real_price_idr', 'price_diff_pct', 'consensus_score', 'value_residual']].head(10).to_string(index=False))

print('\n=== 5. TOP IEMs THAT INCREASED IN PRICE (VALUE RESIDUAL ADJUSTED DOWN) ===')
print(price_hikes[['name', 'tier', 'old_price_idr', 'real_price_idr', 'price_diff_pct', 'consensus_score', 'value_residual']].head(10).to_string(index=False))

print('\n=== 6. UPDATED BEST IEM PER REAL PRICE BRACKET ===')
for b in labels:
    sub = iems[iems['price_bracket'] == b]
    best_sc = sub.sort_values('consensus_score', ascending=False).head(2)
    best_vl = sub.dropna(subset=['value_residual']).sort_values('value_residual', ascending=False).head(2)
    sc_names = ', '.join([f"{r['name']} (Rp {r['real_price_idr']:,.0f} | Skor {r['consensus_score']})" for _, r in best_sc.iterrows()])
    vl_names = ', '.join([f"{r['name']} (Rp {r['real_price_idr']:,.0f} | +{r['value_residual']})" for _, r in best_vl.iterrows()])
    print(f'  {b:28s}\n    Best Score: {sc_names}\n    Best Value: {vl_names}')
