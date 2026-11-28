import json
import os
import re
import numpy as np
import pandas as pd
from scipy import stats

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 1. Load raw IEM sheet
df_raw = pd.read_excel(os.path.join(BASE_DIR, 'data', 'iem_spreadsheet.xlsx'), sheet_name='IEM', header=None)
data = df_raw.iloc[2:].copy().dropna(how='all').reset_index(drop=True)

cols = [
    'Value_Tier', 'Sound_Tier', 'IEM_Raw', 'Harga_Raw', 'Shopee', 'Tiktok', 'Kabel', 'Monitor_Fit_Raw',
    'Bias_Pct', 'Tonal_Empty', 'Driver_Raw', 'Review', 'Total_Sound',
    'Bass', 'Lo_Mid', 'Hi_Mid', 'Treble', 'Voc', 'Sibilance_Raw',
    'Soundstage', 'Imaging', 'Separation', 'Timbre', 'Punch', 'Detail',
    'Parametric_EQ', 'Koherensi', 'Volume_Linearity_Raw', 'Eartips', 'Kabel_Rec'
]
data.columns = cols

# 2. Clean fields
def parse_name(val):
    if pd.isna(val):
        return '', ''
    lines = [l.strip() for l in str(val).split('\n') if l.strip()]
    name = lines[0] if lines else ''
    notes = ' | '.join(lines[1:]) if len(lines) > 1 else ''
    return name, notes

def parse_price(val):
    if pd.isna(val):
        return np.nan
    s = str(val).strip()
    if s in ['-', '']:
        return np.nan
    # Take first line, remove commas/dots used as thousand separators
    first_line = s.split('\n')[0].strip()
    # Find digits/commas
    m = re.search(r'[\d,\.]+', first_line)
    if not m:
        return np.nan
    num_str = m.group(0).replace(',', '').replace('.', '')
    try:
        v = float(num_str)
        return v if v > 1000 else np.nan
    except ValueError:
        return np.nan

def clean_tier(val):
    if pd.isna(val):
        return np.nan
    return re.sub(r'\s+', '', str(val).strip().upper())

def simplify_tier(t):
    if pd.isna(t):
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

def parse_stars(val):
    if pd.isna(val):
        return np.nan
    return str(val).count('⭐') or np.nan

def clean_sibilance(val):
    if pd.isna(val):
        return 'Unknown'
    s = re.sub(r'\s+', ' ', str(val).strip().lower())
    if 'aman' in s:
        return 'Aman'
    if 'sangat sedikit' in s:
        return 'Sangat Sedikit'
    if 'sedikit sekali' in s or 'sekalii' in s:
        return 'Sedikit Sekali'
    if 'sedikit' in s:
        return 'Sedikit'
    if 'lumayan' in s:
        return 'Lumayan Ada'
    if 'moderate' in s:
        return 'Moderate'
    if 'ada' in s:
        return 'Ada'
    return s.title()

def clean_volume(val):
    if pd.isna(val):
        return 'Unknown'
    s = re.sub(r'\s+', ' ', str(val).strip().lower())
    if 'sedang ke kencang' in s:
        return 'Sedang ke Kencang'
    if 'sedang ke pelan' in s:
        return 'Sedang ke Pelan'
    if 'pelan banget' in s:
        return 'Pelan Banget'
    if s == 'sedang':
        return 'Sedang'
    if s == 'pelan':
        return 'Pelan'
    if s == 'kencang':
        return 'Kencang'
    return s.title()

def classify_driver(val):
    if pd.isna(val):
        return 'Unknown'
    s = str(val).lower()
    has_dd = ('dd' in s or 'dynamic' in s or 'lcp' in s or 'dlc' in s or 'pu' in s or 'beryllium' in s)
    has_ba = ('ba' in s or 'balanced' in s or 'knowles' in s or 'sonion' in s)
    has_planar = ('planar' in s or 'spd' in s or 'micro planar' in s or 'micro-planar' in s)
    has_est = ('est' in s or 'electrostatic' in s)
    has_bc = ('bc' in s or 'bone' in s)
    has_piezo = ('piezo' in s or 'pzt' in s)

    if has_est or has_bc or (has_dd and has_ba and has_planar):
        return 'Tribrid / Quadbrid'
    if has_dd and has_ba:
        return 'Hybrid (DD+BA)'
    if has_dd and (has_planar or has_piezo):
        return 'Hybrid (DD+Planar/PZT)'
    if has_planar and not has_dd and not has_ba:
        return 'Pure Planar'
    if has_ba and not has_dd and not has_planar:
        return 'Pure BA'
    if has_dd and not has_ba and not has_planar:
        return 'Single / Multi DD'
    return 'Other / Hybrid'

names_notes = data['IEM_Raw'].apply(parse_name)
data['IEM_Name'] = [x[0] for x in names_notes]
data['IEM_Highlight'] = [x[1] for x in names_notes]
data['Price_IDR'] = data['Harga_Raw'].apply(parse_price)
data['Value_Tier'] = data['Value_Tier'].apply(clean_tier)
data['Value_Group'] = data['Value_Tier'].apply(simplify_tier)
data['Sound_Tier'] = data['Sound_Tier'].apply(clean_tier)
data['Monitor_Stars'] = data['Monitor_Fit_Raw'].apply(parse_stars)
data['Sibilance'] = data['Sibilance_Raw'].apply(clean_sibilance)
data['Volume_Linearity'] = data['Volume_Linearity_Raw'].apply(clean_volume)
data['Driver_Category'] = data['Driver_Raw'].apply(classify_driver)
data['Driver_Clean'] = data['Driver_Raw'].astype(str).str.replace('\n', ' | ', regex=False).str.strip()

score_cols = ['Total_Sound', 'Bass', 'Lo_Mid', 'Hi_Mid', 'Treble', 'Voc', 'Soundstage', 'Imaging', 'Separation', 'Timbre', 'Punch', 'Detail', 'Koherensi', 'Bias_Pct']
for c in score_cols:
    data[c] = pd.to_numeric(data[c], errors='coerce')

tonality_cols = ['Bass', 'Lo_Mid', 'Hi_Mid', 'Treble', 'Voc']
tech_cols = ['Soundstage', 'Imaging', 'Separation', 'Timbre', 'Punch', 'Detail']
data['Tonality_Avg'] = data[tonality_cols].mean(axis=1)
data['Tech_Avg'] = data[tech_cols].mean(axis=1)

# Price Brackets
bins = [0, 300_000, 1_000_000, 3_000_000, 7_000_000, 100_000_000]
labels = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)']
data['Price_Bracket'] = pd.cut(data['Price_IDR'], bins=bins, labels=labels, right=True)

# 3. Statistical Analysis: Price vs Performance
priced = data.dropna(subset=['Price_IDR', 'Total_Sound']).copy()
priced['Log10_Price'] = np.log10(priced['Price_IDR'])

slope, intercept, r_val, p_val, std_err = stats.linregress(priced['Log10_Price'], priced['Total_Sound'])
spearman_r, spearman_p = stats.spearmanr(priced['Price_IDR'], priced['Total_Sound'])

priced['Predicted_Sound'] = intercept + slope * priced['Log10_Price']
priced['Value_Residual'] = priced['Total_Sound'] - priced['Predicted_Sound']

# Merge residuals back to main dataframe
data = data.merge(priced[['IEM_Name', 'Predicted_Sound', 'Value_Residual']], on='IEM_Name', how='left')

print('=== 1. PRICE VS TOTAL SOUND REGRESSION ===')
print(f'N (priced IEMs): {len(priced)} / {len(data)}')
print(f'Pearson (log10 Price vs Total_Sound): r={r_val:.4f}, R2={r_val**2:.4f}, p={p_val:.2e}, slope={slope:.4f} pts per 10x price')
print(f'Spearman (Price vs Total_Sound): rho={spearman_r:.4f}, p={spearman_p:.2e}')

print('\n=== 2. TOP 10 GIANT KILLERS (Highest Positive Residual) ===')
top_gk = priced.sort_values('Value_Residual', ascending=False).head(10)
print(top_gk[['IEM_Name', 'Value_Tier', 'Price_IDR', 'Total_Sound', 'Predicted_Sound', 'Value_Residual', 'Driver_Category']].to_string(index=False))

print('\n=== 3. BOTTOM 10 OVERPRICED / UNDERPERFORMERS (Lowest Residual) ===')
bot_op = priced.sort_values('Value_Residual', ascending=True).head(10)
print(bot_op[['IEM_Name', 'Value_Tier', 'Price_IDR', 'Total_Sound', 'Predicted_Sound', 'Value_Residual', 'Driver_Category']].to_string(index=False))

print('\n=== 4. PRICE BRACKET COMPARISON ===')
bracket_stats = data.groupby('Price_Bracket', observed=False).agg(
    Count=('IEM_Name', 'count'),
    Median_Price=('Price_IDR', 'median'),
    Mean_Sound=('Total_Sound', 'mean'),
    Std_Sound=('Total_Sound', 'std'),
    Mean_Tonality=('Tonality_Avg', 'mean'),
    Mean_Tech=('Tech_Avg', 'mean'),
    Mean_Bass=('Bass', 'mean'),
    Mean_Voc=('Voc', 'mean'),
    Mean_Detail=('Detail', 'mean'),
    Mean_Stage=('Soundstage', 'mean')
).round(3)
print(bracket_stats.to_string())

print('\n=== 5. DRIVER CATEGORY COMPARISON ===')
driver_stats = data.groupby('Driver_Category').agg(
    Count=('IEM_Name', 'count'),
    Median_Price=('Price_IDR', 'median'),
    Mean_Sound=('Total_Sound', 'mean'),
    Std_Sound=('Total_Sound', 'std'),
    Mean_Tonality=('Tonality_Avg', 'mean'),
    Mean_Tech=('Tech_Avg', 'mean'),
    Mean_Timbre=('Timbre', 'mean'),
    Mean_Detail=('Detail', 'mean'),
    Mean_Koherensi=('Koherensi', 'mean')
).sort_values('Mean_Sound', ascending=False).round(3)
print(driver_stats.to_string())

# Kruskal-Wallis across driver categories with >= 5 items
valid_drivers = driver_stats[driver_stats['Count'] >= 5].index.tolist()
kw_groups = [data[data['Driver_Category'] == d]['Total_Sound'].dropna() for d in valid_drivers]
kw_stat, kw_p = stats.kruskal(*kw_groups)
print(f'Kruskal-Wallis Total_Sound across driver categories (>=5 items): H={kw_stat:.3f}, p={kw_p:.2e}')

print('\n=== 6. VALUE TIER GROUP COMPARISON ===')
tier_stats = data.groupby('Value_Group').agg(
    Count=('IEM_Name', 'count'),
    Median_Price=('Price_IDR', 'median'),
    Mean_Sound=('Total_Sound', 'mean'),
    Mean_Residual=('Value_Residual', 'mean')
).round(3)
print(tier_stats.to_string())

print('\n=== 7. CORRELATION WITH TOTAL SOUND (11 DIMENSIONS) ===')
dim_cols = tonality_cols + tech_cols
corrs = data[dim_cols + ['Total_Sound']].corr()['Total_Sound'].drop('Total_Sound').sort_values(ascending=False).round(3)
print(corrs.to_string())

# Save cleaned CSV
export_cols = [
    'IEM_Name', 'IEM_Highlight', 'Value_Tier', 'Value_Group', 'Sound_Tier',
    'Price_IDR', 'Price_Bracket', 'Driver_Category', 'Driver_Clean',
    'Total_Sound', 'Tonality_Avg', 'Tech_Avg', 'Predicted_Sound', 'Value_Residual',
    'Bass', 'Lo_Mid', 'Hi_Mid', 'Treble', 'Voc',
    'Soundstage', 'Imaging', 'Separation', 'Timbre', 'Punch', 'Detail',
    'Sibilance', 'Volume_Linearity', 'Monitor_Stars', 'Koherensi', 'Bias_Pct',
    'Kabel', 'Parametric_EQ', 'Eartips', 'Kabel_Rec', 'Review'
]
data[export_cols].to_csv(os.path.join(BASE_DIR, 'data', 'iem_cleaned.csv'), index=False)

# Save JSON summary for dashboard
summary = {
    'total_iems': int(len(data)),
    'priced_iems': int(len(priced)),
    'regression': {
        'slope': round(float(slope), 4),
        'intercept': round(float(intercept), 4),
        'pearson_r': round(float(r_val), 4),
        'r_squared': round(float(r_val**2), 4),
        'p_value': float(p_val),
        'spearman_rho': round(float(spearman_r), 4),
    },
    'kruskal_driver': {'H': round(float(kw_stat), 3), 'p_value': float(kw_p)},
    'dim_correlations': corrs.to_dict(),
}
with open(os.path.join(BASE_DIR, 'data', 'iem_analysis_summary.json'), 'w', encoding='utf-8') as f:
    json.dump(summary, f, indent=2)

print('\nSaved data/iem_cleaned.csv and data/iem_analysis_summary.json')
