import json
import os
import re
import numpy as np
import openpyxl
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX_PATH = os.path.join(BASE_DIR, 'data', 'iem_spreadsheet.xlsx')
CSV_PATH = os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv')
SUMM_PATH = os.path.join(BASE_DIR, 'data', 'all_audio_summary.json')


def parse_price_safe(val):
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return np.nan
    if isinstance(val, (int, float)):
        v = float(round(val))
        return v if 10_000 <= v <= 500_000_000 else np.nan
    s = str(val).strip()
    if not s or s in ['-', '???', 'nan', 'None']:
        return np.nan
    for line in s.split('\n'):
        line_clean = re.sub(r'\.0+(?=\s|$)', '', line.strip())
        matches = re.findall(r'\d[\d,\.]*', line_clean)
        for m in matches:
            cleaned = m.replace(',', '').replace('.', '')
            if cleaned.isdigit():
                v = float(cleaned)
                if 10_000 <= v <= 500_000_000:
                    return v
    return np.nan


def parse_name_notes(val):
    if val is None:
        return '', ''
    lines = [l.strip() for l in str(val).split('\n') if l.strip()]
    if not lines:
        return '', ''
    return lines[0], ' | '.join(lines[1:]) if len(lines) > 1 else ''


def clean_tier(val):
    if val is None:
        return '-'
    s = re.sub(r'\s+', '', str(val).strip().upper())
    return s if s and s not in ['NAN', 'NONE', '-'] else '-'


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


def calc_bracket(p):
    if p is None or (isinstance(p, float) and np.isnan(p)):
        return 'Tanpa Harga'
    if p <= 300_000:
        return '< Rp 300rb (Ultra Budget)'
    if p <= 1_000_000:
        return 'Rp 300rb - 1jt (Budget)'
    if p <= 3_000_000:
        return 'Rp 1jt - 3jt (Mid-Fi)'
    if p <= 7_000_000:
        return 'Rp 3jt - 7jt (Upper-Mid)'
    return '> Rp 7jt (Flagship)'


def extract_urls(cells):
    toped, shopee = '', ''
    for cell in cells:
        if cell is not None and cell.hyperlink and cell.hyperlink.target:
            u = str(cell.hyperlink.target).strip()
            ul = u.lower()
            if 'tokopedia' in ul and not toped:
                toped = u
            elif 'shopee' in ul and not shopee:
                shopee = u
    return toped, shopee


def make_empty_row(cols):
    return {c: np.nan for c in cols}


def join_specs(parts):
    clean = [str(p).replace('\n', ' ').strip() for p in parts if p is not None and str(p).strip() not in ['', '-', 'nan', 'None']]
    return ' | '.join(clean)


def main():
    df = pd.read_csv(CSV_PATH)
    wb = openpyxl.load_workbook(XLSX_PATH, data_only=True)
    cols = list(df.columns)

    # 1. Remove corrupted rows for Blutut DAC, Headphone Amp, Soundbar
    broken_sheets = {'Blutut DAC', 'Headphone Amp', 'Soundbar'}
    df_clean = df[~df['sheet_name'].isin(broken_sheets)].copy()

    rebuilt_rows = []

    # Rebuild Blutut DAC (header row 2, data from row 3)
    ws = wb['Blutut DAC']
    for r in range(3, ws.max_row + 1):
        name, hl = parse_name_notes(ws.cell(r, 2).value)
        if not name or name.lower() in ['dac', 'value']:
            continue
        tier = clean_tier(ws.cell(r, 1).value)
        price = parse_price_safe(ws.cell(r, 3).value)
        toped, shopee = extract_urls([ws.cell(r, 3), ws.cell(r, 4)])
        score_raw = ws.cell(r, 9).value
        score = np.nan
        if score_raw is not None:
            try:
                sv = float(str(score_raw).replace(',', '.').strip())
                if 0 < sv <= 10:
                    score = round(sv, 2)
            except ValueError:
                pass
        row = make_empty_row(cols)
        row.update({
            'category_group': 'DAC, Amp & DAP',
            'sheet_name': 'Blutut DAC',
            'name': name,
            'highlight': hl,
            'tier': tier,
            'tier_group': simplify_tier(tier),
            'price_idr': price,
            'old_price_idr': price,
            'real_price_idr': price,
            'price_source': 'Harga Spreadsheet' if pd.notna(price) else 'Tanpa Harga',
            'price_diff_idr': 0.0 if pd.notna(price) else np.nan,
            'price_diff_pct': 0.0 if pd.notna(price) else np.nan,
            'price_bracket': calc_bracket(price),
            'sound_score': score,
            'kitab_score': score,
            'consensus_score': score,
            'specs': join_specs([
                f"Output: {ws.cell(r, 5).value}" if ws.cell(r, 5).value else '',
                f"Chip: {ws.cell(r, 7).value}" if ws.cell(r, 7).value else '',
                f"Power: {ws.cell(r, 6).value}" if ws.cell(r, 6).value else '',
            ]),
            'review': str(ws.cell(r, 8).value or '').strip()[:400],
            'toped_url': toped,
            'shopee_url': shopee,
            'data_source': 'Kitab Audio',
            'validation_status': 'Kitab Audio Only',
            'source_count': 1,
        })
        rebuilt_rows.append(row)

    # Rebuild Headphone Amp (header row 2, data from row 3)
    ws = wb['Headphone Amp']
    for r in range(3, ws.max_row + 1):
        name, hl = parse_name_notes(ws.cell(r, 2).value)
        if not name or name.lower() in ['headphone amp', 'rank']:
            continue
        tier = clean_tier(ws.cell(r, 1).value)
        price = parse_price_safe(ws.cell(r, 3).value)
        toped, shopee = extract_urls([ws.cell(r, 3), ws.cell(r, 4)])
        row = make_empty_row(cols)
        row.update({
            'category_group': 'DAC, Amp & DAP',
            'sheet_name': 'Headphone Amp',
            'name': name,
            'highlight': hl,
            'tier': tier,
            'tier_group': simplify_tier(tier),
            'price_idr': price,
            'old_price_idr': price,
            'real_price_idr': price,
            'price_source': 'Harga Spreadsheet' if pd.notna(price) else 'Tanpa Harga',
            'price_diff_idr': 0.0 if pd.notna(price) else np.nan,
            'price_diff_pct': 0.0 if pd.notna(price) else np.nan,
            'price_bracket': calc_bracket(price),
            'specs': join_specs([
                f"Input: {ws.cell(r, 5).value}" if ws.cell(r, 5).value else '',
                f"Output: {ws.cell(r, 6).value}" if ws.cell(r, 6).value else '',
                f"Feature: {ws.cell(r, 7).value}" if ws.cell(r, 7).value else '',
            ]),
            'review': str(ws.cell(r, 8).value or '').strip()[:400],
            'toped_url': toped,
            'shopee_url': shopee,
            'data_source': 'Kitab Audio',
            'validation_status': 'Kitab Audio Only',
            'source_count': 1,
        })
        rebuilt_rows.append(row)

    # Rebuild Soundbar (header row 2, data from row 3)
    ws = wb['Soundbar']
    for r in range(3, ws.max_row + 1):
        name, hl = parse_name_notes(ws.cell(r, 2).value)
        if not name or name.lower() in ['speaker', 'rank']:
            continue
        tier = clean_tier(ws.cell(r, 1).value)
        price = parse_price_safe(ws.cell(r, 3).value)
        toped, shopee = extract_urls([ws.cell(r, 3), ws.cell(r, 4)])
        row = make_empty_row(cols)
        row.update({
            'category_group': 'Speaker & Soundbar',
            'sheet_name': 'Soundbar',
            'name': name,
            'highlight': hl,
            'tier': tier,
            'tier_group': simplify_tier(tier),
            'price_idr': price,
            'old_price_idr': price,
            'real_price_idr': price,
            'price_source': 'Harga Spreadsheet' if pd.notna(price) else 'Tanpa Harga',
            'price_diff_idr': 0.0 if pd.notna(price) else np.nan,
            'price_diff_pct': 0.0 if pd.notna(price) else np.nan,
            'price_bracket': calc_bracket(price),
            'specs': join_specs([
                f"Unit: {ws.cell(r, 4).value}" if ws.cell(r, 4).value and not str(ws.cell(r, 4).value).lower().startswith('shopee') else '',
                f"Audio: {ws.cell(r, 6).value}" if ws.cell(r, 6).value else '',
                f"Wired: {ws.cell(r, 7).value}" if ws.cell(r, 7).value else '',
                f"Wireless: {ws.cell(r, 8).value}" if ws.cell(r, 8).value else '',
            ]),
            'review': str(ws.cell(r, 5).value or '').strip()[:400],
            'toped_url': toped,
            'shopee_url': shopee,
            'data_source': 'Kitab Audio',
            'validation_status': 'Kitab Audio Only',
            'source_count': 1,
        })
        rebuilt_rows.append(row)

    df_rebuilt = pd.DataFrame(rebuilt_rows, columns=cols)
    df_out = pd.concat([df_clean, df_rebuilt], ignore_index=True)

    # 2. Patch Speaker 2 unit prices & hyperlinks cleanly without touching existing names/reviews
    ws_sp = wb['Speaker 2 unit']
    sp_lookup = {}
    for r in range(2, ws_sp.max_row + 1):
        nm, _ = parse_name_notes(ws_sp.cell(r, 2).value)
        if nm:
            p = parse_price_safe(ws_sp.cell(r, 3).value)
            tp, sh = extract_urls([ws_sp.cell(r, 3), ws_sp.cell(r, 4)])
            sp_lookup[nm.lower().strip()] = (p, tp, sh)

    sp_mask = df_out['sheet_name'] == 'Speaker 2 unit'
    for idx in df_out[sp_mask].index:
        nm_key = str(df_out.at[idx, 'name']).lower().strip()
        match = sp_lookup.get(nm_key)
        if match:
            p, tp, sh = match
            if pd.isna(df_out.at[idx, 'real_price_idr']) and pd.notna(p):
                df_out.at[idx, 'price_idr'] = p
                df_out.at[idx, 'old_price_idr'] = p
                df_out.at[idx, 'real_price_idr'] = p
                df_out.at[idx, 'price_source'] = 'Harga Spreadsheet'
                df_out.at[idx, 'price_diff_idr'] = 0.0
                df_out.at[idx, 'price_diff_pct'] = 0.0
                df_out.at[idx, 'price_bracket'] = calc_bracket(p)
            if (pd.isna(df_out.at[idx, 'toped_url']) or not str(df_out.at[idx, 'toped_url']).strip()) and tp:
                df_out.at[idx, 'toped_url'] = tp
            if (pd.isna(df_out.at[idx, 'shopee_url']) or not str(df_out.at[idx, 'shopee_url']).strip()) and sh:
                df_out.at[idx, 'shopee_url'] = sh

    # 3. Recalculate OLS regression for DAC, Amp & DAP
    dac_mask = (df_out['category_group'] == 'DAC, Amp & DAP') & df_out['real_price_idr'].notna() & df_out['consensus_score'].notna() & (df_out['real_price_idr'] > 0)
    dac_df = df_out[dac_mask]
    x = np.log10(dac_df['real_price_idr'].values.astype(float))
    y = dac_df['consensus_score'].values.astype(float)
    slope, intercept = np.polyfit(x, y, 1)
    y_pred = intercept + slope * x
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    rho = float(pd.Series(x).corr(pd.Series(y), method='spearman'))

    for idx in dac_df.index:
        pred = float(intercept + slope * np.log10(df_out.at[idx, 'real_price_idr']))
        sc = float(df_out.at[idx, 'consensus_score'])
        df_out.at[idx, 'predicted_score'] = round(pred, 2)
        df_out.at[idx, 'value_residual'] = round(sc - pred, 2)

    df_out.to_csv(CSV_PATH, index=False, encoding='utf-8')

    with open(SUMM_PATH, 'r', encoding='utf-8') as f:
        summ = json.load(f)

    summ['regressions']['DAC, Amp & DAP'] = {
        'slope_per_10x': round(float(slope), 3),
        'intercept': round(float(intercept), 3),
        'r_squared': round(float(r2), 3),
        'spearman_rho': round(float(rho), 3),
    }

    if 'categories' in summ and isinstance(summ['categories'], dict):
        if 'DAC, Amp & DAP' in summ['categories']:
            summ['categories']['DAC, Amp & DAP']['count'] = int((df_out['category_group'] == 'DAC, Amp & DAP').sum())
            summ['categories']['DAC, Amp & DAP']['priced'] = int(((df_out['category_group'] == 'DAC, Amp & DAP') & df_out['real_price_idr'].notna()).sum())
        if 'Speaker & Soundbar' in summ['categories']:
            summ['categories']['Speaker & Soundbar']['count'] = int((df_out['category_group'] == 'Speaker & Soundbar').sum())
            summ['categories']['Speaker & Soundbar']['priced'] = int(((df_out['category_group'] == 'Speaker & Soundbar') & df_out['real_price_idr'].notna()).sum())

    with open(SUMM_PATH, 'w', encoding='utf-8') as f:
        json.dump(summ, f, ensure_ascii=False, indent=2)

    print(f'Patched CSV saved: {len(df_out)} total rows (rebuilt {len(df_rebuilt)} rows).')
    for sh in ['Blutut DAC', 'Headphone Amp', 'Soundbar', 'Speaker 2 unit']:
        sub = df_out[df_out['sheet_name'] == sh]
        print(f"  {sh:16s} | n={len(sub):2d} | priced={sub['real_price_idr'].notna().sum():2d} | scored={sub['consensus_score'].notna().sum():2d} | sample={sub['name'].head(3).tolist()}")


if __name__ == '__main__':
    main()
