import json
import os
import re
import urllib.request
import openpyxl
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX_PATH = os.path.join(BASE_DIR, 'data', 'iem_spreadsheet.xlsx')
ALL_CSV = os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv')

def norm_key(s):
    if pd.isna(s):
        return ''
    lines = [l.strip() for l in str(s).split('\n') if l.strip()]
    first = lines[0] if lines else str(s)
    return re.sub(r'[^a-z0-9]+', '', first.lower())

# 1. Extract all embedded hyperlinks per (sheet, product_name) from Excel
wb = openpyxl.load_workbook(XLSX_PATH, data_only=False)
link_map = {}  # (sheet, norm_name) -> {'toped': url, 'shopee': url, 'tiktok': url}

for sheet in wb.sheetnames:
    if sheet == 'BACA INI DULU WOI':
        continue
    ws = wb[sheet]
    for row in ws.iter_rows(min_row=2):
        row_links = {'toped': '', 'shopee': '', 'tiktok': ''}
        texts = []
        for cell in row:
            if cell.value is not None:
                texts.append(str(cell.value))
            if cell.hyperlink and cell.hyperlink.target:
                u = str(cell.hyperlink.target).strip()
                ul = u.lower()
                if ('tokopedia' in ul or 'toped' in ul) and not row_links['toped']:
                    row_links['toped'] = u
                elif ('shopee' in ul or 'shp.ee' in ul) and not row_links['shopee']:
                    row_links['shopee'] = u
                elif 'tiktok' in ul and not row_links['tiktok']:
                    row_links['tiktok'] = u
        if any(row_links.values()):
            for t in texts[:5]:
                nk = norm_key(t)
                if len(nk) >= 3:
                    link_map[(sheet, nk)] = row_links

print(f'Indexed marketplace hyperlink sets for {len(link_map)} product keys across 22 sheets.')

# 2. Fetch live retail prices & stock status from CSI-Zone Shopify JSON API
shopify_products = []
for page in range(1, 5):
    url = f'https://csi-zone.id/products.json?limit=250&page={page}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        resp = urllib.request.urlopen(req, timeout=12)
        pdata = json.loads(resp.read().decode('utf-8')).get('products', [])
        if not pdata:
            break
        shopify_products.extend(pdata)
    except Exception:
        break

print(f'Fetched {len(shopify_products)} live products from csi-zone.id/products.json')

live_catalog = []
for p in shopify_products:
    title = p.get('title', '').strip()
    handle = p.get('handle', '')
    variants = p.get('variants', [])
    if not variants:
        continue
    # Pick lowest-priced available variant, or first variant
    avail_vars = [v for v in variants if v.get('available')]
    chosen = avail_vars[0] if avail_vars else variants[0]
    price = float(chosen.get('price', 0))
    cmp_price = float(chosen.get('compare_at_price') or 0) if chosen.get('compare_at_price') else None
    in_stock = any(v.get('available') for v in variants)
    live_catalog.append({
        'title': title,
        'norm': re.sub(r'[^a-z0-9]+', ' ', title.lower()).strip(),
        'price': price if price >= 10000 else None,
        'compare_price': cmp_price if (cmp_price and cmp_price > price) else None,
        'in_stock': in_stock,
        'url': f'https://csi-zone.id/products/{handle}'
    })

# 3. Merge into all_audio_cleaned.csv
df = pd.read_csv(ALL_CSV)
for col in ['toped_url', 'shopee_url', 'tiktok_url', 'live_price_idr', 'live_original_idr', 'live_in_stock']:
    df[col] = None

matched_links = 0
matched_live = 0

for idx, r in df.iterrows():
    sh = str(r['sheet_name']).replace(' (CSI-Zone Lab)', '')
    nk = norm_key(r['name'])
    links = link_map.get((sh, nk))
    if links:
        matched_links += 1
        df.at[idx, 'toped_url'] = links['toped'] or None
        df.at[idx, 'shopee_url'] = links['shopee'] or None
        df.at[idx, 'tiktok_url'] = links['tiktok'] or None
    elif pd.notna(r.get('csi_shop_link')) and str(r['csi_shop_link']).strip():
        u = str(r['csi_shop_link']).strip()
        if 'tokopedia' in u.lower():
            df.at[idx, 'toped_url'] = u
            matched_links += 1

    # Match with live Shopify price/stock by csi_shop_link handle or name tokens
    shop_u = str(r.get('csi_shop_link', '') if pd.notna(r.get('csi_shop_link')) else '')
    live_hit = None
    if 'csi-zone.id/products/' in shop_u:
        handle_part = shop_u.split('csi-zone.id/products/')[1].split('?')[0].strip('/')
        for lc in live_catalog:
            if lc['url'].endswith('/' + handle_part):
                live_hit = lc
                break
    if not live_hit:
        name_clean = re.sub(r'[^a-z0-9]+', ' ', str(r['name']).lower()).strip()
        toks = [t for t in name_clean.split() if len(t) > 1]
        if len(toks) >= 2:
            for lc in live_catalog:
                if all(t in lc['norm'].split() for t in toks):
                    live_hit = lc
                    break

    if live_hit and live_hit['price']:
        matched_live += 1
        df.at[idx, 'live_price_idr'] = live_hit['price']
        df.at[idx, 'live_original_idr'] = live_hit['compare_price']
        df.at[idx, 'live_in_stock'] = bool(live_hit['in_stock'])
        if pd.isna(r['price_idr']):
            df.at[idx, 'price_idr'] = live_hit['price']

df.to_csv(ALL_CSV, index=False)
print(f'Attached marketplace links to {matched_links} products and live store prices/stock to {matched_live} products!')
