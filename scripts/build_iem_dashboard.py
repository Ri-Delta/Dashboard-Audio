import json
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(BASE_DIR, 'outputs'), exist_ok=True)

df_all = pd.read_csv(os.path.join(BASE_DIR, 'data', 'all_audio_cleaned.csv'))
with open(os.path.join(BASE_DIR, 'data', 'all_audio_summary.json'), 'r', encoding='utf-8') as f:
    summary = json.load(f)
with open(os.path.join(BASE_DIR, 'data', 'csizone_squig_data.json'), 'r', encoding='utf-8') as f:
    squig = json.load(f)
with open(os.path.join(BASE_DIR, 'data', 'tai_community_insights.json'), 'r', encoding='utf-8') as f:
    tai_insights = json.load(f)

records = []
for idx, r in df_all.iterrows():
    records.append({
        'id': int(idx),
        'cat': str(r['category_group']),
        'sheet': str(r['sheet_name']),
        'name': str(r['name']) if pd.notna(r['name']) else '',
        'highlight': str(r['highlight']) if pd.notna(r['highlight']) else '',
        'tier': str(r['tier']) if pd.notna(r['tier']) else '-',
        'tier_group': str(r['tier_group']) if pd.notna(r['tier_group']) else 'Unknown',
        'price': float(r['real_price_idr']) if pd.notna(r.get('real_price_idr')) else (float(r['price_idr']) if pd.notna(r['price_idr']) else None),
        'price_kitab': float(r['old_price_idr']) if pd.notna(r.get('old_price_idr')) else None,
        'price_diff_pct': float(r['price_diff_pct']) if pd.notna(r.get('price_diff_pct')) else None,
        'price_source': str(r['price_source']) if pd.notna(r.get('price_source')) else 'Harga Spreadsheet',
        'price_bracket': str(r['price_bracket']) if pd.notna(r['price_bracket']) else 'Tanpa Harga',
        'score': round(float(r['sound_score']), 2) if pd.notna(r['sound_score']) else None,
        'kitab_score': round(float(r['kitab_score']), 2) if pd.notna(r.get('kitab_score')) else None,
        'csi_lab_score': round(float(r['csi_lab_score']), 2) if pd.notna(r.get('csi_lab_score')) else None,
        'consensus': round(float(r['consensus_score']), 2) if pd.notna(r.get('consensus_score')) else (round(float(r['sound_score']), 2) if pd.notna(r['sound_score']) else None),
        'source': str(r['data_source']) if pd.notna(r.get('data_source')) else 'Kitab Audio',
        'source_count': int(r['source_count']) if pd.notna(r.get('source_count')) else 1,
        'agreement_pct': float(r['agreement_pct']) if pd.notna(r.get('agreement_pct')) else None,
        'fr_curve': json.loads(r['fr_curve_json']) if pd.notna(r.get('fr_curve_json')) and str(r.get('fr_curve_json')).startswith('[') else None,
        'mid_bass_db': float(r['mid_bass_db']) if pd.notna(r.get('mid_bass_db')) else None,
        'treble_air_db': float(r['treble_air_db']) if pd.notna(r.get('treble_air_db')) else None,
        'predicted': round(float(r['predicted_score']), 2) if pd.notna(r.get('predicted_score')) else None,
        'residual': round(float(r['value_residual']), 2) if pd.notna(r.get('value_residual')) else None,
        'bass': float(r['bass']) if pd.notna(r['bass']) else None,
        'lo_mid': float(r['lo_mid']) if pd.notna(r['lo_mid']) else None,
        'hi_mid': float(r['hi_mid']) if pd.notna(r['hi_mid']) else None,
        'treble': float(r['treble']) if pd.notna(r['treble']) else None,
        'voc': float(r['voc']) if pd.notna(r['voc']) else None,
        'specs': str(r['specs']) if pd.notna(r['specs']) else '',
        'review': str(r['review']) if pd.notna(r['review']) else '',
        'csi_name': str(r['csi_name']) if pd.notna(r.get('csi_name')) else None,
        'csi_price': float(r['csi_price']) if pd.notna(r.get('csi_price')) else None,
        'csi_shop': str(r['csi_shop_link']) if pd.notna(r.get('csi_shop_link')) else '',
        'csi_squig': str(r['csi_squig_url']) if pd.notna(r.get('csi_squig_url')) else '',
        'lab_score': float(r['lab_tonal_score']) if pd.notna(r.get('lab_tonal_score')) else None,
        'rmse_db': float(r['target_rmse_db']) if pd.notna(r.get('target_rmse_db')) else None,
        'tuning_sig': str(r['tuning_sig']) if pd.notna(r.get('tuning_sig')) else '',
        'sub_bass_db': float(r['sub_bass_db']) if pd.notna(r.get('sub_bass_db')) else None,
        'upper_mid_db': float(r['upper_mid_db']) if pd.notna(r.get('upper_mid_db')) else None,
        'sibilance_db': float(r['sibilance_pk_db']) if pd.notna(r.get('sibilance_pk_db')) else None,
        'toped_url': str(r['toped_url']) if pd.notna(r.get('toped_url')) else '',
        'shopee_url': str(r['shopee_url']) if pd.notna(r.get('shopee_url')) else '',
        'tiktok_url': str(r['tiktok_url']) if pd.notna(r.get('tiktok_url')) else '',
        'live_price': float(r['live_price_idr']) if pd.notna(r.get('live_price_idr')) else None,
        'live_orig': float(r['live_original_idr']) if pd.notna(r.get('live_original_idr')) else None,
        'in_stock': bool(r['live_in_stock']) if pd.notna(r.get('live_in_stock')) else None,
        'mp_rating': str(r['mp_rating']) if pd.notna(r.get('mp_rating')) else '',
        'mp_sold': str(r['mp_sold']) if pd.notna(r.get('mp_sold')) else '',
        'atech_name': str(r['atech_name']) if pd.notna(r.get('atech_name')) else None,
        'atech_squig': str(r['atech_squig_url']) if pd.notna(r.get('atech_squig_url')) else '',
        'atech_score': float(r['atech_lab_score']) if pd.notna(r.get('atech_lab_score')) else None,
        'meow_score': float(r['meow_score']) if pd.notna(r.get('meow_score')) else None,
        'genre_pop': float(r['genre_pop']) if pd.notna(r.get('genre_pop')) else None,
        'genre_rock': float(r['genre_rock']) if pd.notna(r.get('genre_rock')) else None,
        'genre_edm': float(r['genre_edm']) if pd.notna(r.get('genre_edm')) else None,
        'genre_jpop': float(r['genre_jpop']) if pd.notna(r.get('genre_jpop')) else None,
        'genre_acoustic': float(r['genre_acoustic']) if pd.notna(r.get('genre_acoustic')) else None,
        'genre_classical': float(r['genre_classical']) if pd.notna(r.get('genre_classical')) else None,
        'genre_gaming': float(r['genre_gaming']) if pd.notna(r.get('genre_gaming')) else None,
        'best_genres': str(r['best_genres']) if pd.notna(r.get('best_genres')) else '',
        'tai_score': float(r['tai_score']) if pd.notna(r.get('tai_score')) else None,
        'tai_badge': str(r['tai_badge']) if pd.notna(r.get('tai_badge')) else '',
        'tai_verdict': str(r['tai_verdict']) if pd.notna(r.get('tai_verdict')) else '',
        'tai_warning': str(r['tai_warning']) if pd.notna(r.get('tai_warning')) else '',
    })

squig_slim = {
    'std_freqs': squig['std_freqs'],
    'target_db': squig['target_db'],
    'matched_count': squig['matched_count'],
    'total_csizone_models': squig['total_csizone_models'],
    'total_fr_variants': squig.get('total_fr_variants', len(squig['catalog'])),
    'catalog': squig.get('variants', squig['catalog'])
}

total_count_num = len(records)
total_count_fmt = f"{total_count_num:,}".replace(",", ".")
iem_count = sum(1 for r in records if r['cat'] == 'IEM')
speaker_count = sum(1 for r in records if r['cat'] == 'Speaker & Soundbar')
multi_count = sum(1 for r in records if r['source_count'] >= 2)
fr_count = len(squig_slim['catalog'])

data_json = json.dumps(records, ensure_ascii=False)
summary_json = json.dumps(summary, ensure_ascii=False)
squig_json = json.dumps(squig_slim, ensure_ascii=False)
tai_json = json.dumps(tai_insights, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Katalog Audio Indonesia | Perbandingan Harga, Kurva FR, dan Ulasan</title>
  <script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg: #fafafa;
      --sidebar: #ffffff;
      --surface: #ffffff;
      --surface-2: #f5f5f5;
      --surface-3: #ebebeb;
      --border: #e5e5e5;
      --border-strong: #c8c8c8;
      --text: #111111;
      --muted: #525252;
      --subtle: #737373;
      --accent: #111111;
      --accent-inv: #ffffff;
      --radius: 10px;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background: var(--bg); color: var(--text); line-height: 1.55;
      display: flex; min-height: 100vh; overflow-x: hidden;
      font-variant-numeric: tabular-nums;
      -webkit-font-smoothing: antialiased;
    }}

    /* SIDEBAR */
    .sidebar {{
      width: 248px; flex-shrink: 0; background: var(--sidebar);
      border-right: 1px solid var(--border);
      display: flex; flex-direction: column;
      position: sticky; top: 0; height: 100vh; overflow-y: auto;
      padding: 22px 14px; z-index: 40;
    }}
    .brand {{
      padding: 2px 10px 18px; border-bottom: 1px solid var(--border); margin-bottom: 18px;
    }}
    .brand-title {{ font-size: 1rem; font-weight: 700; color: var(--text); letter-spacing: -0.02em; }}
    .brand-sub {{ font-size: 0.72rem; color: var(--subtle); margin-top: 4px; line-height: 1.45; }}

    .nav-group {{ margin-bottom: 18px; }}
    .nav-group-label {{
      font-size: 0.67rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em;
      color: var(--subtle); padding: 0 10px 6px;
    }}
    .nav-item {{
      width: 100%; display: flex; align-items: center; gap: 8px;
      background: transparent; border: 1px solid transparent; color: var(--muted);
      padding: 8px 10px; border-radius: 7px; cursor: pointer;
      font-family: inherit; font-size: 0.84rem; font-weight: 500; text-align: left;
      transition: background 0.12s ease, color 0.12s ease; margin-bottom: 2px;
    }}
    .nav-item:hover {{ background: var(--surface-2); color: var(--text); }}
    .nav-item.active {{
      background: var(--accent); color: var(--accent-inv); font-weight: 600;
    }}
    .nav-badge {{
      margin-left: auto; font-size: 0.68rem; font-weight: 600; padding: 1px 6px;
      border-radius: 4px; background: var(--surface-2); color: var(--muted);
      border: 1px solid var(--border);
    }}
    .nav-item.active .nav-badge {{
      background: rgba(255, 255, 255, 0.16); color: #ffffff; border-color: transparent;
    }}

    .sidebar-footer {{
      margin-top: auto; padding: 14px 10px 4px; border-top: 1px solid var(--border);
      font-size: 0.72rem; color: var(--subtle); line-height: 1.55;
    }}
    .sidebar-footer strong {{ color: var(--text); font-weight: 600; }}

    /* MAIN */
    .main-wrap {{ flex: 1; min-width: 0; display: flex; flex-direction: column; }}

    .topbar {{
      position: sticky; top: 0; z-index: 30;
      background: rgba(250, 250, 250, 0.92); backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
      padding: 12px 28px; display: flex; flex-wrap: wrap; align-items: center; gap: 10px;
      justify-content: space-between;
    }}
    .cat-pills {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
    .cat-pill {{
      background: var(--surface); color: var(--muted); border: 1px solid var(--border);
      padding: 5px 11px; border-radius: 6px; cursor: pointer; font-weight: 500; font-size: 0.78rem;
      transition: all 0.12s ease;
    }}
    .cat-pill:hover {{ color: var(--text); border-color: var(--text); }}
    .cat-pill.active {{ background: var(--accent); color: var(--accent-inv); border-color: var(--accent); font-weight: 600; }}
    .topbar-right {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}

    .content {{ padding: 26px 28px 48px; max-width: 1380px; width: 100%; margin: 0 auto; }}

    .page-header {{ margin-bottom: 20px; border-bottom: 1px solid var(--border); padding-bottom: 14px; }}
    .page-header h1 {{ font-size: 1.38rem; font-weight: 700; color: var(--text); letter-spacing: -0.025em; }}
    .page-header p {{ font-size: 0.85rem; color: var(--muted); margin-top: 4px; max-width: 860px; }}

    /* KPI */
    .kpi-grid {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 12px; margin-bottom: 24px;
    }}
    .kpi-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 14px 16px;
    }}
    .kpi-label {{ font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--subtle); font-weight: 600; }}
    .kpi-value {{ font-size: 1.35rem; font-weight: 700; color: var(--text); margin: 4px 0 2px; letter-spacing: -0.02em; }}
    .kpi-sub {{ font-size: 0.75rem; color: var(--muted); }}

    .tab-panel {{ display: none; }}
    .tab-panel.active {{ display: block; }}

    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(460px, 1fr)); gap: 16px; margin-bottom: 16px; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; margin-bottom: 16px; }}

    .card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 20px 22px; margin-bottom: 16px;
    }}
    .card h2 {{ font-size: 0.98rem; font-weight: 700; color: var(--text); margin-bottom: 4px; letter-spacing: -0.01em; }}
    .card-desc {{ font-size: 0.81rem; color: var(--muted); margin-bottom: 14px; }}

    .controls {{
      display: flex; flex-wrap: wrap; gap: 12px; align-items: flex-end; margin-bottom: 18px;
      background: var(--surface-2); padding: 14px 16px; border-radius: 8px; border: 1px solid var(--border);
    }}
    .control-group {{ display: flex; flex-direction: column; gap: 5px; min-width: 170px; flex: 1; }}
    .control-group label {{ font-size: 0.7rem; color: var(--muted); font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; }}
    select, input[type="text"], input[type="number"] {{
      background: var(--surface); color: var(--text); border: 1px solid var(--border-strong);
      padding: 7px 10px; border-radius: 6px; font-size: 0.83rem; font-family: inherit;
    }}
    select:focus, input:focus {{ outline: none; border-color: var(--text); }}

    .preset-btn {{
      background: var(--surface); color: var(--muted); border: 1px solid var(--border-strong);
      padding: 4px 9px; border-radius: 5px; cursor: pointer; font-size: 0.74rem; font-weight: 500;
    }}
    .preset-btn:hover {{ border-color: var(--text); color: var(--text); background: var(--surface-3); }}

    .rec-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 9px;
      padding: 16px; display: flex; flex-direction: column; justify-content: space-between; gap: 10px;
      transition: border-color 0.12s ease;
    }}
    .rec-card:hover {{ border-color: var(--text); }}
    .rec-card h3 {{ font-size: 0.96rem; font-weight: 700; color: var(--text); line-height: 1.35; }}
    .rec-meta {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: flex-start; font-size: 0.76rem; }}
    .rec-reason {{
      background: var(--surface-2); border-left: 2px solid var(--text);
      padding: 8px 10px; font-size: 0.77rem; color: var(--text); border-radius: 0 5px 5px 0;
    }}

    .brief-box {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 9px; padding: 16px 18px;
    }}
    .brief-box h3 {{ font-size: 0.92rem; font-weight: 700; color: var(--text); margin-bottom: 8px; }}
    .brief-box ul {{ padding-left: 16px; font-size: 0.82rem; color: var(--muted); display: flex; flex-direction: column; gap: 7px; }}
    .brief-box li strong {{ color: var(--text); }}

    .compare-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px; margin-top: 16px; }}
    .compare-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 9px; padding: 16px; }}
    .compare-card h3 {{ font-size: 0.94rem; font-weight: 700; color: var(--text); margin-bottom: 8px; }}
    .stat-row {{ display: flex; justify-content: space-between; font-size: 0.81rem; padding: 5px 0; border-bottom: 1px solid var(--surface-2); gap: 8px; }}
    .stat-row span:first-child {{ color: var(--muted); }}
    .stat-row span:last-child {{ font-weight: 600; color: var(--text); text-align: right; }}

    /* MONOCHROME BADGES */
    .tier-pill {{
      display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 0.71rem; font-weight: 600;
      border: 1px solid var(--border-strong); background: var(--surface-2); color: var(--text);
    }}
    .tier-S {{ background: #111111; color: #ffffff; border-color: #111111; }}
    .tier-A {{ background: #333333; color: #ffffff; border-color: #333333; }}
    .tier-B {{ background: #f0f0f0; color: #111111; border-color: #b5b5b5; }}
    .tier-C {{ background: #ffffff; color: #525252; border-color: #d4d4d4; }}
    .tier-D {{ background: #ffffff; color: #737373; border-color: #e5e5e5; }}
    .lab-badge {{
      display: inline-block; background: var(--surface-2); color: var(--text);
      border: 1px solid var(--border-strong); border-radius: 4px; padding: 1px 6px; font-size: 0.7rem; font-weight: 600;
    }}
    .gor-badge {{
      display: inline-block; background: #111111; color: #ffffff;
      border-radius: 4px; padding: 1px 6px; font-size: 0.69rem; font-weight: 600;
    }}
    .pos {{ color: #111111; font-weight: 700; }}
    .neg {{ color: #737373; font-weight: 600; }}

    .btn-sm {{
      background: var(--surface); color: var(--text); border: 1px solid var(--border-strong);
      padding: 4px 10px; border-radius: 5px; cursor: pointer; font-size: 0.74rem; font-weight: 500;
      text-decoration: none; display: inline-block; transition: all 0.12s ease;
    }}
    .btn-sm:hover {{ background: var(--text); color: var(--accent-inv); border-color: var(--text); }}
    .btn-primary {{
      background: var(--text); color: var(--accent-inv); border: 1px solid var(--text);
    }}
    .btn-primary:hover {{ background: #333333; border-color: #333333; }}
    .wish-btn.saved {{ background: var(--text); color: var(--accent-inv); border-color: var(--text); }}

    .table-wrap {{ overflow-x: auto; max-height: 580px; border: 1px solid var(--border); border-radius: 8px; background: var(--surface); }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.81rem; }}
    thead th {{
      position: sticky; top: 0; background: var(--surface-2); color: var(--muted);
      text-align: left; padding: 10px 12px; font-weight: 600; border-bottom: 1px solid var(--border-strong);
      cursor: pointer; white-space: nowrap; font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.03em;
    }}
    thead th:hover {{ color: var(--text); }}
    tbody td {{ padding: 9px 12px; border-bottom: 1px solid var(--border); vertical-align: top; color: var(--text); }}
    tbody tr:hover {{ background: var(--surface-2); }}

    .modal-bg {{
      display: none; position: fixed; inset: 0; background: rgba(0, 0, 0, 0.45);
      z-index: 999; align-items: center; justify-content: center; padding: 20px;
    }}
    .modal-bg.open {{ display: flex; }}
    .modal-card {{
      background: var(--surface); border: 1px solid var(--border-strong); border-radius: 12px;
      max-width: 720px; width: 100%; padding: 24px; max-height: 86vh; overflow-y: auto;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.14);
    }}

    .verdict-box {{
      background: var(--surface-2); border: 1px solid var(--text); border-radius: 10px; padding: 16px 18px;
    }}
    .note-box {{
      background: var(--surface-2); border-left: 3px solid var(--text); padding: 10px 12px;
      border-radius: 0 6px 6px 0; font-size: 0.8rem; color: var(--text); margin-bottom: 14px;
    }}
    .warn-text {{
      font-size: 0.73rem; color: var(--muted); margin-top: 4px; padding-left: 8px;
      border-left: 2px solid var(--border-strong);
    }}
    .alt-box {{
      background: var(--surface-2); border: 1px solid var(--border-strong); border-radius: 8px; padding: 10px 12px;
      display: flex; flex-direction: column; gap: 6px;
    }}
    .alt-row {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 6px; padding: 8px 10px;
      display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; font-size: 0.77rem;
    }}
    .pill-choice {{
      background: var(--surface); color: var(--muted); border: 1px solid var(--border-strong);
      padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 0.78rem; font-weight: 500;
      transition: all 0.12s ease;
    }}
    .pill-choice:hover {{ color: var(--text); border-color: var(--text); }}
    .pill-choice.active {{ background: var(--text); color: var(--accent-inv); border-color: var(--text); font-weight: 600; }}
    .power-tag {{
      display: inline-block; background: var(--surface-2); color: var(--text);
      border: 1px solid var(--border); border-radius: 4px; padding: 2px 6px; font-size: 0.7rem; font-weight: 500;
    }}

    .mobile-menu-btn {{ display: none; background: var(--surface); border: 1px solid var(--border-strong); color: var(--text); padding: 5px 10px; border-radius: 6px; cursor: pointer; font-size: 0.82rem; font-weight: 600; }}
    @media (max-width: 960px) {{
      .sidebar {{ position: fixed; left: -260px; transition: left 0.18s ease; box-shadow: 4px 0 20px rgba(0,0,0,0.08); }}
      .sidebar.open {{ left: 0; }}
      .mobile-menu-btn {{ display: inline-block; }}
      .topbar {{ padding: 12px 16px; }}
      .content {{ padding: 18px 16px; }}
      .grid-2 {{ grid-template-columns: 1fr; }}
    }}
    @media print {{
      .sidebar, .topbar, .btn-sm, .preset-btn, .controls {{ display: none !important; }}
      body {{ background: #fff; color: #111; display: block; }}
      .card, .brief-box, .rec-card, .compare-card {{ background: #fff; border: 1px solid #ccc; color: #111; break-inside: avoid; }}
    }}
  </style>
</head>
<body>

<aside class="sidebar" id="sidebar">
  <div class="brand">
    <div class="brand-title">Katalog Audio ID</div>
    <div class="brand-sub">Gabungan data Kitab Audio, CSI-Zone, ATechReviews, Soundmeow, dan komunitas TAI.</div>
  </div>

  <div class="nav-group">
    <div class="nav-group-label">Pencarian &amp; Panduan</div>
    <button class="nav-item" data-tab="wizard" onclick="switchTab('wizard', this)">Panduan Pemula <span class="nav-badge">4 Langkah</span></button>
    <button class="nav-item active" data-tab="advisor" onclick="switchTab('advisor', this)">Pencari Produk <span class="nav-badge">Top 10</span></button>
    <button class="nav-item" data-tab="dealcheck" onclick="switchTab('dealcheck', this)">Cek Harga Worth It <span class="nav-badge" id="nav-deal-cnt">0</span></button>
    <button class="nav-item" data-tab="upgrade" onclick="switchTab('upgrade', this)">Jalur Upgrade</button>
    <button class="nav-item" data-tab="genres" onclick="switchTab('genres', this)">Pilihan per Genre <span class="nav-badge">7</span></button>
    <button class="nav-item" data-tab="bundle" onclick="switchTab('bundle', this)">Simulasi Paket</button>
    <button class="nav-item" data-tab="community" onclick="switchTab('community', this)">Komunitas TAI</button>
  </div>

  <div class="nav-group">
    <div class="nav-group-label">Perbandingan &amp; Lab</div>
    <button class="nav-item" data-tab="compare" onclick="switchTab('compare', this)">Bandingkan Produk <span class="nav-badge">28</span></button>
    <button class="nav-item" data-tab="squig" onclick="switchTab('squig', this)">Grafik FR Squiglink <span class="nav-badge">{fr_count}</span></button>
    <button class="nav-item" data-tab="autoeq" onclick="switchTab('autoeq', this)">Simulasi EQ <span class="nav-badge">PEQ</span></button>
  </div>

  <div class="nav-group">
    <div class="nav-group-label">Pasar &amp; Data</div>
    <button class="nav-item" data-tab="leaders" onclick="switchTab('leaders', this)">Pilihan Utama</button>
    <button class="nav-item" data-tab="gorengan" onclick="switchTab('gorengan', this)">Cek Harga Gorengan <span class="nav-badge" id="nav-gor-cnt">0</span></button>
    <button class="nav-item" data-tab="market" onclick="switchTab('market', this)">Peta Harga</button>
    <button class="nav-item" data-tab="explorer" onclick="switchTab('explorer', this)">Daftar Lengkap <span class="nav-badge" id="nav-total-cnt">{total_count_num}</span></button>
    <button class="nav-item" data-tab="wishlist" onclick="switchTab('wishlist', this)">Daftar Simpan <span class="nav-badge" id="nav-wish-cnt">0</span></button>
  </div>

  <div class="sidebar-footer">
    <strong>Ringkasan Data</strong><br>
    <span id="sb-total-txt">{total_count_fmt}</span> produk ({iem_count} IEM, {speaker_count} Speaker)<br>
    {multi_count} terverifikasi lintas sumber<br>
    {fr_count} kurva FR laboratorium
    <div style="display:flex;gap:6px;margin-top:10px;flex-wrap:wrap;">
      <button class="btn-sm" style="font-size:0.69rem;padding:3px 7px;" onclick="exportBackupJSON()">Ekspor JSON</button>
      <button class="btn-sm" style="font-size:0.69rem;padding:3px 7px;" onclick="triggerImportBackup()">Impor JSON</button>
      <input type="file" id="backup-file-input" accept=".json" style="display:none" onchange="importBackupJSON(event)" />
    </div>
  </div>
</aside>

<div class="main-wrap">
  <header class="topbar">
    <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
      <button class="mobile-menu-btn" onclick="document.getElementById('sidebar').classList.toggle('open')">Menu</button>
      <div class="cat-pills" id="cat-pills"></div>
    </div>
    <div class="topbar-right">
      <select id="subcat-select" onchange="onSubcatChange()" style="padding:5px 10px;font-size:0.78rem;"></select>
      <button class="btn-sm btn-primary" style="padding:5px 11px;font-size:0.76rem;" onclick="openAddProductModal()">+ Tambah Produk <span id="custom-prod-cnt" style="opacity:0.85;"></span></button>
      <button class="btn-sm" style="padding:5px 10px;font-size:0.76rem;" onclick="openGlossary()">Kamus Istilah</button>
    </div>
  </header>

  <main class="content">
    <div id="share-banner"></div>
    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">Produk di Kategori Aktif</div>
        <div class="kpi-value" id="kpi-count">-</div>
        <div class="kpi-sub" id="kpi-priced">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Median Harga Pasar</div>
        <div class="kpi-value" id="kpi-median">-</div>
        <div class="kpi-sub" id="kpi-range">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Rerata Skor Gabungan</div>
        <div class="kpi-value" id="kpi-score">-</div>
        <div class="kpi-sub" id="kpi-scored-n">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Validasi Lintas Sumber</div>
        <div class="kpi-value" id="kpi-lab-count">-</div>
        <div class="kpi-sub" id="kpi-gk-sub">-</div>
      </div>
    </div>

    <!-- TAB 0: PANDUAN PEMULA 4 LANGKAH -->
    <section id="tab-wizard" class="tab-panel">
      <div class="page-header">
        <h1>Panduan Cepat Pemula (4 Langkah)</h1>
        <p>Belum terbiasa dengan grafik kurva suara atau istilah teknis? Pilih keempat langkah di bawah untuk mendapatkan tiga rekomendasi yang paling aman beserta catatan apakah perlu dongle tambahan.</p>
      </div>
      <div class="card">
        <div style="display:flex;flex-direction:column;gap:16px;">
          <div>
            <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;color:var(--muted);margin-bottom:6px;">1. Jenis Perangkat yang Dicari</div>
            <div id="wiz-cat-pills" style="display:flex;flex-wrap:wrap;gap:6px;"></div>
          </div>
          <div>
            <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;color:var(--muted);margin-bottom:6px;">2. Perkiraan Anggaran</div>
            <div id="wiz-budget-pills" style="display:flex;flex-wrap:wrap;gap:6px;"></div>
          </div>
          <div>
            <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;color:var(--muted);margin-bottom:6px;">3. Kebiasaan Lagu / Pemakaian</div>
            <div id="wiz-use-pills" style="display:flex;flex-wrap:wrap;gap:6px;"></div>
          </div>
          <div>
            <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;color:var(--muted);margin-bottom:6px;">4. Karakter Suara &amp; Kenyamanan Telinga</div>
            <div id="wiz-taste-pills" style="display:flex;flex-wrap:wrap;gap:6px;"></div>
          </div>
        </div>
      </div>
      <div class="card">
        <h2>3 Pilihan Paling Aman Sesuai Jawaban Anda</h2>
        <p class="card-desc">Diurutkan dari konsensus skor, kelayakan harga pasar, dan kenyamanan pemakaian.</p>
        <div class="grid-3" id="wizard-results"></div>
      </div>
    </section>

    <!-- TAB 1: PENCARI PRODUK (TOP 10) -->
    <section id="tab-advisor" class="tab-panel active">
      <div class="page-header">
        <h1>Pencari Produk Sesuai Anggaran (Top 10)</h1>
        <p>Saring sepuluh pilihan teratas pada kategori aktif berdasarkan batas anggaran, genre musik atau skor tier, dan catatan kecocokan telinga.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Batas Anggaran (IDR)</label>
            <input type="number" id="adv-budget" value="2000000" step="100000" oninput="saveUIState(); renderAdvisor()" />
            <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:4px;">
              <button class="preset-btn" onclick="setBudget(300000)">≤ 300rb</button>
              <button class="preset-btn" onclick="setBudget(1000000)">≤ 1jt</button>
              <button class="preset-btn" onclick="setBudget(2500000)">≤ 2.5jt</button>
              <button class="preset-btn" onclick="setBudget(5000000)">≤ 5jt</button>
              <button class="preset-btn" onclick="setBudget(15000000)">≤ 15jt</button>
              <button class="preset-btn" onclick="setBudget(500000000)">Semua</button>
            </div>
          </div>
          <div class="control-group">
            <label>Urutkan Berdasarkan</label>
            <select id="adv-priority" onchange="saveUIState(); renderAdvisor()">
              <optgroup label="Penilaian &amp; Rasio Harga">
                <option value="consensus_val" selected>Skor Gabungan + Paling Layak Beli</option>
                <option value="value">Rasio Harga ke Kualitas Tertinggi</option>
                <option value="score">Skor Suara / Tier Tertinggi</option>
                <option value="lab">Kurva FR Paling Dekat Target</option>
              </optgroup>
              <optgroup label="Kecocokan Genre Musik (IEM)">
                <option value="genre_pop">Pop / Top 40</option>
                <option value="genre_rock">Rock / Metal / Alternative</option>
                <option value="genre_edm">EDM / Hip-Hop / R&amp;B</option>
                <option value="genre_jpop">J-Pop / K-Pop / Anisong</option>
                <option value="genre_acoustic">Acoustic / Ballad / Vokal</option>
                <option value="genre_classical">Jazz / Classical / Orchestra</option>
                <option value="genre_gaming">Gaming Kompetitif (FPS)</option>
              </optgroup>
            </select>
          </div>
          <div class="control-group">
            <label>Sumber Data</label>
            <select id="adv-source" onchange="saveUIState(); renderAdvisor()">
              <option value="ALL">Semua Sumber ({total_count_fmt})</option>
              <option value="MULTI">Terverifikasi ≥2 Sumber ({multi_count})</option>
              <option value="TRI">Cocok di Kitab + CSI + ATech (39)</option>
              <option value="LIVE">Harga Pasar ID / Terverifikasi</option>
              <option value="ATECH">Data Pengukuran ATechReviews (348)</option>
              <option value="CSI">Data Pengukuran CSI-Zone (193)</option>
              <option value="KITAB">Kitab Audio Fernanda Gunsan</option>
            </select>
          </div>
          <div class="control-group" style="min-width:240px;">
            <label>Filter Kenyamanan Telinga (IEM)</label>
            <div style="display:flex;flex-direction:column;gap:6px;padding:4px 0;font-size:0.79rem;">
              <label style="display:flex;align-items:center;gap:6px;text-transform:none;color:var(--text);cursor:pointer;font-weight:500;">
                <input type="checkbox" id="fit-antisib" onchange="saveUIState(); renderAdvisor()" /> Sensitif treble (hindari puncak sibilance &gt; 5,5 dB)
              </label>
              <label style="display:flex;align-items:center;gap:6px;text-transform:none;color:var(--text);cursor:pointer;font-weight:500;">
                <input type="checkbox" id="fit-smallear" onchange="saveUIState(); renderAdvisor()" /> Lubang telinga kecil (hindari nozzle besar)
              </label>
            </div>
          </div>
        </div>
        <div id="advisor-note"></div>
        <div class="grid-3" id="advisor-results"></div>
      </div>
    </section>

    <!-- TAB 1B: CEK HARGA WORTH IT & PERBANDINGAN PROMO MULTI-SLOT -->
    <section id="tab-dealcheck" class="tab-panel">
      <div class="page-header">
        <h1>Cek Harga Promo &amp; Bandingkan Worth It</h1>
        <p>Masukkan 2, 3, atau lebih produk dengan harga promo yang Anda dapat secara bersamaan. Setiap kandidat langsung dicek kelayakan harganya dan dibandingkan berdampingan.</p>
      </div>

      <div class="card">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px;margin-bottom:14px;">
          <div class="control-group" style="max-width:340px;">
            <label>Acuan Penilaian</label>
            <select id="deal-goal" onchange="saveUIState(); renderDealCheck()">
              <option value="balanced">Seimbang (Kualitas + Rasio Harga)</option>
              <option value="best_value">Paling Hemat / Giant Killer</option>
              <option value="pure_sound">Kualitas Suara Murni</option>
              <option value="genre_pop">Genre: Pop / Top 40</option>
              <option value="genre_rock">Genre: Rock / Metal</option>
              <option value="genre_edm">Genre: EDM / Hip-Hop</option>
              <option value="genre_jpop">Genre: J-Pop / K-Pop / Anisong</option>
              <option value="genre_acoustic">Genre: Acoustic / Vokal</option>
              <option value="genre_classical">Genre: Jazz / Classical</option>
              <option value="genre_gaming">Kebutuhan: Gaming FPS</option>
            </select>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <button class="btn-sm btn-primary" style="padding:7px 14px;font-size:0.8rem;" onclick="addDealSlot()">+ Tambah Slot Pembanding</button>
            <button class="btn-sm" style="padding:7px 14px;font-size:0.8rem;" onclick="sendDealsToHeadToHead()">Adu di Bandingkan Produk</button>
            <button class="btn-sm" style="padding:7px 14px;font-size:0.8rem;" onclick="copyShareUrl('dealcheck')">Salin Link</button>
            <button class="btn-sm" style="padding:7px 14px;font-size:0.8rem;" onclick="resetDealSlots()">Kosongkan Semua</button>
          </div>
        </div>
        <div class="grid-3" id="deal-slots-grid"></div>
      </div>

      <div class="card">
        <h2>Hasil Evaluasi Worth It &amp; Perbandingan Masing-Masing</h2>
        <p class="card-desc">Setiap produk dihitung status kelayakan harganya tepat pada angka promo yang Anda ketik di atas, lalu diurutkan dari skor terbaik.</p>
        <div id="deal-winner-box" style="margin-bottom:16px;"></div>
        <div class="compare-grid" id="deal-cards-grid" style="margin-top:0;margin-bottom:18px;"></div>
        <div id="deal-matrix-wrap" style="margin-bottom:18px;"></div>
        <div class="grid-2" style="margin-bottom:0;">
          <div class="brief-box">
            <h3>Peta Harga Promo vs Skor Kualitas</h3>
            <div id="chart-deal-compare" style="height:320px;"></div>
          </div>
          <div class="brief-box">
            <h3>Perbandingan Kurva FR Kandidat Promo</h3>
            <div id="chart-deal-fr" style="height:320px;"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- TAB 1C: PENCARI JALUR UPGRADE -->
    <section id="tab-upgrade" class="tab-panel">
      <div class="page-header">
        <h1>Pencari Jalur Upgrade (Naik Kelas Tanpa Salah Beli)</h1>
        <p>Pilih IEM yang sedang Anda gunakan sekarang dan batas dana upgrade. Sistem akan memisahkan rekomendasi menjadi jalur searah (karakter mirip, teknis naik) dan alternatif kontras.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group" style="flex:2;min-width:230px;">
            <label>IEM yang Dipakai Sekarang <span id="upg-cnt-label" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="upg-search" placeholder="Cari IEM sekarang (misal: Chu 2, Waner, Wyvern)..." oninput="filterUpgBaseList()" style="margin-bottom:4px;" />
            <select id="upg-select" onchange="saveUIState(); renderUpgradePath()"></select>
          </div>
          <div class="control-group">
            <label>Batas Dana Upgrade (IDR)</label>
            <input type="number" id="upg-budget" value="1500000" step="100000" oninput="saveUIState(); renderUpgradePath()" />
            <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:4px;">
              <button class="preset-btn" onclick="setUpgBudget(500000)">≤ 500rb</button>
              <button class="preset-btn" onclick="setUpgBudget(1000000)">≤ 1jt</button>
              <button class="preset-btn" onclick="setUpgBudget(2500000)">≤ 2.5jt</button>
              <button class="preset-btn" onclick="setUpgBudget(5000000)">≤ 5jt</button>
              <button class="preset-btn" onclick="setUpgBudget(500000000)">Semua</button>
            </div>
          </div>
          <div class="control-group">
            <label>Arah Perubahan Suara</label>
            <select id="upg-taste" onchange="saveUIState(); renderUpgradePath()">
              <option value="all">Tampilkan Searah &amp; Kontras</option>
              <option value="bassier">Ingin Bass Lebih Nendang</option>
              <option value="warmer">Ingin Lebih Hangat &amp; Vokal Tebal</option>
              <option value="cleaner">Ingin Lebih Jernih &amp; Detail</option>
            </select>
          </div>
          <div class="control-group" style="flex:0 0 auto;">
            <button class="btn-sm btn-primary" style="padding:8px 14px;font-size:0.8rem;" onclick="copyShareUrl('upgrade')">Salin Link Upgrade</button>
          </div>
        </div>
        <div id="upg-base-info" style="margin-bottom:16px;"></div>
        <div class="grid-2">
          <div>
            <h2 style="font-size:0.96rem;margin-bottom:4px;">Jalur Searah (Tuning Paling Mirip, Kelas Naik)</h2>
            <p class="card-desc">Kemiripan kurva frekuensi dihitung dari selisih dB terhadap IEM Anda sekarang.</p>
            <div id="upg-similar-cards" style="display:flex;flex-direction:column;gap:10px;"></div>
          </div>
          <div>
            <h2 style="font-size:0.96rem;margin-bottom:4px;">Alternatif Kontras (Coba Warna Suara Baru)</h2>
            <p class="card-desc">Kandidat skor tinggi di anggaran Anda dengan karakter tuning yang berbeda.</p>
            <div id="upg-contrast-cards" style="display:flex;flex-direction:column;gap:10px;"></div>
          </div>
        </div>
        <div style="margin-top:18px;">
          <h2 style="font-size:0.95rem;margin-bottom:6px;">Kurva FR: IEM Sekarang vs Rekomendasi Upgrade Searah #1</h2>
          <div id="chart-upg-fr" style="height:330px;"></div>
        </div>
      </div>
    </section>

    <!-- TAB 2: PILIHAN PER GENRE -->
    <section id="tab-genres" class="tab-panel">
      <div class="page-header">
        <h1>Pilihan IEM Berdasarkan Genre Lagu</h1>
        <p>Pemeringkatan dihitung dari bentuk kurva frekuensi tiap IEM, mencakup porsi sub-bass 20–80 Hz, pukulan mid-bass, tonjolan vokal di 3 kHz, area sibilance 6 kHz, serta perpanjangan treble atas.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Batas Anggaran (IDR)</label>
            <input type="number" id="gen-budget" value="3000000" step="100000" oninput="saveUIState(); renderGenreMatrix()" />
            <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:4px;">
              <button class="preset-btn" onclick="setGenBudget(350000)">≤ 350rb</button>
              <button class="preset-btn" onclick="setGenBudget(1000000)">≤ 1jt</button>
              <button class="preset-btn" onclick="setGenBudget(3000000)">≤ 3jt</button>
              <button class="preset-btn" onclick="setGenBudget(7000000)">≤ 7jt</button>
              <button class="preset-btn" onclick="setGenBudget(500000000)">Semua</button>
            </div>
          </div>
        </div>
        <div class="grid-3" id="genre-matrix-cards"></div>
      </div>
    </section>

    <!-- TAB 3: SIMULASI PAKET -->
    <section id="tab-bundle" class="tab-panel">
      <div class="page-header">
        <h1>Simulasi Paket Setup (IEM, Dongle DAC, dan Eartips)</h1>
        <p>Masukkan total dana yang Anda siapkan. Pembagian anggaran mengutamakan porsi terbesar untuk IEM (sekitar 75 persen), sisanya dialokasikan ke dongle DAC dan eartips agar perubahan suaranya paling terasa.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Total Dana Paket (IDR)</label>
            <input type="number" id="bnd-budget" value="1000000" step="50000" oninput="saveUIState(); renderBundle()" />
            <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:4px;">
              <button class="preset-btn" onclick="setBundleBudget(350000)">350rb</button>
              <button class="preset-btn" onclick="setBundleBudget(500000)">500rb</button>
              <button class="preset-btn" onclick="setBundleBudget(1000000)">1 Juta</button>
              <button class="preset-btn" onclick="setBundleBudget(2000000)">2 Juta</button>
              <button class="preset-btn" onclick="setBundleBudget(5000000)">5 Juta</button>
              <button class="preset-btn" onclick="setBundleBudget(10000000)">10 Juta</button>
            </div>
          </div>
          <div class="control-group">
            <label>Genre Utama</label>
            <select id="bnd-genre" onchange="saveUIState(); renderBundle()">
              <option value="consensus">Serba Bisa (Seimbang)</option>
              <option value="genre_pop">Pop / Top 40</option>
              <option value="genre_rock">Rock / Metal</option>
              <option value="genre_edm">EDM / Hip-Hop</option>
              <option value="genre_jpop">J-Pop / K-Pop / Anisong</option>
              <option value="genre_acoustic">Acoustic / Ballad / Vokal</option>
              <option value="genre_classical">Jazz / Classical</option>
              <option value="genre_gaming">Gaming Kompetitif (FPS)</option>
            </select>
          </div>
          <div class="control-group">
            <label>Butuh Dongle DAC?</label>
            <select id="bnd-dac" onchange="saveUIState(); renderBundle()">
              <option value="YES">Ya, sertakan dongle DAC</option>
              <option value="NO">Tidak perlu (sudah ada atau pakai jack 3,5 mm)</option>
            </select>
          </div>
        </div>
        <div class="grid-3" id="bundle-results"></div>
      </div>
    </section>

    <!-- TAB 4: KOMUNITAS TAI -->
    <section id="tab-community" class="tab-panel">
      <div class="page-header">
        <h1>Catatan Komunitas Tongkrongan Audio Indonesia (TAI)</h1>
        <p>Rangkuman pendapat yang paling sering muncul di kalangan penghobi audio lokal, mulai dari pilihan aman per rentang harga sampai keluhan soal ukuran nozzle dan kendala perawatan.</p>
      </div>
      <div class="grid-2" id="tai-community-boxes"></div>
    </section>

    <!-- TAB 5: BANDINGKAN PRODUK -->
    <section id="tab-compare" class="tab-panel">
      <div class="page-header">
        <h1>Perbandingan Langsung Antar Produk</h1>
        <p>Pilih dua sampai empat produk untuk dibandingkan berdampingan. Tabel di bawah mencatat 28 parameter sekaligus, mencakup skor dari lima sumber data, kurva pengukuran FR, serta perkiraan kecocokan genre.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Produk 1 <span id="cmp-cnt-1" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-1" placeholder="Ketik nama produk 1..." oninput="filterCompareSlot(1)" style="margin-bottom:4px;" />
            <select id="cmp-1" onchange="updateCompare(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>Produk 2 <span id="cmp-cnt-2" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-2" placeholder="Ketik nama produk 2..." oninput="filterCompareSlot(2)" style="margin-bottom:4px;" />
            <select id="cmp-2" onchange="updateCompare(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>Produk 3 (Opsional) <span id="cmp-cnt-3" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-3" placeholder="Ketik nama produk 3..." oninput="filterCompareSlot(3)" style="margin-bottom:4px;" />
            <select id="cmp-3" onchange="updateCompare(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>Produk 4 (Opsional) <span id="cmp-cnt-4" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-4" placeholder="Ketik nama produk 4..." oninput="filterCompareSlot(4)" style="margin-bottom:4px;" />
            <select id="cmp-4" onchange="updateCompare(); saveUIState()"></select>
          </div>
          <div class="control-group" style="min-width:210px;">
            <label>Acuan Penilaian</label>
            <select id="cmp-goal" onchange="updateCompare(); saveUIState()">
              <option value="balanced">Seimbang (60% suara + 40% rasio harga)</option>
              <option value="pure_sound">Kualitas suara saja</option>
              <option value="best_value">Paling hemat terhadap performa</option>
              <option value="genre_pop">Genre: Pop / Top 40</option>
              <option value="genre_rock">Genre: Rock / Metal</option>
              <option value="genre_edm">Genre: EDM / Hip-Hop</option>
              <option value="genre_jpop">Genre: J-Pop / K-Pop / Anisong</option>
              <option value="genre_acoustic">Genre: Acoustic / Vokal</option>
              <option value="genre_classical">Genre: Jazz / Classical</option>
              <option value="genre_gaming">Kebutuhan: Gaming FPS</option>
            </select>
          </div>
          <div class="control-group" style="flex:0 0 auto;">
            <button class="btn-sm btn-primary" style="padding:8px 12px;font-size:0.78rem;" onclick="copyShareUrl('compare')">Salin Link Perbandingan</button>
          </div>
        </div>

        <div id="h2h-verdict-box" style="margin-bottom:18px;"></div>

        <div class="grid-3">
          <div class="brief-box">
            <h3>Profil Suara (Radar)</h3>
            <div id="radar-compare" style="height: 330px;"></div>
          </div>
          <div class="brief-box">
            <h3>Kurva Pengukuran FR</h3>
            <div id="h2h-fr-chart" style="height: 330px;"></div>
          </div>
          <div class="brief-box">
            <h3>Skor Tiap Sumber</h3>
            <div id="bar-compare-price" style="height: 330px;"></div>
          </div>
        </div>

        <div id="h2h-table-wrap" style="margin-top:18px;margin-bottom:18px;"></div>
        <div class="compare-grid" id="compare-cards"></div>
      </div>
    </section>

    <!-- TAB 6: GRAFIK FR SQUIGLINK -->
    <section id="tab-squig" class="tab-panel">
      <div class="page-header">
        <h1>Grafik Frequency Response ({fr_count} Kurva CSI-Zone &amp; ATechReviews)</h1>
        <p>Tumpuk hingga empat kurva pengukuran REW yang disamakan pada titik 1 kHz = 0 dB. Garis putus-putus abu-abu menunjukkan kurva acuan Harman/Balanced.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Model 1 <span id="sq-cnt-1" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-1" placeholder="Cari model 1 (misal: Cai Wenji)..." oninput="filterSquigSlot(1)" style="margin-bottom:4px;" />
            <select id="sq-1" onchange="updateSquigChart(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>Model 2 <span id="sq-cnt-2" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-2" placeholder="Cari model 2..." oninput="filterSquigSlot(2)" style="margin-bottom:4px;" />
            <select id="sq-2" onchange="updateSquigChart(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>Model 3 (Opsional) <span id="sq-cnt-3" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-3" placeholder="Cari model 3..." oninput="filterSquigSlot(3)" style="margin-bottom:4px;" />
            <select id="sq-3" onchange="updateSquigChart(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>Model 4 (Opsional) <span id="sq-cnt-4" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-4" placeholder="Cari model 4..." oninput="filterSquigSlot(4)" style="margin-bottom:4px;" />
            <select id="sq-4" onchange="updateSquigChart(); saveUIState()"></select>
          </div>
          <div class="control-group" style="flex:0 0 auto;">
            <button class="btn-sm btn-primary" style="padding:8px 12px;font-size:0.78rem;" onclick="copyShareUrl('squig')">Salin Link Grafik</button>
          </div>
        </div>
        <div id="chart-fr-squig" style="height: 430px;"></div>
        <div class="compare-grid" id="squig-cards"></div>
      </div>

      <div class="grid-2">
        <div class="card">
          <h2>Harga Lama vs Harga Pasar Saat Ini</h2>
          <p class="card-desc">Titik di bawah garis diagonal berarti harga pasarnya turun dibanding catatan spreadsheet lama.</p>
          <div id="chart-val-price" style="height: 340px;"></div>
        </div>
        <div class="card">
          <h2>Skor Ulasan vs Skor Kurva FR</h2>
          <p class="card-desc">Perbandingan penilaian dengar subjektif dari Kitab Audio terhadap kedekatan kurva FR ke target.</p>
          <div id="chart-val-score" style="height: 340px;"></div>
        </div>
      </div>

      <div class="card">
        <h2>Daftar Produk yang Cocok di Pengukuran Lab</h2>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Produk</th>
                <th>Sumber</th>
                <th>Harga Lama</th>
                <th title="Harga riil toko Indonesia terbaru atau estimasi landed">Harga Pasar</th>
                <th>Selisih</th>
                <th title="Skor gabungan tertimbang 0-10 dari 5 sumber">Gabungan</th>
                <th title="Kedekatan kurva FR ke target Harman/Balanced (semakin kecil dB semakin dekat)">Skor FR (RMSE)</th>
                <th title="Level boost sub-bass (20-80Hz), pinna/vokal (3kHz), dan puncak sibilance (6kHz)">Sub / Pinna / Sib.</th>
                <th>Karakter</th>
                <th>Tautan</th>
              </tr>
            </thead>
            <tbody id="tbody-validated"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 7: SIMULASI EQ -->
    <section id="tab-autoeq" class="tab-panel">
      <div class="page-header">
        <h1>Simulasi Parametric EQ</h1>
        <p>Bandingkan selisih kurva frekuensi antara IEM yang Anda punya dengan IEM incaran. Sistem akan menghitung estimasi koreksi 6 band PEQ yang dapat disalin ke Wavelet, Poweramp EQ, atau Peace APO.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>IEM Sumber (Yang Di-EQ) <span id="eq-cnt-src" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="eq-search-src" placeholder="Cari IEM sumber (misal: Cai Wenji, Chu 2)..." oninput="filterEqSlot('src')" style="margin-bottom:4px;" />
            <select id="eq-src" onchange="updateAutoEQ(); saveUIState()"></select>
          </div>
          <div class="control-group">
            <label>IEM Target (Acuan Suara) <span id="eq-cnt-tgt" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="eq-search-tgt" placeholder="Cari IEM target (misal: Hype 4, Monarch)..." oninput="filterEqSlot('tgt')" style="margin-bottom:4px;" />
            <select id="eq-tgt" onchange="updateAutoEQ(); saveUIState()"></select>
          </div>
          <div class="control-group" style="flex:0 0 auto;">
            <button class="btn-sm btn-primary" style="padding:8px 12px;font-size:0.78rem;" onclick="copyShareUrl('autoeq')">Salin Link EQ</button>
          </div>
        </div>
        <div id="eq-summary-box" style="margin-bottom:16px;"></div>
        <div class="grid-2">
          <div>
            <h2 style="font-size:0.92rem;margin-bottom:8px;">Perbandingan Kurva FR</h2>
            <div id="chart-eq-compare" style="height: 350px;"></div>
          </div>
          <div>
            <h2 style="font-size:0.92rem;margin-bottom:8px;">Selisih Koreksi per Frekuensi (dB)</h2>
            <div id="chart-eq-delta" style="height: 350px;"></div>
          </div>
        </div>
        <div id="eq-peq-table" style="margin-top:16px;"></div>
      </div>
    </section>

    <!-- TAB 8: PILIHAN UTAMA -->
    <section id="tab-leaders" class="tab-panel">
      <div class="page-header">
        <h1>Pilihan Utama per Kategori (<span class="active-cat-label">Semua</span>)</h1>
        <p>Setiap jenis perangkat (IEM, Headphone, Speaker, DAC/Amp, TWS, Mikrofon, Eartips, Kabel, Charger) dipisahkan dalam kelompoknya sendiri agar tidak tercampur.</p>
      </div>
      <div class="grid-3" id="best-iem-matrix"></div>
      <div class="grid-2">
        <div class="card">
          <h2 id="chart-gk-title">10 Produk Paling Layak Beli (<span class="active-cat-label">Semua</span>)</h2>
          <p class="card-desc" id="chart-gk-desc">Diurutkan berdasarkan selisih skor di atas rata-rata kelas harganya (value residual).</p>
          <div id="chart-gk-top" style="height: 380px;"></div>
        </div>
        <div class="card">
          <h2 id="chart-score-title">10 Skor Gabungan Tertinggi (<span class="active-cat-label">Semua</span>)</h2>
          <p class="card-desc" id="chart-score-desc">Produk dengan nilai rata-rata tertinggi lintas sumber ulasan dan pengukuran.</p>
          <div id="chart-score-top" style="height: 380px;"></div>
        </div>
      </div>
    </section>

    <!-- TAB 9: CEK HARGA GORENGAN & ALTERNATIF -->
    <section id="tab-gorengan" class="tab-panel">
      <div class="page-header">
        <h1>Cek Harga Gorengan &amp; Rekomendasi Pengganti (<span class="active-cat-label">Semua</span>)</h1>
        <p>Deteksi produk yang harganya melonjak jauh di atas catatan acuan atau kemahalan dibanding performa kelas harganya, lengkap dengan alternatif pengganti pada kategori yang sama.</p>
      </div>

      <div class="card">
        <h2>Simulasi Cek Harga Toko</h2>
        <p class="card-desc">Temukan harga tinggi di toko online? Masukkan di sini untuk memeriksa selisihnya sekaligus melihat tiga pengganti yang lebih sepadan.</p>
        <div class="controls">
          <div class="control-group" style="flex:2;">
            <label>Cari Produk</label>
            <input type="text" id="gor-sim-search" placeholder="Ketik nama produk..." oninput="filterGorSimList()" style="margin-bottom:4px;" />
            <select id="gor-sim-select" onchange="onGorSimSelect()"></select>
          </div>
          <div class="control-group">
            <label>Harga yang Anda Temukan (IDR)</label>
            <input type="number" id="gor-sim-price" placeholder="misal: 550000" step="10000" />
          </div>
          <div class="control-group" style="flex:0 0 auto;flex-direction:row;align-items:flex-end;gap:6px;">
            <button class="btn-sm btn-primary" style="padding:8px 14px;font-size:0.8rem;" onclick="runGorSim(false)">Cek Alternatif</button>
            <button class="btn-sm" style="padding:8px 12px;font-size:0.8rem;" onclick="runGorSim(true)">Simpan Harga Baru</button>
          </div>
        </div>
        <div id="gor-sim-result"></div>
      </div>

      <div class="card">
        <h2>Daftar Produk Terindikasi Harga Gorengan (<span class="active-cat-label">Semua</span>)</h2>
        <p class="card-desc">Kriteria otomatis: harga pasar naik minimal 18% dari harga lama, atau value residual di bawah minus 0,65 pada regresi kategori masing-masing.</p>
        <div class="controls">
          <div class="control-group">
            <label>Filter Indikasi</label>
            <select id="gor-mode" onchange="saveUIState(); renderGorengan()">
              <option value="ALL">Semua Indikasi Gorengan</option>
              <option value="HIKE">Kenaikan Harga ≥ 18%</option>
              <option value="OVERPRICE">Overprice / Residual ≤ -0,65</option>
            </select>
          </div>
          <div class="control-group">
            <label>Cari di Daftar Ini</label>
            <input type="text" id="gor-search" placeholder="Nama produk atau kategori..." oninput="saveUIState(); renderGorengan()" />
          </div>
        </div>
        <div class="grid-2" id="gorengan-list"></div>
      </div>
    </section>

    <!-- TAB 10: PETA HARGA -->
    <section id="tab-market" class="tab-panel">
      <div class="page-header">
        <h1>Peta Harga &amp; Catatan Pasar</h1>
        <p>Gambaran sebaran harga, laju kenaikan kualitas suara terhadap harga (diminishing returns), serta komposisi produk per sub-kategori.</p>
      </div>
      <div class="grid-3" id="analyst-briefs"></div>
      <div class="grid-2">
        <div class="card">
          <h2>Sebaran Antar Kategori</h2>
          <p class="card-desc">Jumlah produk dan median harga pasar (dalam juta rupiah) pada tiap kategori.</p>
          <div id="chart-cat-overview" style="height: 350px;"></div>
        </div>
        <div class="card">
          <h2>Harga Pasar vs Skor Gabungan (<span class="active-cat-label">Semua</span>)</h2>
          <p class="card-desc">Sumbu mendatar menggunakan skala logaritmik agar rentang 100 ribu hingga puluhan juta mudah dibaca.</p>
          <div id="chart-scatter" style="height: 350px;"></div>
        </div>
      </div>
      <div class="grid-2">
        <div class="card">
          <h2>Distribusi Kelas Harga (<span class="active-cat-label">Semua</span>)</h2>
          <div id="chart-brackets" style="height: 350px;"></div>
        </div>
        <div class="card">
          <h2>Jumlah Produk per Sub-Kategori (<span class="active-cat-label">Semua</span>)</h2>
          <div id="chart-subcats" style="height: 350px;"></div>
        </div>
      </div>
    </section>

    <!-- TAB 11: DAFTAR LENGKAP -->
    <section id="tab-explorer" class="tab-panel">
      <div class="page-header">
        <h1>Daftar Produk Lengkap (<span class="active-cat-label">Semua</span>)</h1>
        <p>Cari dan urutkan seluruh {total_count_fmt} produk. Klik nama produk untuk melihat rincian lengkap atau mengubah harganya jika Anda menemukan harga terbaru di toko.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Kata Kunci</label>
            <input type="text" id="f-search" placeholder="Nama produk, spesifikasi, atau genre..." oninput="saveUIState(); renderTable()" />
          </div>
          <div class="control-group">
            <label>Kelas Tier</label>
            <select id="f-tier" onchange="saveUIState(); renderTable()">
              <option value="ALL">Semua Tier</option>
              <option value="S-Tier">S-Tier</option>
              <option value="A-Tier">A-Tier</option>
              <option value="B-Tier">B-Tier</option>
              <option value="C-Tier">C-Tier</option>
              <option value="D/E-Tier">D/E-Tier</option>
            </select>
          </div>
          <div class="control-group">
            <label>Sumber Data</label>
            <select id="f-lab" onchange="saveUIState(); renderTable()">
              <option value="ALL">Semua Sumber ({total_count_fmt})</option>
              <option value="MULTI">Terverifikasi ≥2 Sumber ({multi_count})</option>
              <option value="TRI">Cocok di 3 Sumber Utama (39)</option>
              <option value="ATECH">Ada di ATechReviews (348)</option>
              <option value="CSI">Ada di CSI-Zone (193)</option>
              <option value="LIVE_P">Harga Pasar ID / Live</option>
              <option value="KITAB_ONLY">Kitab Audio Saja</option>
            </select>
          </div>
          <div class="control-group">
            <label>Genre Cocok</label>
            <select id="f-genre" onchange="saveUIState(); renderTable()">
              <option value="ALL">Semua Genre</option>
              <option value="Pop">Pop / Top 40</option>
              <option value="Rock">Rock / Metal</option>
              <option value="EDM">EDM / Hip-Hop</option>
              <option value="J-Pop">J-Pop / K-Pop / Anisong</option>
              <option value="Acoustic">Acoustic / Vokal</option>
              <option value="Jazz">Jazz / Classical</option>
              <option value="Competitive">Gaming Kompetitif</option>
            </select>
          </div>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th onclick="sortTable('name')">Produk</th>
                <th onclick="sortTable('source')">Sumber</th>
                <th onclick="sortTable('tier')" title="Kelas peringkat produk dari S (teratas) sampai D/E">Tier</th>
                <th onclick="sortTable('price')" title="Harga riil hasil pemantauan toko Indonesia atau estimasi global + pajak">Harga Pasar</th>
                <th onclick="sortTable('consensus')" title="Skor rata-rata tertimbang dari hingga 5 sumber independen (0-10)">Skor</th>
                <th onclick="sortTable('lab_score')" title="Kedekatan kurva pengukuran FR terhadap target Harman/Balanced (0-10)">Lab FR</th>
                <th onclick="sortTable('residual')" title="Selisih skor aktual dibanding rata-rata produk seharga; angka positif (+) berarti jauh melebihi ekspektasi harga">Residual</th>
                <th>Genre Cocok</th>
                <th>Aksi</th>
              </tr>
            </thead>
            <tbody id="tbody-all"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 12: DAFTAR SIMPAN -->
    <section id="tab-wishlist" class="tab-panel">
      <div class="page-header">
        <h1>Daftar Simpan &amp; Ekspor</h1>
        <p>Kumpulkan beberapa kandidat yang ingin Anda pertimbangkan, lalu bandingkan langsung, unduh ke format CSV/PDF, atau cadangkan seluruh catatan pribadi Anda ke file JSON.</p>
      </div>
      <div class="card">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:16px;">
          <div>
            <div style="font-size:0.78rem;color:var(--muted);">Perkiraan Total (<span id="wish-total-items">0</span> produk)</div>
            <div style="font-size:1.4rem;font-weight:700;color:var(--text);" id="wish-total-price">Rp 0</div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="btn-sm btn-primary" onclick="compareWishlist()" style="padding:7px 14px;font-size:0.8rem;">Bandingkan (Maks 4)</button>
            <button class="btn-sm" onclick="exportWishlistCSV()" style="padding:7px 14px;font-size:0.8rem;">Unduh CSV</button>
            <button class="btn-sm" onclick="window.print()" style="padding:7px 14px;font-size:0.8rem;">Cetak / PDF</button>
            <button class="btn-sm" onclick="exportBackupJSON()" style="padding:7px 14px;font-size:0.8rem;">Ekspor Backup JSON</button>
            <button class="btn-sm" onclick="triggerImportBackup()" style="padding:7px 14px;font-size:0.8rem;">Impor Backup JSON</button>
            <button class="btn-sm" onclick="clearWishlist()" style="padding:7px 14px;font-size:0.8rem;">Kosongkan</button>
          </div>
        </div>
        <div class="grid-3" id="wishlist-cards"></div>
      </div>
    </section>
  </main>
</div>

<!-- MODAL KAMUS ISTILAH AUDIO -->
<div class="modal-bg" id="glossary-modal" onclick="if(event.target===this) closeGlossary()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:14px;border-bottom:1px solid var(--border);padding-bottom:12px;">
      <div>
        <h2 style="color:var(--text);font-size:1.15rem;font-weight:700;">Kamus Istilah &amp; Cara Baca Data</h2>
        <p style="color:var(--muted);font-size:0.8rem;margin-top:2px;">Penjelasan singkat istilah yang muncul di grafik, tabel, dan rekomendasi.</p>
      </div>
      <button class="btn-sm" onclick="closeGlossary()">Tutup</button>
    </div>
    <div style="display:flex;flex-direction:column;gap:10px;font-size:0.82rem;">
      <div class="note-box" style="margin-bottom:0;"><strong>Skor Gabungan (Consensus Score, 0–10):</strong> Rata-rata tertimbang dari ulasan Kitab Audio, pengukuran kurva FR (CSI-Zone &amp; ATechReviews), konsensus pengulas global (Soundmeow), dan sentimen komunitas lokal (TAI).</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Value Residual:</strong> Selisih antara skor aktual suatu produk dan rata-rata skor produk lain di rentang harga yang sama. Angka positif (misal +1,50) berarti kualitasnya melampaui ekspektasi harganya.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Kurva FR (Frequency Response):</strong> Peta keras-pelannya suara dari frekuensi paling rendah (bass, 20 Hz) sampai paling tinggi (treble, 18 kHz), dinormalisasi pada 1 kHz = 0 dB.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Deviasi Target RMSE (dB):</strong> Rata-rata jarak kurva FR terhadap acuan Harman/Balanced. Angka lebih kecil (misal 2,1 dB dibanding 4,5 dB) menandakan keseimbangan tonal yang lebih dekat ke standar referensi.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Sub-Bass (20–80 Hz) vs Mid-Bass (80–250 Hz):</strong> Sub-bass menghasilkan getaran rendah yang dalam, sedangkan mid-bass memberi pukulan drum dan ketebalan suara.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Upper-Mid / Pinna Gain (1,5–4 kHz):</strong> Area yang menentukan kejelasan vokal dan gitar. Terlalu rendah membuat vokal terasa mendem; terlalu tinggi membuat vokal terasa meneriaki telinga.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Sibilance Peak (5–8,5 kHz):</strong> Puncak suara desis huruf "s" atau "c". Bagi telinga yang sensitif, angka di bawah +5,5 dB umumnya jauh lebih aman untuk sesi dengar lama.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Parametric EQ (PEQ) &amp; Preamp:</strong> Filter penyesuaian tonal pada aplikasi seperti Wavelet, Poweramp EQ, atau Peace APO. Nilai Preamp minus dipasang agar suara tidak pecah saat ada frekuensi yang dinaikkan.</div>
      <div class="note-box" style="margin-bottom:0;"><strong>Harga Gorengan &amp; Patokan Barang Bekas:</strong> Harga baru dianggap kemahalan bila naik 18% ke atas dari harga acuan wajarnya. Untuk barang bekas, kisaran aman umumnya 60%–75% dari harga baru; bila sudah di atas 85% harga baru, lebih aman membeli unit baru bergaransi.</div>
    </div>
  </div>
</div>

<!-- MODAL TAMBAH PRODUK SENDIRI -->
<div class="modal-bg" id="add-product-modal" onclick="if(event.target===this) closeAddProductModal()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:14px;border-bottom:1px solid var(--border);padding-bottom:12px;">
      <div>
        <h2 style="color:var(--text);font-size:1.15rem;font-weight:700;">Tambah Produk Sendiri ke Katalog</h2>
        <p style="color:var(--muted);font-size:0.8rem;margin-top:2px;">Data tersimpan di browser ini dan langsung bisa dibandingkan, dicek Worth It, atau dicek Harga Gorengan. Gunakan Ekspor JSON di sidebar bila ingin memindahkan ke perangkat lain.</p>
      </div>
      <button class="btn-sm" onclick="closeAddProductModal()">Tutup</button>
    </div>

    <div class="controls" style="margin-bottom:10px;">
      <div class="ctrl-group" style="flex:1 1 230px;">
        <label>Nama Produk (wajib)</label>
        <input type="text" id="cp-name" placeholder="Misal: Edifier R1280DB / Kefine Klean" style="width:100%;" />
      </div>
      <div class="ctrl-group">
        <label>Kategori</label>
        <select id="cp-cat">
          <option value="IEM">IEM</option>
          <option value="TWS & OWS">TWS &amp; OWS</option>
          <option value="Headphone & Headset">Headphone &amp; Headset</option>
          <option value="Speaker & Soundbar">Speaker &amp; Soundbar</option>
          <option value="DAC, Amp & DAP">DAC, Amp &amp; DAP</option>
          <option value="Mikrofon">Mikrofon</option>
          <option value="Eartips">Eartips</option>
          <option value="Kabel">Kabel</option>
          <option value="Charger">Charger</option>
        </select>
      </div>
      <div class="ctrl-group">
        <label>Subkategori / Tipe</label>
        <input type="text" id="cp-sheet" placeholder="Misal: Speaker Aktif / IEM" style="min-width:150px;" />
      </div>
      <div class="ctrl-group">
        <label>Harga Pasar (Rp)</label>
        <input type="number" id="cp-price" placeholder="1500000" min="0" step="10000" style="width:140px;" />
      </div>
      <div class="ctrl-group">
        <label>Skor Kualitas (1-10)</label>
        <input type="number" id="cp-score" placeholder="8.2" min="1" max="10" step="0.1" style="width:105px;" />
      </div>
      <div class="ctrl-group">
        <label>Tier</label>
        <select id="cp-tier">
          <option value="AUTO">Otomatis dari Skor</option>
          <option value="S">S-Tier</option>
          <option value="A">A-Tier</option>
          <option value="B">B-Tier</option>
          <option value="C">C-Tier</option>
          <option value="D">D-Tier</option>
        </select>
      </div>
      <div class="ctrl-group">
        <label>Karakter Suara</label>
        <select id="cp-tuning">
          <option value="">Netral / Standar</option>
          <option value="Harman / Balanced Natural">Harman / Balanced Natural</option>
          <option value="Warm / Basshead">Warm / Basshead</option>
          <option value="V-Shape / Energetic">V-Shape / Energetic</option>
          <option value="Bright / Vocal-Forward">Bright / Vocal-Forward</option>
          <option value="Neutral / Mild U-Shape">Neutral / Mild U-Shape</option>
        </select>
      </div>
      <div class="ctrl-group" style="flex:1 1 200px;">
        <label>Spesifikasi / Driver (opsional)</label>
        <input type="text" id="cp-specs" placeholder="Misal: 1DD + 2BA, 108dB/mW" style="width:100%;" />
      </div>
      <div class="ctrl-group" style="flex:1 1 200px;">
        <label>Link Toko / Referensi (opsional)</label>
        <input type="url" id="cp-url" placeholder="https://..." style="width:100%;" />
      </div>
      <div class="ctrl-group" style="flex:1 1 100%;">
        <label>Catatan / Ulasan Singkat (opsional)</label>
        <input type="text" id="cp-review" placeholder="Catatan singkat karakter suara atau pemakaian..." style="width:100%;" />
      </div>
    </div>

    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px;">
      <button class="btn-sm btn-primary" onclick="saveCustomProduct()">Simpan ke Katalog</button>
      <button class="btn-sm" onclick="resetCustomProductForm()">Reset Form</button>
    </div>

    <div style="border-top:1px solid var(--border);padding-top:12px;">
      <div style="font-weight:700;font-size:0.86rem;margin-bottom:8px;">Daftar Produk Tambahan Kamu</div>
      <div id="custom-products-list" style="display:flex;flex-direction:column;gap:8px;font-size:0.81rem;"></div>
    </div>
  </div>
</div>

<!-- MODAL DETAIL -->
<div class="modal-bg" id="detail-modal" onclick="if(event.target===this) closeModal()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:14px;border-bottom:1px solid var(--border);padding-bottom:12px;">
      <div>
        <h2 id="m-title" style="color:var(--text);font-size:1.18rem;font-weight:700;"></h2>
        <p id="m-sub" style="color:var(--muted);font-size:0.81rem;margin-top:2px;"></p>
      </div>
      <button class="btn-sm" onclick="closeModal()">Tutup</button>
    </div>
    <div id="m-body" style="font-size:0.84rem;display:flex;flex-direction:column;gap:10px;"></div>
  </div>
</div>

<script>
const ALL_DATA = {data_json};
const SUMMARY = {summary_json};
const SQUIG = {squig_json};
const TAI_DATA = {tai_json};
const CATS = ['ALL', 'IEM', 'TWS & OWS', 'Headphone & Headset', 'Speaker & Soundbar', 'DAC, Amp & DAP', 'Mikrofon', 'Eartips', 'Kabel', 'Charger'];
const SHORT_CAT = {{
  'IEM': 'IEM',
  'TWS & OWS': 'TWS',
  'Headphone & Headset': 'Headphone',
  'Speaker & Soundbar': 'Speaker',
  'DAC, Amp & DAP': 'DAC',
  'Mikrofon': 'Mikrofon',
  'Eartips': 'Eartips',
  'Kabel': 'Kabel',
  'Charger': 'Charger'
}};
const UI_STATE_KEY = 'katalog_audio_ui_state_v1';

// Snapshot original price metrics before overrides so resetCustomPrice never needs reload
ALL_DATA.forEach(d => {{
  d.orig_price = d.price;
  d.orig_price_source = d.price_source;
  d.orig_price_bracket = d.price_bracket;
  d.orig_price_diff_pct = d.price_diff_pct;
  d.orig_predicted = d.predicted;
  d.orig_residual = d.residual;
}});

let activeCat = 'ALL';
let activeSubcat = 'ALL';
let activeTabId = 'advisor';
let sortKey = 'consensus', sortAsc = false;
let cmpPool = [];
let isRestoring = true;

const fmtIDR = v => v == null ? '-' : 'Rp ' + Math.round(v).toLocaleString('id-ID');
const tierClass = g => g.startsWith('S') ? 'tier-S' : g.startsWith('A') ? 'tier-A' : g.startsWith('B') ? 'tier-B' : g.startsWith('C') ? 'tier-C' : 'tier-D';
const median = arr => {{
  if (!arr.length) return null;
  const s = [...arr].sort((a,b) => a-b);
  const m = Math.floor(s.length/2);
  return s.length % 2 ? s[m] : (s[m-1]+s[m])/2;
}};

function tierRankScore(tier) {{
  const t = String(tier || '-').trim().toUpperCase();
  if (!t || t === '-') return 0;
  if (t.startsWith('SSS')) return 9.8;
  if (t.startsWith('SS')) return 9.4;
  if (t === 'S+++' || t === 'S++') return 9.1;
  if (t.startsWith('S+')) return 8.8;
  if (t.startsWith('S-')) return 8.2;
  if (t.startsWith('S')) return 8.5;
  if (t.startsWith('A+')) return 7.9;
  if (t.startsWith('A-')) return 7.3;
  if (t.startsWith('A')) return 7.6;
  if (t.startsWith('B+')) return 6.9;
  if (t.startsWith('B-')) return 6.2;
  if (t.startsWith('B')) return 6.5;
  if (t.startsWith('C+')) return 5.7;
  if (t.startsWith('C-')) return 5.0;
  if (t.startsWith('C')) return 5.3;
  if (t.startsWith('D')) return 4.5;
  if (t.startsWith('E')) return 3.5;
  return 0;
}}
const effScore = d => d.consensus ?? d.score ?? tierRankScore(d.tier);

const SERIES_COLORS = ['#2563eb', '#dc2626', '#059669', '#d97706', '#7c3aed', '#0891b2'];
const SERIES_FILLS = ['rgba(37,99,235,0.16)', 'rgba(220,38,38,0.14)', 'rgba(5,150,105,0.14)', 'rgba(217,119,6,0.14)', 'rgba(124,58,237,0.14)', 'rgba(8,145,178,0.14)'];
const SERIES_DASH = ['solid', 'solid', 'solid', 'solid', 'dash', 'dot'];

function getGorenganInfo(d, testPrice = null) {{
  const p = testPrice != null ? Number(testPrice) : d.price;
  if (!p) return {{ isGorengan: false, severe: false, hikePct: null, reason: '', isHike: false, isOverprice: false }};
  const baseP = d.price_kitab || d.orig_price;
  let hikePct = null;
  if (baseP && baseP > 0) hikePct = Math.round(((p - baseP) / baseP) * 1000) / 10;
  else if (testPrice == null && d.price_diff_pct != null) hikePct = d.price_diff_pct;

  let res = d.residual;
  if (testPrice != null) {{
    const reg = SUMMARY.regressions && SUMMARY.regressions[d.cat];
    const sc = d.consensus ?? d.score;
    if (reg && sc != null) res = Math.round((sc - (reg.intercept + reg.slope_per_10x * Math.log10(p))) * 100) / 100;
  }}

  const isHike = hikePct != null && hikePct >= 18;
  const isOverprice = res != null && res <= -0.65;
  const isGorengan = isHike || isOverprice;
  const severe = (hikePct != null && hikePct >= 30) || (res != null && res <= -1.0);
  const reasons = [];
  if (isHike) reasons.push(`Harga naik +${{hikePct}}% dari acuan ${{fmtIDR(baseP)}}`);
  if (isOverprice) reasons.push(`Overprice (residual ${{res.toFixed(2)}} di bawah kelas harganya)`);
  return {{ isGorengan, severe, hikePct, residual: res, basePrice: baseP, isHike, isOverprice, reason: reasons.join(' · ') }};
}}

function findAlternatives(d, limit = 3, customPrice = null) {{
  const refPrice = customPrice != null ? Number(customPrice) : d.price;
  const targetScore = effScore(d);
  let pool = ALL_DATA.filter(x => x.cat === d.cat && x.id !== d.id && x.price != null && x.price > 0 && !getGorenganInfo(x).isGorengan);
  let candidates = refPrice ? pool.filter(x => x.price <= refPrice * 1.05) : pool;
  if (candidates.length < limit && pool.length) candidates = pool;

  const rankVal = x => {{
    const sameSheet = x.sheet === d.sheet ? 0.35 : 0;
    const sc = effScore(x);
    const resBonus = (x.residual ?? 0) * 0.45;
    const priceEdge = refPrice && x.price <= refPrice ? 0.25 : 0;
    return sc + resBonus + sameSheet + priceEdge;
  }};

  candidates.sort((a, b) => rankVal(b) - rankVal(a) || (effScore(b) - effScore(a)) || (a.price - b.price));
  return candidates.slice(0, limit).map(x => {{
    const diff = refPrice ? (refPrice - x.price) : null;
    const tag = diff != null && diff > 0
      ? `Lebih hemat ${{fmtIDR(diff)}}`
      : (effScore(x) > targetScore ? `Skor lebih tinggi (${{effScore(x).toFixed(2)}} vs ${{targetScore.toFixed(2)}})` : 'Harga wajar di kategori sama');
    return {{ item: x, tag }};
  }});
}}

function mpButtons(d) {{
  const q = encodeURIComponent(d.name);
  const tp = d.toped_url || `https://www.tokopedia.com/search?st=product&q=${{q}}`;
  const sp = d.shopee_url || `https://shopee.co.id/search?keyword=${{q}}`;
  const tt = d.tiktok_url || `https://www.tiktok.com/search?q=${{q}}`;
  return `<span style="display:inline-flex;gap:4px;flex-wrap:wrap;">
    <a class="btn-sm" style="padding:2px 7px;font-size:0.71rem;" href="${{tp}}" target="_blank" rel="noopener">Tokopedia</a>
    <a class="btn-sm" style="padding:2px 7px;font-size:0.71rem;" href="${{sp}}" target="_blank" rel="noopener">Shopee</a>
    ${{d.tiktok_url ? `<a class="btn-sm" style="padding:2px 7px;font-size:0.71rem;" href="${{tt}}" target="_blank" rel="noopener">TikTok</a>` : ''}}
  </span>`;
}}

function formatPriceBadge(d) {{
  if (!d.price) return '<span style="color:var(--subtle)">Tanpa harga</span>';
  const s = d.price_source || '';
  const isUser = s === 'Koreksi Harga User (Live)';
  const isLive = s === 'Live Tokopedia/Shopee/CSI' || s === 'Harga Pasar ID (Audited)';
  const isArchive = s.includes('Arsip');
  const isGlobal = s.includes('Global');
  const hasDiff = d.price_kitab && d.price !== d.price_kitab;
  let main = `<strong style="color:var(--text);">${{fmtIDR(d.price)}}</strong>`;
  if (hasDiff) {{
    const pct = d.price_diff_pct != null ? ` (${{d.price_diff_pct > 0 ? '+' : ''}}${{d.price_diff_pct}}%)` : '';
    main += ` <span style="text-decoration:line-through;color:var(--subtle);font-size:0.72rem;">${{fmtIDR(d.price_kitab)}}</span><span class="${{d.price < d.price_kitab ? 'pos' : 'neg'}}" style="font-size:0.71rem;">${{pct}}</span>`;
  }}
  let badge = '';
  if (isUser) badge = `<br><span style="font-size:0.68rem;color:var(--text);font-weight:600;">Koreksi manual Anda</span>`;
  else if (s === 'Harga Pasar ID (Audited)') badge = `<br><span style="font-size:0.68rem;color:var(--muted);font-weight:600;">Harga pasar ID (diaudit)</span>`;
  else if (isLive) badge = `<br><span style="font-size:0.68rem;color:var(--muted);font-weight:600;">${{d.mp_sold ? 'Harga live marketplace' : 'Harga live CSI-Zone'}}</span>`;
  else if (isArchive) badge = `<br><span style="font-size:0.68rem;color:var(--subtle);">Arsip CSI (perlu cek ulang)</span>`;
  else if (isGlobal) badge = `<br><span style="font-size:0.68rem;color:var(--subtle);">Estimasi global + pajak ID</span>`;
  else badge = `<br><span style="font-size:0.68rem;color:var(--subtle);">Catatan spreadsheet</span>`;
  const gor = getGorenganInfo(d);
  if (gor.isGorengan) badge += ` <span class="gor-badge">${{gor.isHike ? 'Harga gorengan' : 'Overprice'}}</span>`;
  return main + badge;
}}

const GENRE_INFO = {{
  genre_pop: {{ label: 'Pop / Top 40', desc: 'Tonal seimbang ala Harman dengan sub-bass rapi (+6 sampai +8 dB), vokal jelas, dan treble yang tidak menusuk.' }},
  genre_rock: {{ label: 'Rock / Metal / Alternative', desc: 'Pukulan mid-bass cepat, badan gitar di lower-mid terasa penuh, serta separasi yang sanggup mengikuti tempo ramai.' }},
  genre_edm: {{ label: 'EDM / Hip-Hop / R&B', desc: 'Getaran sub-bass dalam (minimal +7,5 dB), gebukan kuat, tetapi treble tetap bersih.' }},
  genre_jpop: {{ label: 'J-Pop / K-Pop / Anisong', desc: 'Vokal wanita dan upper-mid maju (+7 sampai +9,5 dB di area pinna) dengan respons transien yang sigap.' }},
  genre_acoustic: {{ label: 'Acoustic / Ballad / Vokal', desc: 'Warna suara instrumen terasa natural, midrange hangat, dan kurva atasnya mulus tanpa desis berlebih.' }},
  genre_classical: {{ label: 'Jazz / Classical / Orchestra', desc: 'Panggung suara terasa lapang, pemisahan posisi instrumen jelas, dan ujung treble memanjang rapi.' }},
  genre_gaming: {{ label: 'Gaming Kompetitif (FPS)', desc: 'Arah langkah kaki mudah dibaca karena mid-bass tidak menumpuk dan posisi imaging-nya presisi.' }}
}};

let wizState = {{ cat: 'IEM', budget: 1000000, use: 'all', taste: 'balanced' }};

function getPowerInfo(d) {{
  if (d.cat === 'TWS & OWS') return {{ needDac: false, label: 'Nirkabel (bawaan baterai dan DAC internal)', recDac: null }};
  if (d.cat === 'DAC, Amp & DAP') return {{ needDac: false, label: 'Perangkat sumber / penguat suara', recDac: null }};
  if (d.cat === 'Speaker & Soundbar') return {{ needDac: false, label: 'Cek tipe aktif atau butuh amplifier pasif', recDac: null }};
  if (d.cat === 'Mikrofon') return {{ needDac: false, label: 'Mikrofon (perhatikan antarmuka USB, XLR, atau jack 3,5 mm)', recDac: null }};
  if (d.cat === 'Eartips') return {{ needDac: false, label: 'Eartips pengganti (tidak membutuhkan daya)', recDac: null }};
  if (d.cat === 'Kabel') return {{ needDac: false, label: 'Kabel IEM/headphone (cek kecocokan pin 2-pin, QDC, atau MMCX)', recDac: null }};
  if (d.cat === 'Charger') return {{ needDac: false, label: 'Adaptor daya / charger', recDac: null }};
  const txt = `${{d.name}} ${{d.specs}} ${{d.review}} ${{d.tai_warning}}`.toLowerCase();
  if (txt.includes('dsp') || txt.includes('type-c') || txt.includes('type c')) {{
    return {{ needDac: false, label: 'Langsung colok HP (kabel Type-C sudah membawa DAC internal)', recDac: null }};
  }}
  const heavyKws = ['planar', 'est ', 'butuh dac', 'butuh amp', 'power hungry', 'impedansi tinggi', 'hd600', 'hd650', 'hd6xx', 'sundara', 'edition xs', 'he400', 'dt770', 'dt880', 'dt990', 'dt1990', 'r70x', 'k702', 's12', 'timeless', 'mp145', 'pr2', 'pr3', 'heyday', 'dioko', 'arpegear', 't10', 'f1 pro', 'klean', 'supermix'];
  const needDac = heavyKws.some(k => txt.includes(k)) || (d.cat === 'Headphone & Headset' && (d.price || 0) >= 1800000 && !d.sheet.includes('W.'));
  if (needDac) {{
    const minDacP = d.cat === 'Headphone & Headset' ? 350000 : 120000;
    const maxDacP = d.cat === 'Headphone & Headset' ? 1600000 : 480000;
    const dacs = ALL_DATA.filter(x => x.sheet === 'Dongle DAC' && x.price >= minDacP && x.price <= maxDacP)
      .sort((a, b) => effScore(b) - effScore(a) || a.price - b.price);
    const rec = dacs[0] || null;
    return {{
      needDac: true,
      label: rec ? `Disarankan pakai Dongle DAC (misal ${{rec.name}}, ${{fmtIDR(rec.price)}})` : 'Disarankan pakai Dongle DAC / Amplifier agar suara maksimal',
      recDac: rec
    }};
  }}
  return {{ needDac: false, label: 'Cukup colok langsung ke HP/laptop (dongle murah hanya perlu bila tanpa jack 3,5 mm)', recDac: null }};
}}

function saveUIState() {{
  if (isRestoring) return;
  const st = {{
    activeTab: activeTabId,
    activeCat,
    activeSubcat,
    wizState,
    advBudget: document.getElementById('adv-budget')?.value,
    advPriority: document.getElementById('adv-priority')?.value,
    advSource: document.getElementById('adv-source')?.value,
    fitAntiSib: !!document.getElementById('fit-antisib')?.checked,
    fitSmallEar: !!document.getElementById('fit-smallear')?.checked,
    genBudget: document.getElementById('gen-budget')?.value,
    bndBudget: document.getElementById('bnd-budget')?.value,
    bndGenre: document.getElementById('bnd-genre')?.value,
    bndDac: document.getElementById('bnd-dac')?.value,
    cmpIds: ['cmp-1','cmp-2','cmp-3','cmp-4'].map(id => document.getElementById(id)?.value ?? ''),
    cmpGoal: document.getElementById('cmp-goal')?.value,
    dealGoal: document.getElementById('deal-goal')?.value,
    upgBaseId: document.getElementById('upg-select')?.value ?? '',
    upgBudget: document.getElementById('upg-budget')?.value,
    upgTaste: document.getElementById('upg-taste')?.value,
    sqIds: ['sq-1','sq-2','sq-3','sq-4'].map(id => document.getElementById(id)?.value ?? ''),
    eqSrc: document.getElementById('eq-src')?.value ?? '',
    eqTgt: document.getElementById('eq-tgt')?.value ?? '',
    gorMode: document.getElementById('gor-mode')?.value,
    gorSearch: document.getElementById('gor-search')?.value,
    fSearch: document.getElementById('f-search')?.value,
    fTier: document.getElementById('f-tier')?.value,
    fLab: document.getElementById('f-lab')?.value,
    fGenre: document.getElementById('f-genre')?.value,
    sortKey,
    sortAsc
  }};
  localStorage.setItem(UI_STATE_KEY, JSON.stringify(st));
}}

function ensureSelectValue(selId, val, labelFn) {{
  const sel = document.getElementById(selId);
  if (!sel || val == null || val === '') {{
    if (sel && val === '') sel.value = '';
    return;
  }}
  if (![...sel.options].some(o => String(o.value) === String(val))) {{
    const item = labelFn(val);
    if (item) {{
      const o = document.createElement('option');
      o.value = val;
      o.textContent = item;
      sel.appendChild(o);
    }}
  }}
  if ([...sel.options].some(o => String(o.value) === String(val))) sel.value = String(val);
}}

function getFiltered() {{
  return ALL_DATA.filter(d => {{
    if (activeCat !== 'ALL' && d.cat !== activeCat) return false;
    if (activeSubcat !== 'ALL' && d.sheet !== activeSubcat) return false;
    return true;
  }});
}}

function initCatBar(preserveSubcat = false) {{
  document.getElementById('cat-pills').innerHTML = CATS.map(c => {{
    const cnt = c === 'ALL' ? ALL_DATA.length : ALL_DATA.filter(d => d.cat === c).length;
    const label = c === 'ALL' ? 'Semua' : c.split(' & ')[0];
    return `<button class="cat-pill ${{c === activeCat ? 'active' : ''}}" onclick="selectCat('${{c}}')">${{label}} (${{cnt}})</button>`;
  }}).join('');
  updateSubcatOptions(preserveSubcat);
}}

function updateSubcatOptions(preserveSubcat = false) {{
  const pool = activeCat === 'ALL' ? ALL_DATA : ALL_DATA.filter(d => d.cat === activeCat);
  const sheets = [...new Set(pool.map(d => d.sheet))];
  const sel = document.getElementById('subcat-select');
  sel.innerHTML = `<option value="ALL">Semua sub-kategori (${{sheets.length}})</option>` +
    sheets.map(s => `<option value="${{s}}">${{s}} (${{pool.filter(d => d.sheet === s).length}})</option>`).join('');
  if (preserveSubcat && sheets.includes(activeSubcat)) sel.value = activeSubcat;
  else activeSubcat = 'ALL';
}}

function selectCat(c) {{
  activeCat = c;
  initCatBar(false);
  saveUIState();
  refreshAll();
}}
function onSubcatChange() {{
  activeSubcat = document.getElementById('subcat-select').value;
  saveUIState();
  refreshAll();
}}

function switchTab(id, btn, skipScroll = false) {{
  activeTabId = id;
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  const panel = document.getElementById('tab-' + id);
  if (panel) panel.classList.add('active');
  if (btn) btn.classList.add('active');
  else {{
    const targetBtn = document.querySelector(`.nav-item[data-tab="${{id}}"]`);
    if (targetBtn) targetBtn.classList.add('active');
  }}
  document.getElementById('sidebar').classList.remove('open');
  saveUIState();
  if (!skipScroll) window.scrollTo({{ top: 0, behavior: 'smooth' }});
  setTimeout(() => window.dispatchEvent(new Event('resize')), 60);
}}

const baseLayout = {{
  paper_bgcolor: '#ffffff', plot_bgcolor: '#fafafa',
  font: {{ family: 'Inter, sans-serif', color: '#111111', size: 11 }},
  margin: {{ t: 25, r: 20, b: 50, l: 50 }},
  xaxis: {{ gridcolor: '#e5e5e5', zerolinecolor: '#c8c8c8', linecolor: '#d4d4d4' }},
  yaxis: {{ gridcolor: '#e5e5e5', zerolinecolor: '#c8c8c8', linecolor: '#d4d4d4' }}
}};

function refreshAll() {{
  const rows = getFiltered();
  const label = activeSubcat !== 'ALL' ? `${{activeCat === 'ALL' ? '' : activeCat + ' / '}}${{activeSubcat}}` : (activeCat === 'ALL' ? 'Semua Kategori' : activeCat);
  document.querySelectorAll('.active-cat-label').forEach(el => el.textContent = label);
  const navCnt = document.getElementById('nav-total-cnt');
  if (navCnt) navCnt.textContent = rows.length;

  const gorCount = rows.filter(d => getGorenganInfo(d).isGorengan).length;
  const gorCntEl = document.getElementById('nav-gor-cnt');
  if (gorCntEl) gorCntEl.textContent = gorCount;

  const prices = rows.map(d => d.price).filter(Boolean);
  const scores = rows.map(d => d.consensus ?? d.score).filter(Boolean);
  const tierScored = rows.filter(d => tierRankScore(d.tier) > 0);
  const multiCnt = rows.filter(d => (d.source_count || 1) >= 2).length;
  const topGK = [...rows].filter(d => d.residual != null).sort((a,b) => b.residual - a.residual)[0];
  const topTierItem = [...rows].sort((a,b) => tierRankScore(b.tier) - tierRankScore(a.tier))[0];

  document.getElementById('kpi-count').textContent = rows.length;
  document.getElementById('kpi-priced').textContent = `${{prices.length}} produk memiliki data harga`;
  document.getElementById('kpi-median').textContent = prices.length ? fmtIDR(median(prices)) : '-';
  document.getElementById('kpi-range').textContent = prices.length ? `${{fmtIDR(Math.min(...prices))}} s.d. ${{fmtIDR(Math.max(...prices))}}` : '-';
  document.getElementById('kpi-score').textContent = scores.length ? (scores.reduce((a,b)=>a+b,0)/scores.length).toFixed(2) + ' / 10' : (tierScored.length ? 'Tier List' : 'N/A');
  document.getElementById('kpi-scored-n').textContent = scores.length ? `Dari ${{scores.length}} produk berskor` : `${{tierScored.length}} produk bertier`;
  document.getElementById('kpi-lab-count').textContent = multiCnt > 0 ? `${{multiCnt}} produk` : `${{rows.length}} katalog`;
  document.getElementById('kpi-gk-sub').textContent = topGK ? `Rasio tertinggi: ${{topGK.name}} (+${{topGK.residual.toFixed(2)}})` : (topTierItem ? `Tier teratas: ${{topTierItem.name}} (${{topTierItem.tier}})` : 'Database Kitab Audio');

  renderAdvisor();
  renderGenreMatrix();
  renderDealCheck();
  renderBriefs();
  renderOverview(rows);
  initCompare(rows);
  renderLeaders(rows);
  renderGorengan();
  renderSegments(rows);
  renderTable();
}}

function setBudget(val) {{ document.getElementById('adv-budget').value = val; saveUIState(); renderAdvisor(); }}
function setGenBudget(val) {{ document.getElementById('gen-budget').value = val; saveUIState(); renderGenreMatrix(); }}

function renderGenreMatrix() {{
  const matEl = document.getElementById('genre-matrix-cards');
  if (!matEl) return;
  const maxB = Number(document.getElementById('gen-budget')?.value) || 3000000;
  let basePool = getFiltered().filter(d => d.price != null && d.price <= maxB && d.genre_pop != null);
  if (!basePool.length) basePool = ALL_DATA.filter(d => d.price != null && d.price <= maxB && d.genre_pop != null);
  if (!basePool.length) basePool = ALL_DATA.filter(d => d.genre_pop != null);

  matEl.innerHTML = Object.entries(GENRE_INFO).map(([gKey, info]) => {{
    const top3 = [...basePool].sort((a,b) => (b[gKey]||0) - (a[gKey]||0)).slice(0, 3);
    return `
      <div class="brief-box">
        <h3>${{info.label}}</h3>
        <p style="font-size:0.76rem;color:var(--muted);margin-bottom:10px;">${{info.desc}}</p>
        <ul>
          ${{top3.map((d, i) => `
            <li>
              <strong>#${{i+1}} <a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{d.name}}</a></strong>
              <span class="lab-badge" style="margin-left:4px;">${{d[gKey]}}/10</span><br>
              <span style="font-size:0.74rem;color:var(--subtle);">${{fmtIDR(d.price)}} · ${{d.source}}</span>
            </li>
          `).join('')}}
        </ul>
      </div>
    `;
  }}).join('');
}}

function renderAdvisor() {{
  const maxB = Number(document.getElementById('adv-budget').value) || 500000000;
  const prio = document.getElementById('adv-priority').value;
  const srcF = document.getElementById('adv-source').value;

  const catPool = getFiltered();
  const isMulti = d => (d.source_count || 1) >= 2;
  let notes = [];
  let pool = [...catPool];

  if (srcF === 'MULTI') pool = pool.filter(isMulti);
  else if (srcF === 'TRI') pool = pool.filter(d => d.source === '3-Source Verified (Kitab + CSI + ATech)');
  else if (srcF === 'LIVE') pool = pool.filter(d => ['Live Tokopedia/Shopee/CSI', 'Harga Pasar ID (Audited)', 'Koreksi Harga User (Live)'].includes(d.price_source) || d.mp_sold);
  else if (srcF === 'ATECH') pool = pool.filter(d => d.atech_name != null);
  else if (srcF === 'CSI') pool = pool.filter(d => d.csi_name != null);
  else if (srcF === 'KITAB') pool = pool.filter(d => !['CSI-Zone Squiglink Lab', 'ATechReviews Squiglink Lab'].includes(d.source));

  if (!pool.length && catPool.length) {{
    pool = [...catPool];
    notes.push('Filter sumber data yang dipilih tidak tersedia pada kategori aktif, sehingga seluruh sumber di kategori ini ditampilkan.');
  }}

  const antiSib = document.getElementById('fit-antisib')?.checked;
  const smallEar = document.getElementById('fit-smallear')?.checked;
  if (antiSib) {{
    const filteredSib = pool.filter(d => (d.sibilance_db == null || d.sibilance_db <= 5.5) && !(d.tai_warning || '').toLowerCase().includes('bright'));
    if (filteredSib.length) pool = filteredSib;
  }}
  if (smallEar) {{
    const filteredEar = pool.filter(d => !(d.tai_warning || '').toLowerCase().includes('nozzle') || !(d.tai_warning || '').toLowerCase().includes('besar'));
    if (filteredEar.length) pool = filteredEar;
  }}

  let effectivePrio = prio;
  if (prio === 'lab') {{
    const withLab = pool.filter(d => d.lab_score != null);
    if (withLab.length) pool = withLab;
    else {{
      effectivePrio = 'score';
      notes.push('Kategori ini belum memiliki data pengukuran kurva FR, jadi urutan dialihkan ke skor dan kelas tier.');
    }}
  }} else if (prio.startsWith('genre_')) {{
    const withGenre = pool.filter(d => d[prio] != null);
    if (withGenre.length) pool = withGenre;
    else {{
      effectivePrio = 'score';
      notes.push('Pemetaan skor genre hanya tersedia untuk IEM/TWS terukur, jadi daftar kategori ini diurutkan menurut skor dan tier.');
    }}
  }}

  let showAllAction = false;
  if (maxB < 500000000) {{
    const withinBudget = pool.filter(d => d.price != null && d.price <= maxB);
    if (withinBudget.length) {{
      pool = withinBudget;
    }} else if (pool.length) {{
      const pricedPool = pool.filter(d => d.price != null).sort((a,b) => a.price - b.price || (effScore(b) - effScore(a)));
      pool = pricedPool.length ? pricedPool : pool;
      showAllAction = true;
      notes.push(`Tidak ada produk di bawah ${{fmtIDR(maxB)}} pada kategori ini; menampilkan pilihan terdekat yang tersedia.`);
    }}
  }}

  pool.sort((a, b) => {{
    if (effectivePrio.startsWith('genre_')) return ((b[effectivePrio] ?? 0) - (a[effectivePrio] ?? 0)) || (effScore(b) - effScore(a));
    if (effectivePrio === 'consensus_val') return ((isMulti(b)?1:0) - (isMulti(a)?1:0)) || ((b.residual ?? -99) - (a.residual ?? -99)) || (effScore(b) - effScore(a)) || (tierRankScore(b.tier) - tierRankScore(a.tier));
    if (effectivePrio === 'value') return ((b.residual ?? -99) - (a.residual ?? -99)) || (effScore(b) - effScore(a)) || (tierRankScore(b.tier) - tierRankScore(a.tier));
    if (effectivePrio === 'score') return (effScore(b) - effScore(a)) || (tierRankScore(b.tier) - tierRankScore(a.tier)) || ((b.residual ?? -99) - (a.residual ?? -99));
    if (effectivePrio === 'lab') return ((b.lab_score ?? 0) - (a.lab_score ?? 0)) || ((a.rmse_db ?? 99) - (b.rmse_db ?? 99));
    return 0;
  }});

  const noteEl = document.getElementById('advisor-note');
  if (noteEl) {{
    noteEl.innerHTML = notes.length ? `<div class="note-box">${{notes.join(' ')}} ${{showAllAction ? `<button class="btn-sm" style="margin-left:8px;" onclick="setBudget(500000000)">Tampilkan Semua Harga</button>` : ''}}</div>` : '';
  }}

  const top10 = pool.slice(0, 10);
  const div = document.getElementById('advisor-results');
  if (!top10.length) {{
    div.innerHTML = '<p style="color:var(--muted);">Tidak ada produk yang cocok di kategori ini. Coba naikkan batas anggaran atau ubah filter sumber data.</p>';
    return;
  }}

  div.innerHTML = top10.map((d, idx) => {{
    let reason = '';
    if (effectivePrio.startsWith('genre_') && GENRE_INFO[effectivePrio]) {{
      reason = `Kecocokan ${{GENRE_INFO[effectivePrio].label}}: <strong>${{d[effectivePrio]}}/10</strong> · `;
    }}
    const mainSc = d.consensus ?? d.score;
    reason += `${{d.sheet}} · ${{d.source}}`;
    if (mainSc != null) reason += ` · Skor <strong>${{mainSc}}/10</strong>`;
    else if (d.tier && d.tier !== '-') reason += ` · Tier <strong>${{d.tier}}</strong>`;
    if (d.lab_score) reason += ` · Lab FR <strong>${{d.lab_score}}</strong> (${{d.tuning_sig}})`;
    if (d.residual != null && d.residual >= 0.4) reason += ` · Di atas rata-rata kelas harganya (+${{d.residual.toFixed(2)}}).`;

    return `
      <div class="rec-card">
        <div>
          <div class="rec-meta" style="margin-bottom:8px;">
            <span class="tier-pill ${{tierClass(d.tier_group)}}">#${{idx+1}} · ${{d.tier !== '-' ? d.tier : d.sheet}}</span>
            <span style="margin-left:auto;text-align:right;">${{formatPriceBadge(d)}}</span>
          </div>
          <h3>${{d.name}}</h3>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;font-size:0.72rem;color:var(--muted);">
            <span class="lab-badge">${{SHORT_CAT[d.cat] || d.cat}} · ${{d.sheet}}</span>
            ${{d.tai_badge ? `<span class="lab-badge">TAI: ${{d.tai_badge}}</span>` : ''}}
            ${{d.best_genres ? `<span>Cocok: <strong>${{d.best_genres}}</strong></span>` : ''}}
            ${{d.mp_sold ? `<span>Rating ${{d.mp_rating || '4.9'}} (${{d.mp_sold}})</span>` : ''}}
          </div>
          <p style="font-size:0.77rem;color:var(--muted);margin-top:6px;">${{d.tai_verdict || d.specs || d.review || ''}}</p>
          ${{d.tai_warning ? `<p class="warn-text">Catatan: ${{d.tai_warning}}</p>` : ''}}
        </div>
        <div class="rec-reason">${{reason}}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;padding-top:4px;border-top:1px solid var(--border);">
          <div style="display:flex;gap:5px;flex-wrap:wrap;">
            <button class="btn-sm btn-primary" onclick="openModal(${{d.id}})">Rincian</button>
            <button class="btn-sm" onclick="sendToCompare(${{d.id}})">Bandingkan</button>
            <button class="btn-sm wish-btn ${{isWished(d.id)?'saved':''}}" onclick="toggleWish(${{d.id}})">${{isWished(d.id)?'Tersimpan':'Simpan'}}</button>
          </div>
          ${{mpButtons(d)}}
        </div>
      </div>
    `;
  }}).join('');
}}

function renderBriefs() {{
  const taiEl = document.getElementById('tai-community-boxes');
  if (taiEl && TAI_DATA && TAI_DATA.majority_tiers) {{
    taiEl.innerHTML = TAI_DATA.majority_tiers.map(t => `
      <div class="brief-box">
        <h3>${{t.title.replace(/[^\x20-\x7E\u00A0-\u024F]/g, '').trim()}}</h3>
        <ul>${{t.items.map(it => `<li>${{it}}</li>`).join('')}}</ul>
      </div>
    `).join('');
  }}
  const r = SUMMARY.regressions;
  const briefs = [
    {{
      title: '1. Pergerakan Harga di Toko Lokal',
      points: [
        '<strong>Harga turun dibanding catatan lama:</strong> Tin Hifi Elf C0 turun 25,9 persen menjadi Rp 129rb (residual +2,14), TRN Conch turun 31,1 persen ke Rp 399rb, sedangkan seri Kinera Wyvern kini beredar di kisaran Rp 329rb sampai Rp 339rb.',
        '<strong>Harga naik sehingga kurang menarik:</strong> 7hz Salnotes Zero generasi pertama naik ke Rp 414rb dan Tangzu Wan\\'er generasi pertama ikut naik ke Rp 364rb. Karena selisih harganya sudah habis, Wan\\'er 2 menjadi pilihan yang lebih masuk akal.',
        '<strong>Kelas menengah bawah:</strong> Simgot EW200 naik ke Rp 690rb, sementara KEFINE Klean di harga Rp 638rb sudah mengantongi skor pengukuran FR 8,72.'
      ]
    }},
    {{
      title: '2. Laju Kenaikan Kualitas terhadap Harga',
      points: [
        `<strong>IEM (+${{r['IEM']?.slope_per_10x}} poin tiap kenaikan harga 10 kali lipat, R² ${{(r['IEM']?.r_squared*100).toFixed(1)}}%):</strong> Titik paling efisien berada di rentang Rp 129rb sampai Rp 414rb, lalu lompatan kualitas berikutnya baru terasa lagi di Rp 1,2jt hingga Rp 3jt.`,
        `<strong>TWS dan OWS (+${{r['TWS & OWS']?.slope_per_10x}} poin per 10 kali harga):</strong> Selisih kualitas antar kelas harganya paling curam. Di kisaran Rp 300rb sampai Rp 570rb, Soundcore R50i NC, Ceramics MK2, dan Moondrop Space Travel 2 masih menjadi patokan.`,
        `<strong>DAC, Amp &amp; DAP (+${{r['DAC, Amp & DAP']?.slope_per_10x}} poin per 10 kali harga):</strong> Porsi dana terbesar tetap disarankan ke IEM atau headphone terlebih dahulu sebelum membeli dongle DAC yang lebih mahal.`
      ]
    }},
    {{
      title: '3. Patokan Cepat per Rentang Harga',
      points: [
        '<strong>Di bawah Rp 300rb:</strong> Harmonic Empire Cai Wenji (Rp 243rb), Tin Hifi Elf C0 (Rp 129rb), dan Moondrop Chu 2 (Rp 319rb di harga pasar terbaru).',
        '<strong>Rp 300rb sampai Rp 1jt:</strong> Kinera Wyvern (Rp 329rb), Tangzu Wan\\'er 2 (Rp 364rb), TRN Conch (Rp 399rb), serta KEFINE Klean (Rp 638rb).',
        '<strong>Rp 1jt sampai Rp 7jt:</strong> Simgot EW300, Tangzu Xuan NV, AFUL Explorer, Simgot SuperMix 4, CrinEar Daybreak, dan Thieaudio Hype 4.'
      ]
    }}
  ];
  document.getElementById('analyst-briefs').innerHTML = briefs.map(b => `
    <div class="brief-box"><h3>${{b.title}}</h3><ul>${{b.points.map(p => `<li>${{p}}</li>`).join('')}}</ul></div>
  `).join('');
}}

// SQUIGLINK TAB
function populateSquigSlot(slotNum, query = '', preserveVal = null) {{
  const sel = document.getElementById('sq-' + slotNum);
  const cnt = document.getElementById('sq-cnt-' + slotNum);
  const cur = preserveVal !== null ? preserveVal : sel.value;
  const q = query.trim().toLowerCase();
  let list = SQUIG.catalog;
  if (q) list = list.filter(c => c.full_name.toLowerCase().includes(q) || c.file.toLowerCase().includes(q) || (c.tuning_sig||'').toLowerCase().includes(q));
  sel.innerHTML = slotNum >= 3 ? '<option value="">-- Kosong --</option>' : '';
  list.forEach(c => {{
    const origIdx = SQUIG.catalog.indexOf(c);
    const o = document.createElement('option');
    o.value = origIdx;
    o.textContent = `${{c.full_name}} (${{c.csi_price_raw || 'ATech'}} | FR ${{c.lab_tonal_score}}/10)`;
    sel.appendChild(o);
  }});
  if (cnt) cnt.textContent = q ? `(${{list.length}} cocok)` : '';
  if (cur !== '' && [...sel.options].some(o => o.value == cur)) sel.value = cur;
  else if (q && list.length > 0) sel.value = SQUIG.catalog.indexOf(list[0]);
}}
function filterSquigSlot(slotNum) {{ populateSquigSlot(slotNum, document.getElementById('sq-search-' + slotNum).value); updateSquigChart(); saveUIState(); }}

function initSquigTab() {{
  const findIdx = kw => SQUIG.catalog.findIndex(c => c.full_name.toLowerCase().includes(kw) || c.file.toLowerCase().includes(kw));
  const defaults = [findIdx('cai wenji'), findIdx('hype 4'), findIdx('chu 2'), -1];
  [1, 2, 3, 4].forEach((n, i) => populateSquigSlot(n, '', defaults[i] >= 0 ? String(defaults[i]) : ''));
  updateSquigChart();
  renderValidationChartsAndTable();
}}

function updateSquigChart() {{
  const idxs = [1, 2, 3, 4].map(n => document.getElementById('sq-' + n).value).filter(v => v !== '').map(Number);
  const items = idxs.map(i => SQUIG.catalog[i]).filter(Boolean);
  const traces = [
    {{ x: SQUIG.std_freqs, y: SQUIG.target_db, mode: 'lines', name: 'Target Harman/Balanced', line: {{ color: '#64748b', width: 1.8, dash: 'dash' }} }},
    ...items.map((c, i) => ({{ x: SQUIG.std_freqs, y: c.fr_curve, mode: 'lines', name: c.full_name, line: {{ color: SERIES_COLORS[i], width: 2.5, dash: SERIES_DASH[i] || 'solid' }} }}))
  ];
  Plotly.newPlot('chart-fr-squig', traces, {{
    ...baseLayout,
    xaxis: {{ ...baseLayout.xaxis, type: 'log', title: 'Frekuensi (Hz, 20 Hz sampai 18 kHz)', tickvals: [20, 50, 100, 200, 500, 1000, 2000, 4000, 8000, 16000] }},
    yaxis: {{ ...baseLayout.yaxis, title: 'Relative SPL (dB, 1 kHz = 0 dB)', range: [-15, 18] }},
    legend: {{ orientation: 'h', y: 1.12 }}
  }}, {{ responsive: true }});

  document.getElementById('squig-cards').innerHTML = items.map((c, i) => `
    <div class="compare-card" style="border-top: 3px solid ${{SERIES_COLORS[i]}}">
      <h3>${{c.full_name}} <span class="lab-badge">FR ${{c.lab_tonal_score}}/10</span></h3>
      <div class="stat-row"><span>Sumber pengukuran</span><span>${{c.lab_source || 'CSI-Zone'}}</span></div>
      <div class="stat-row"><span>Karakter kurva</span><span>${{c.tuning_sig}}</span></div>
      <div class="stat-row"><span>Deviasi target (RMSE)</span><span>${{c.target_rmse_db}} dB</span></div>
      <div class="stat-row"><span>Sub-bass / Mid-bass</span><span>${{c.sub_bass_db >= 0 ? '+' : ''}}${{c.sub_bass_db}} / ${{c.mid_bass_db >= 0 ? '+' : ''}}${{c.mid_bass_db}} dB</span></div>
      <div class="stat-row"><span>Upper-mid / Sibilance</span><span>+${{c.upper_mid_db}} / ${{c.sibilance_pk_db}} dB</span></div>
      <div style="display:flex;gap:8px;margin-top:10px;">
        <a class="btn-sm" href="${{c.squig_url}}" target="_blank" rel="noopener">Buka Squiglink</a>
        ${{c.shop_link ? `<a class="btn-sm" href="${{c.shop_link}}" target="_blank" rel="noopener">Toko</a>` : ''}}
      </div>
    </div>
  `).join('');
}}

function renderValidationChartsAndTable() {{
  const matched = ALL_DATA.filter(d => d.csi_name || d.atech_name);
  const bothPriced = ALL_DATA.filter(d => d.price_kitab && d.price);
  const maxP = Math.max(...bothPriced.map(d => Math.max(d.price_kitab, d.price)));

  Plotly.newPlot('chart-val-price', [
    {{
      x: bothPriced.map(d => d.price_kitab), y: bothPriced.map(d => d.price),
      text: bothPriced.map(d => `<b>${{d.name}}</b><br>Lama: ${{fmtIDR(d.price_kitab)}}<br>Pasar: ${{fmtIDR(d.price)}}`),
      hoverinfo: 'text', mode: 'markers', name: 'Produk',
      marker: {{ size: 7, color: bothPriced.map(d => d.price < d.price_kitab ? '#059669' : (d.price > d.price_kitab ? '#dc2626' : '#2563eb')), line: {{ color: '#ffffff', width: 0.6 }} }}
    }},
    {{ x: [50000, maxP], y: [50000, maxP], mode: 'lines', name: 'Garis tetap (1:1)', line: {{ color: '#64748b', dash: 'dash', width: 1.5 }} }}
  ], {{
    ...baseLayout,
    xaxis: {{ ...baseLayout.xaxis, type: 'log', title: 'Harga lama (IDR, log)' }},
    yaxis: {{ ...baseLayout.yaxis, type: 'log', title: 'Harga pasar saat ini (IDR, log)' }},
    legend: {{ orientation: 'h', y: 1.12 }}
  }}, {{ responsive: true }});

  const bothScored = matched.filter(d => d.kitab_score && d.lab_score);
  Plotly.newPlot('chart-val-score', [{{
    x: bothScored.map(d => d.kitab_score), y: bothScored.map(d => d.lab_score),
    text: bothScored.map(d => `<b>${{d.name}}</b><br>Kitab: ${{d.kitab_score}} | FR: ${{d.lab_score}}`),
    hoverinfo: 'text', mode: 'markers', marker: {{ size: 7, color: '#2563eb', opacity: 0.85, line: {{ color: '#ffffff', width: 0.6 }} }}
  }}], {{
    ...baseLayout,
    xaxis: {{ ...baseLayout.xaxis, title: 'Skor ulasan Kitab Audio (0–10)' }},
    yaxis: {{ ...baseLayout.yaxis, title: 'Skor kurva FR (0–10)' }}
  }}, {{ responsive: true }});

  const dualRows = ALL_DATA.filter(d => (d.source_count || 1) >= 2 && d.lab_score).sort((a,b) => (b.consensus||0) - (a.consensus||0)).slice(0, 120);
  document.getElementById('tbody-validated').innerHTML = dualRows.map(d => `
    <tr>
      <td><a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);font-weight:600;text-decoration:none;border-bottom:1px solid var(--border-strong);">${{d.name}}</a></td>
      <td style="font-size:0.75rem;color:var(--muted);">${{d.source}}</td>
      <td>${{fmtIDR(d.price_kitab)}}</td>
      <td><strong>${{fmtIDR(d.price)}}</strong></td>
      <td class="${{(d.price_diff_pct||0)<0?'pos':((d.price_diff_pct||0)>0?'neg':'')}}">${{d.price_diff_pct ? (d.price_diff_pct>0?'+':'')+d.price_diff_pct+'%' : '0%'}}</td>
      <td><strong>${{d.consensus ?? '-'}}</strong></td>
      <td><span class="lab-badge">${{d.lab_score}}</span> (${{d.rmse_db}} dB)</td>
      <td>+${{d.sub_bass_db}} / +${{d.upper_mid_db}} / ${{d.sibilance_db}}</td>
      <td>${{d.tuning_sig}}</td>
      <td>
        ${{d.csi_squig ? `<a class="btn-sm" href="${{d.csi_squig}}" target="_blank">CSI</a>` : ''}}
        ${{d.atech_squig ? `<a class="btn-sm" href="${{d.atech_squig}}" target="_blank">ATech</a>` : ''}}
      </td>
    </tr>
  `).join('');
}}

// BANDINGKAN PRODUK (ANTI-RESET)
function populateCompareSlot(slotNum, query = '', preserveVal = null) {{
  const sel = document.getElementById('cmp-' + slotNum);
  const cntSpan = document.getElementById('cmp-cnt-' + slotNum);
  const currentVal = preserveVal !== null ? preserveVal : sel.value;
  const q = query.trim().toLowerCase();
  let list = cmpPool;
  if (q) list = cmpPool.filter(d => d.name.toLowerCase().includes(q) || d.sheet.toLowerCase().includes(q) || d.specs.toLowerCase().includes(q));
  sel.innerHTML = slotNum >= 3 ? '<option value="">-- Kosong --</option>' : '';
  list.forEach(d => {{
    const o = document.createElement('option');
    o.value = d.id;
    o.textContent = `${{d.name}} (${{fmtIDR(d.price)}} | Skor ${{d.consensus ?? d.score ?? d.tier}})`;
    sel.appendChild(o);
  }});
  if (currentVal !== '' && currentVal != null) {{
    ensureSelectValue('cmp-' + slotNum, currentVal, idStr => {{
      const d = ALL_DATA.find(x => x.id === Number(idStr));
      return d ? `${{d.name}} (${{fmtIDR(d.price)}} | ${{d.sheet}})` : null;
    }});
  }} else if (q && list.length > 0) {{
    sel.value = list[0].id;
  }}
  if (cntSpan) cntSpan.textContent = q ? `(${{list.length}})` : '';
}}
function filterCompareSlot(slotNum) {{ populateCompareSlot(slotNum, document.getElementById('cmp-search-' + slotNum).value); updateCompare(); saveUIState(); }}

function initCompare(rows) {{
  const prevVals = [1, 2, 3, 4].map(n => document.getElementById('cmp-' + n)?.value ?? '');
  const hasExistingSelection = prevVals[0] !== '' || prevVals[1] !== '';
  cmpPool = [...rows].sort((a,b) => (b.source_count||1) - (a.source_count||1) || effScore(b) - effScore(a));
  if (!cmpPool.length) cmpPool = [...ALL_DATA];
  [1, 2, 3, 4].forEach(slotNum => {{
    const sEl = document.getElementById('cmp-search-' + slotNum);
    if (sEl && !hasExistingSelection) sEl.value = '';
    const keepVal = hasExistingSelection ? prevVals[slotNum - 1] : ((slotNum <= 2 && cmpPool[slotNum-1]) ? String(cmpPool[slotNum-1].id) : '');
    populateCompareSlot(slotNum, sEl ? sEl.value : '', keepVal);
  }});
  updateCompare();
}}

function sendToCompare(id) {{
  const s1 = document.getElementById('cmp-1'), s2 = document.getElementById('cmp-2'), s3 = document.getElementById('cmp-3'), s4 = document.getElementById('cmp-4');
  [s1, s2, s3, s4].forEach(sel => {{
    ensureSelectValue(sel.id, id, () => {{
      const d = ALL_DATA.find(x => x.id === id);
      return d ? `${{d.name}} (${{fmtIDR(d.price)}})` : null;
    }});
  }});
  if (!s3.value) s3.value = id; else if (!s4.value) s4.value = id; else s2.value = id;
  updateCompare();
  saveUIState();
  switchTab('compare');
}}

function comparePair(idA, idB) {{
  ['cmp-1', 'cmp-2'].forEach((sid, idx) => {{
    const targetId = idx === 0 ? idA : idB;
    ensureSelectValue(sid, targetId, () => {{
      const d = ALL_DATA.find(x => x.id === targetId);
      return d ? `${{d.name}} (${{fmtIDR(d.price)}})` : null;
    }});
    document.getElementById(sid).value = String(targetId);
  }});
  document.getElementById('cmp-3').value = '';
  document.getElementById('cmp-4').value = '';
  updateCompare();
  saveUIState();
  switchTab('compare');
}}

function updateCompare() {{
  const ids = ['cmp-1', 'cmp-2', 'cmp-3', 'cmp-4'].map(id => document.getElementById(id).value).filter(v => v !== '').map(Number);
  const items = ids.map(id => ALL_DATA.find(d => d.id === id)).filter(Boolean);
  const dims = ['bass', 'lo_mid', 'hi_mid', 'treble', 'voc'];
  const dimLabels = ['Bass', 'Lo Mid', 'Hi Mid', 'Treble', 'Vokal'];
  const goal = document.getElementById('cmp-goal')?.value || 'balanced';

  const valNorm = d => d.residual != null ? Math.max(4.0, Math.min(10.0, 7.2 + d.residual * 1.1)) : effScore(d) || 6.5;
  const sndNorm = d => effScore(d) || 6.5;

  const scoredItems = items.map((d, i) => {{
    let raw10 = 7.0;
    if (goal === 'balanced') raw10 = 0.60 * sndNorm(d) + 0.40 * valNorm(d);
    else if (goal === 'pure_sound') raw10 = 0.75 * sndNorm(d) + 0.25 * (d.lab_score ?? sndNorm(d));
    else if (goal === 'best_value') raw10 = 0.75 * valNorm(d) + 0.25 * sndNorm(d);
    else if (goal.startsWith('genre_')) raw10 = 0.75 * (d[goal] ?? sndNorm(d)) + 0.25 * valNorm(d);
    return {{ d, color: SERIES_COLORS[i], dash: SERIES_DASH[i], raw10: Math.round(raw10 * 100) / 100, score100: Math.round(Math.max(40, Math.min(99, raw10 * 10)) * 10) / 10 }};
  }});

  const metricDefs = [
    {{ key: 'consensus', label: 'Skor gabungan (5 sumber)', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'source_count', label: 'Jumlah sumber data', higherBetter: true, fmt: v => (v || 1) + ' sumber' }},
    {{ key: 'agreement_pct', label: 'Kesamaan antar sumber', higherBetter: true, fmt: v => v != null ? v + '%' : '-' }},
    {{ key: 'kitab_score', label: 'Kitab Audio (spreadsheet)', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'csi_lab_score', label: 'Pengukuran CSI-Zone', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'atech_score', label: 'Pengukuran ATechReviews', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'meow_score', label: 'Soundmeow global', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'tai_score', label: 'Penilaian komunitas TAI', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'rmse_db', label: 'Deviasi target RMSE (lebih kecil lebih dekat)', higherBetter: false, fmt: v => v != null ? v + ' dB' : '-' }},
    {{ key: 'sub_bass_db', label: 'Sub-bass 20–80 Hz', higherBetter: true, fmt: v => v != null ? (v>=0?'+':'')+v+' dB' : '-' }},
    {{ key: 'mid_bass_db', label: 'Mid-bass 80–250 Hz', higherBetter: true, fmt: v => v != null ? (v>=0?'+':'')+v+' dB' : '-' }},
    {{ key: 'upper_mid_db', label: 'Upper-mid 1,5–4 kHz', higherBetter: true, fmt: v => v != null ? (v>=0?'+':'')+v+' dB' : '-' }},
    {{ key: 'sibilance_db', label: 'Puncak sibilance 5–8,5 kHz (lebih rendah lebih aman)', higherBetter: false, fmt: v => v != null ? (v>=0?'+':'')+v+' dB' : '-' }},
    {{ key: 'treble_air_db', label: 'Treble atas 8,5–16 kHz', higherBetter: true, fmt: v => v != null ? (v>=0?'+':'')+v+' dB' : '-' }},
    {{ key: 'residual', label: 'Value residual (efisiensi harga)', higherBetter: true, fmt: v => v != null ? (v>=0?'+':'')+v.toFixed(2) : '-' }},
    {{ key: 'price', label: 'Harga pasar (lebih rendah lebih hemat)', higherBetter: false, fmt: v => fmtIDR(v) }},
    {{ key: 'bass', label: 'Skor bass', higherBetter: true, fmt: v => v ?? '-' }},
    {{ key: 'lo_mid', label: 'Skor lo-mid', higherBetter: true, fmt: v => v ?? '-' }},
    {{ key: 'hi_mid', label: 'Skor hi-mid', higherBetter: true, fmt: v => v ?? '-' }},
    {{ key: 'treble', label: 'Skor treble', higherBetter: true, fmt: v => v ?? '-' }},
    {{ key: 'voc', label: 'Skor vokal', higherBetter: true, fmt: v => v ?? '-' }},
    {{ key: 'genre_pop', label: 'Genre: Pop / Top 40', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'genre_rock', label: 'Genre: Rock / Metal', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'genre_edm', label: 'Genre: EDM / Hip-Hop', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'genre_jpop', label: 'Genre: J-Pop / K-Pop', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'genre_acoustic', label: 'Genre: Acoustic / Vokal', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'genre_classical', label: 'Genre: Jazz / Classical', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }},
    {{ key: 'genre_gaming', label: 'Kebutuhan: Gaming FPS', higherBetter: true, fmt: v => v != null ? v + ' / 10' : '-' }}
  ];

  const winCounts = items.map(() => 0);
  const tableRowsHtml = metricDefs.map(m => {{
    const vals = items.map(d => d[m.key]);
    const valid = vals.filter(v => v != null && !Number.isNaN(v));
    const bestVal = valid.length >= 2 ? (m.higherBetter ? Math.max(...valid) : Math.min(...valid)) : null;
    const cells = items.map((d, i) => {{
      const v = d[m.key];
      const isWin = bestVal != null && v === bestVal;
      if (isWin) winCounts[i]++;
      return `<td style="${{isWin ? 'background:#111111;color:#ffffff;font-weight:600;' : ''}}">${{m.fmt(v)}}</td>`;
    }}).join('');
    return `<tr><td><strong>${{m.label}}</strong></td>${{cells}}</tr>`;
  }}).join('');

  const verdictEl = document.getElementById('h2h-verdict-box');
  if (verdictEl && scoredItems.length >= 2) {{
    const ranked = [...scoredItems].map((s, idx) => ({{ ...s, wins: winCounts[idx] }})).sort((a,b) => b.score100 - a.score100 || b.wins - a.wins);
    const w = ranked[0], r2 = ranked[1];
    const goalText = document.getElementById('cmp-goal').options[document.getElementById('cmp-goal').selectedIndex].text;
    verdictEl.innerHTML = `
      <div class="verdict-box">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:14px;">
          <div>
            <span style="font-size:0.7rem;text-transform:uppercase;letter-spacing:0.06em;color:var(--muted);font-weight:600;">Ringkasan perbandingan (${{goalText}})</span>
            <h3 style="font-size:1.15rem;color:var(--text);margin-top:2px;">Unggul: ${{w.d.name}} (${{w.score100}} / 100)</h3>
          </div>
          <div style="background:var(--surface);padding:8px 14px;border-radius:8px;border:1px solid var(--border-strong);text-align:right;">
            <div style="font-size:0.7rem;color:var(--muted);">Selisih dari posisi kedua (${{r2.d.name}})</div>
            <div style="font-size:0.95rem;font-weight:700;color:var(--text);">+${{(w.score100 - r2.score100).toFixed(1)}} poin (unggul di ${{w.wins}} dari ${{metricDefs.length}} parameter)</div>
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px;">
          ${{ranked.map((s, idx) => `
            <div style="background:var(--surface);border:1px solid ${{idx===0?'#111111':'var(--border)'}};border-left:4px solid ${{s.color}};border-radius:8px;padding:10px 12px;">
              <div style="display:flex;justify-content:space-between;">
                <span style="font-size:0.73rem;font-weight:600;color:${{idx===0?'#111111':'var(--muted)'}};">Peringkat #${{idx+1}}</span>
                <span style="font-weight:700;color:var(--text);">${{s.score100}}/100</span>
              </div>
              <div style="font-weight:700;color:var(--text);font-size:0.87rem;margin:2px 0;">${{s.d.name}}</div>
              <div style="font-size:0.73rem;color:var(--muted);">${{fmtIDR(s.d.price)}} · ${{s.d.sheet}} · Unggul ${{s.wins}} parameter</div>
            </div>
          `).join('')}}
        </div>
      </div>
    `;
  }} else if (verdictEl) verdictEl.innerHTML = '';

  document.getElementById('h2h-table-wrap').innerHTML = items.length >= 2 ? `
    <div class="table-wrap">
      <table>
        <thead><tr><th>Parameter (28 Metrik)</th>${{items.map((d,i)=>`<th style="border-bottom:3px solid ${{SERIES_COLORS[i]}};color:var(--text);">${{d.name}}</th>`).join('')}}</tr></thead>
        <tbody>
          <tr style="background:var(--surface-2);">
            <td><strong>Skor akhir perbandingan (0–100)</strong></td>
            ${{scoredItems.map((s,i)=>`<td><strong style="color:var(--text);font-size:0.94rem;">${{s.score100}}/100</strong> (${{winCounts[i]}} unggul)</td>`).join('')}}
          </tr>
          ${{tableRowsHtml}}
        </tbody>
      </table>
    </div>
  ` : '';

  if (items.some(d => dims.some(k => d[k] != null))) {{
    Plotly.newPlot('radar-compare', items.map((d, i) => ({{
      type: 'scatterpolar', r: [...dims.map(k => d[k] ?? 0), d[dims[0]] ?? 0], theta: [...dimLabels, dimLabels[0]],
      fill: 'toself', fillcolor: SERIES_FILLS[i] || 'rgba(37,99,235,0.14)', line: {{ color: SERIES_COLORS[i], width: 2.3, dash: SERIES_DASH[i] || 'solid' }}, name: d.name
    }})), {{
      paper_bgcolor: '#ffffff', font: {{ family: 'Inter, sans-serif', color: '#111111', size: 10 }},
      polar: {{ bgcolor: '#fafafa', radialaxis: {{ visible: true, range: [0, 10], gridcolor: '#e5e5e5' }} }},
      legend: {{ orientation: 'h', y: -0.18 }}, margin: {{ t: 15, b: 45, l: 35, r: 35 }}
    }}, {{ responsive: true }});
  }} else {{
    Plotly.purge('radar-compare');
    document.getElementById('radar-compare').innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:0.82rem;">Grafik radar dimensi suara belum tersedia untuk kategori produk terpilih.</div>';
  }}

  const withFr = items.map((d, i) => ({{ d, color: SERIES_COLORS[i], dash: SERIES_DASH[i] || 'solid' }})).filter(x => Array.isArray(x.d.fr_curve) && x.d.fr_curve.length);
  if (withFr.length) {{
    Plotly.newPlot('h2h-fr-chart', [
      {{ x: SQUIG.std_freqs, y: SQUIG.target_db, mode: 'lines', name: 'Target', line: {{ color: '#64748b', width: 1.8, dash: 'dash' }} }},
      ...withFr.map(x => ({{ x: SQUIG.std_freqs, y: x.d.fr_curve, mode: 'lines', name: x.d.name, line: {{ color: x.color, width: 2.4, dash: x.dash }} }}))
    ], {{
      ...baseLayout,
      xaxis: {{ ...baseLayout.xaxis, type: 'log', tickvals: [20, 100, 500, 1000, 3000, 8000, 16000] }},
      yaxis: {{ ...baseLayout.yaxis, range: [-15, 16] }},
      legend: {{ orientation: 'h', y: 1.16 }}, margin: {{ t: 25, b: 35, l: 35, r: 10 }}
    }}, {{ responsive: true }});
  }} else {{
    Plotly.purge('h2h-fr-chart');
    document.getElementById('h2h-fr-chart').innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:0.82rem;">Kurva FR belum tersedia untuk produk yang dipilih.</div>';
  }}

  const srcCats = ['Kitab', 'CSI', 'ATech', 'Meow', 'TAI', 'Gabungan'];
  Plotly.newPlot('bar-compare-price', items.map((d, i) => ({{
    x: srcCats, y: [d.kitab_score ?? 0, d.csi_lab_score ?? 0, d.atech_score ?? 0, d.meow_score ?? 0, d.tai_score ?? 0, d.consensus ?? d.score ?? 0],
    type: 'bar', name: d.name, marker: {{ color: SERIES_COLORS[i] }}
  }})), {{
    ...baseLayout, barmode: 'group', yaxis: {{ ...baseLayout.yaxis, range: [0, 10.5] }},
    legend: {{ orientation: 'h', y: 1.16 }}, margin: {{ t: 25, b: 35, l: 35, r: 10 }}
  }}, {{ responsive: true }});

  document.getElementById('compare-cards').innerHTML = items.map((d, i) => `
    <div class="compare-card" style="border-top: 3px solid ${{SERIES_COLORS[i]}}">
      <h3>${{d.name}} <span class="tier-pill ${{tierClass(d.tier_group)}}">${{d.tier}}</span></h3>
      <div class="stat-row"><span>Kategori</span><span>${{d.cat}} (${{d.sheet}})</span></div>
      <div class="stat-row"><span>Harga pasar</span><span>${{formatPriceBadge(d)}}</span></div>
      <div class="stat-row"><span>Toko</span><span>${{mpButtons(d)}}</span></div>
      <div class="stat-row"><span>Catatan TAI</span><span>${{d.tai_badge || '-'}} (${{d.tai_score ?? '-'}})</span></div>
      <p style="font-size:0.77rem;color:var(--muted);margin-top:8px;">${{d.tai_verdict || d.review || d.specs || ''}}</p>
      ${{d.tai_warning ? `<p class="warn-text">Catatan: ${{d.tai_warning}}</p>` : ''}}
    </div>
  `).join('');
}}

// PILIHAN UTAMA (KATEGORI TERPISAH + ANTI-STALE PLOTLY)
function renderLeaders(rows) {{
  const brackets = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)'];
  const matrixEl = document.getElementById('best-iem-matrix');
  const label = activeSubcat !== 'ALL' ? `${{activeCat === 'ALL' ? '' : activeCat + ' / '}}${{activeSubcat}}` : (activeCat === 'ALL' ? 'Semua Kategori' : activeCat);

  if (activeCat === 'ALL') {{
    const sepCats = CATS.filter(c => c !== 'ALL');
    const catBoxes = sepCats.map(catName => {{
      const cPool = ALL_DATA.filter(d => d.cat === catName);
      const top3 = [...cPool].sort((a,b) => effScore(b) - effScore(a) || (b.residual ?? -99) - (a.residual ?? -99) || (a.price ?? 1e12) - (b.price ?? 1e12)).slice(0, 3);
      return `
        <div class="brief-box">
          <h3>${{catName}} (${{cPool.length}})</h3>
          <ul>
            ${{top3.map((d, i) => `
              <li>
                <strong>#${{i+1}} <a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{d.name}}</a></strong>
                <span class="tier-pill ${{tierClass(d.tier_group)}}" style="margin-left:4px;">${{d.tier !== '-' ? d.tier : d.sheet}}</span><br>
                <span style="font-size:0.74rem;color:var(--subtle);">${{fmtIDR(d.price)}} · ${{d.sheet}}${{(d.consensus??d.score)!=null ? ' · Skor ' + (d.consensus??d.score) : ''}}</span>
              </li>
            `).join('')}}
          </ul>
        </div>
      `;
    }}).join('');
    matrixEl.innerHTML = catBoxes;
  }} else {{
    const topScore = [...rows].sort((a,b) => effScore(b) - effScore(a) || (b.residual ?? -99) - (a.residual ?? -99)).slice(0, 4);
    const hasRes = rows.some(d => d.residual != null);
    const topValue = hasRes
      ? [...rows].filter(d => d.residual != null).sort((a,b) => b.residual - a.residual).slice(0, 4)
      : [...rows].filter(d => d.price != null && tierRankScore(d.tier) >= 7.0).sort((a,b) => a.price - b.price || (tierRankScore(b.tier) - tierRankScore(a.tier))).slice(0, 4);

    const bestByBracket = brackets.map(b => {{
      const sub = rows.filter(d => d.price_bracket === b);
      if (!sub.length) return `<li><strong>${{b.split(' (')[0]}}:</strong> Belum ada produk di kelas harga ini</li>`;
      const best = [...sub].sort((a,x) => effScore(x) - effScore(a))[0];
      const bestVal = [...sub].filter(d => d.residual != null).sort((a,x) => x.residual - a.residual)[0];
      const scText = (best.consensus ?? best.score) != null ? ` (${{best.consensus ?? best.score}})` : ` (Tier ${{best.tier}})`;
      const valText = bestVal ? ` · Paling hemat <a href="javascript:void(0)" onclick="openModal(${{bestVal.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{bestVal.name}}</a> (+${{bestVal.residual}})` : '';
      return `<li><strong>${{b.split(' (')[0]}}:</strong> <a href="javascript:void(0)" onclick="openModal(${{best.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{best.name}}</a>${{scText}}${{valText}}</li>`;
    }});

    const drops = rows.filter(d => d.price_diff_pct != null && d.price_diff_pct < 0).sort((a,b) => a.price_diff_pct - b.price_diff_pct).slice(0, 4);
    const hikes = rows.filter(d => d.price_diff_pct != null && d.price_diff_pct > 0).sort((a,b) => b.price_diff_pct - a.price_diff_pct).slice(0, 4);
    const shiftItems = [
      ...drops.map(d => `<li><strong><a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;">${{d.name}}</a>:</strong> ${{fmtIDR(d.price_kitab)}} ke <strong class="pos">${{fmtIDR(d.price)}} (${{d.price_diff_pct}}%)</strong></li>`),
      ...hikes.map(d => `<li><strong><a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;">${{d.name}}</a>:</strong> ${{fmtIDR(d.price_kitab)}} ke <strong class="neg">${{fmtIDR(d.price)}} (+${{d.price_diff_pct}}%)</strong></li>`)
    ];

    matrixEl.innerHTML = `
      <div class="brief-box"><h3>Teratas di ${{label}}</h3><ul>
        <li><strong>Pilihan utama:</strong> ${{topScore.map(d => `<a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{d.name}}</a> (<strong>${{(d.consensus??d.score)!=null ? (d.consensus??d.score) : d.tier}}</strong>)`).join(', ')}}</li>
        <li><strong>${{hasRes ? 'Rasio harga terbaik' : 'Tier tinggi terjangkau'}}:</strong> ${{topValue.length ? topValue.map(d => `<a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{d.name}}</a> (${{hasRes ? '+' + d.residual : fmtIDR(d.price)}})`).join(', ') : '-'}}</li>
      </ul></div>
      <div class="brief-box"><h3>Patokan per Rentang Harga (${{label}})</h3><ul>${{bestByBracket.join('')}}</ul></div>
      <div class="brief-box"><h3>Perubahan Harga (${{label}})</h3><ul>${{shiftItems.length ? shiftItems.join('') : '<li>Harga pasar di kategori ini masih sesuai catatan acuan awal.</li>'}}</ul></div>
    `;
  }}

  Plotly.purge('chart-gk-top');
  Plotly.purge('chart-score-top');
  const prefix = activeCat === 'ALL' ? (d => `[${{SHORT_CAT[d.cat] || d.cat}}] `) : (() => '');

  const gkTitleEl = document.getElementById('chart-gk-title');
  const gkDescEl = document.getElementById('chart-gk-desc');
  const gks = [...rows].filter(d => d.residual != null).sort((a,b) => b.residual - a.residual).slice(0, 10).reverse();
  if (gks.length >= 2) {{
    if (gkTitleEl) gkTitleEl.textContent = `10 Produk Paling Layak Beli (${{label}})`;
    if (gkDescEl) gkDescEl.textContent = 'Diurutkan berdasarkan selisih skor di atas rata-rata kelas harganya (value residual).';
    Plotly.newPlot('chart-gk-top', [{{
      x: gks.map(d => d.residual), y: gks.map(d => `${{prefix(d)}}${{d.name}} (${{fmtIDR(d.price).replace('Rp ','')}})`),
      type: 'bar', orientation: 'h', marker: {{ color: '#059669' }}, text: gks.map(d => `+${{d.residual.toFixed(2)}}`), textposition: 'outside'
    }}], {{ ...baseLayout, margin: {{ t: 15, r: 65, b: 40, l: 230 }}, xaxis: {{ ...baseLayout.xaxis, title: 'Value residual' }} }}, {{ responsive: true }});
  }} else {{
    const affordableTopTier = [...rows].filter(d => d.price != null && tierRankScore(d.tier) >= 6.5).sort((a,b) => a.price - b.price || (tierRankScore(b.tier) - tierRankScore(a.tier))).slice(0, 10).reverse();
    if (gkTitleEl) gkTitleEl.textContent = `Tier Tinggi Paling Terjangkau (${{label}})`;
    if (gkDescEl) gkDescEl.textContent = 'Kategori ini dinilai berdasarkan kelas tier; grafik menampilkan pilihan B-tier ke atas yang paling murah.';
    if (affordableTopTier.length) {{
      Plotly.newPlot('chart-gk-top', [{{
        x: affordableTopTier.map(d => d.price / 1e6), y: affordableTopTier.map(d => `${{prefix(d)}}${{d.name}} (${{d.tier}})`),
        type: 'bar', orientation: 'h', marker: {{ color: '#059669' }}, text: affordableTopTier.map(d => fmtIDR(d.price).replace('Rp ','')), textposition: 'outside'
      }}], {{ ...baseLayout, margin: {{ t: 15, r: 75, b: 40, l: 230 }}, xaxis: {{ ...baseLayout.xaxis, title: 'Harga pasar (Juta IDR)' }} }}, {{ responsive: true }});
    }} else {{
      document.getElementById('chart-gk-top').innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:0.82rem;">Belum cukup data harga dan skor regresi untuk grafik ini.</div>';
    }}
  }}

  const scTitleEl = document.getElementById('chart-score-title');
  const scDescEl = document.getElementById('chart-score-desc');
  const tops = [...rows].filter(d => (d.consensus ?? d.score) != null).sort((a,b) => (b.consensus??b.score) - (a.consensus??a.score)).slice(0, 10).reverse();
  if (tops.length >= 2) {{
    if (scTitleEl) scTitleEl.textContent = `10 Skor Gabungan Tertinggi (${{label}})`;
    if (scDescEl) scDescEl.textContent = 'Produk dengan nilai rata-rata tertinggi lintas sumber ulasan dan pengukuran.';
    Plotly.newPlot('chart-score-top', [{{
      x: tops.map(d => d.consensus ?? d.score), y: tops.map(d => `${{prefix(d)}}${{d.name}}`),
      type: 'bar', orientation: 'h', marker: {{ color: '#2563eb' }}, text: tops.map(d => `${{d.consensus ?? d.score}}`), textposition: 'outside'
    }}], {{ ...baseLayout, margin: {{ t: 15, r: 60, b: 40, l: 230 }}, xaxis: {{ ...baseLayout.xaxis, range: [0, 10.6], title: 'Skor gabungan' }} }}, {{ responsive: true }});
  }} else {{
    const topByTier = [...rows].filter(d => tierRankScore(d.tier) > 0).sort((a,b) => tierRankScore(b.tier) - tierRankScore(a.tier) || (a.price ?? 1e12) - (b.price ?? 1e12)).slice(0, 10).reverse();
    if (scTitleEl) scTitleEl.textContent = `10 Tier Teratas (${{label}})`;
    if (scDescEl) scDescEl.textContent = 'Diurutkan menurut peringkat tier (SSS, SS, S+, S, A, B) pada kategori aktif.';
    if (topByTier.length) {{
      Plotly.newPlot('chart-score-top', [{{
        x: topByTier.map(d => tierRankScore(d.tier)), y: topByTier.map(d => `${{prefix(d)}}${{d.name}}`),
        type: 'bar', orientation: 'h', marker: {{ color: '#2563eb' }}, text: topByTier.map(d => d.tier), textposition: 'outside'
      }}], {{ ...baseLayout, margin: {{ t: 15, r: 60, b: 40, l: 230 }}, xaxis: {{ ...baseLayout.xaxis, range: [0, 10.8], title: 'Peringkat setara tier' }} }}, {{ responsive: true }});
    }} else {{
      document.getElementById('chart-score-top').innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:0.82rem;">Belum ada data skor atau tier pada sub-kategori ini.</div>';
    }}
  }}
}}

// TAB HARGA GORENGAN & SIMULASI TOKO
function filterGorSimList() {{
  const sel = document.getElementById('gor-sim-select');
  if (!sel) return;
  const q = (document.getElementById('gor-sim-search')?.value || '').trim().toLowerCase();
  const prev = sel.value;
  let pool = activeCat === 'ALL' ? ALL_DATA : ALL_DATA.filter(d => d.cat === activeCat);
  if (q) pool = ALL_DATA.filter(d => d.name.toLowerCase().includes(q) || d.sheet.toLowerCase().includes(q));
  const list = pool.slice(0, 150);
  sel.innerHTML = list.map(d => `<option value="${{d.id}}">${{d.name}} (${{d.cat}} · Acuan ${{fmtIDR(d.price_kitab || d.price)}})</option>`).join('');
  if (prev && [...sel.options].some(o => o.value === prev)) sel.value = prev;
  onGorSimSelect();
}}

function onGorSimSelect() {{
  const id = Number(document.getElementById('gor-sim-select')?.value);
  const d = ALL_DATA.find(x => x.id === id);
  const pInput = document.getElementById('gor-sim-price');
  if (d && pInput && !pInput.dataset.touched) {{
    pInput.value = d.price ? Math.round(d.price) : '';
  }}
}}

function runGorSim(applySave) {{
  const id = Number(document.getElementById('gor-sim-select')?.value);
  const p = Number(document.getElementById('gor-sim-price')?.value);
  const d = ALL_DATA.find(x => x.id === id);
  const box = document.getElementById('gor-sim-result');
  if (!d || !p || p < 10000) {{
    box.innerHTML = '<div class="note-box">Pilih produk dan masukkan angka harga IDR yang valid (minimal Rp 10.000).</div>';
    return;
  }}
  if (applySave) {{
    priceOverrides[id] = p;
    localStorage.setItem('kitab_audio_price_overrides', JSON.stringify(priceOverrides));
    applyOnePriceOverride(d, p);
    saveUIState();
    refreshAll();
    renderBundle();
    renderWishlist();
  }}
  const info = getGorenganInfo(d, p);
  const alts = findAlternatives(d, 3, p);
  box.innerHTML = `
    <div class="verdict-box" style="margin-top:8px;">
      <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;margin-bottom:10px;">
        <div>
          <span class="gor-badge">${{info.isGorengan ? 'Indikasi Harga Gorengan' : 'Masih Wajar'}}</span>
          <h3 style="margin-top:4px;font-size:1rem;">${{d.name}} di harga ${{fmtIDR(p)}}</h3>
          <div style="font-size:0.79rem;color:var(--muted);">Acuan data: ${{fmtIDR(info.basePrice || d.orig_price)}} · Kategori: ${{d.cat}} (${{d.sheet}})</div>
        </div>
        <div style="text-align:right;">
          <div style="font-size:0.73rem;color:var(--muted);">Selisih vs acuan</div>
          <div style="font-size:1rem;font-weight:700;">${{info.hikePct != null ? (info.hikePct > 0 ? '+' : '') + info.hikePct + '%' : '-'}}</div>
        </div>
      </div>
      ${{info.reason ? `<p style="font-size:0.8rem;margin-bottom:10px;"><strong>Alasan:</strong> ${{info.reason}}</p>` : '<p style="font-size:0.8rem;margin-bottom:10px;">Kenaikan harga masih di bawah ambang 18%, namun Anda tetap dapat membandingkannya dengan alternatif sekelas berikut:</p>'}}
      <div class="alt-box">
        <strong style="font-size:0.78rem;">3 Alternatif di Kategori ${{d.cat}}:</strong>
        ${{alts.map(a => `
          <div class="alt-row">
            <div>
              <strong><a href="javascript:void(0)" onclick="openModal(${{a.item.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{a.item.name}}</a></strong>
              <span class="tier-pill ${{tierClass(a.item.tier_group)}}" style="margin-left:4px;">${{a.item.tier}}</span><br>
              <span style="color:var(--muted);">${{fmtIDR(a.item.price)}} · ${{a.tag}} · Skor ${{effScore(a.item).toFixed(2)}}</span>
            </div>
            <div style="display:flex;gap:5px;">
              <button class="btn-sm" onclick="openModal(${{a.item.id}})">Rincian</button>
              <button class="btn-sm btn-primary" onclick="comparePair(${{d.id}}, ${{a.item.id}})">Adu langsung</button>
            </div>
          </div>
        `).join('')}}
      </div>
    </div>
  `;
}}

function renderGorengan() {{
  filterGorSimList();
  const el = document.getElementById('gorengan-list');
  if (!el) return;
  const mode = document.getElementById('gor-mode')?.value || 'ALL';
  const q = (document.getElementById('gor-search')?.value || '').trim().toLowerCase();

  let items = getFiltered().map(d => ({{ d, info: getGorenganInfo(d) }})).filter(x => x.info.isGorengan);
  if (mode === 'HIKE') items = items.filter(x => x.info.isHike);
  else if (mode === 'OVERPRICE') items = items.filter(x => x.info.isOverprice);
  if (q) items = items.filter(x => x.d.name.toLowerCase().includes(q) || x.d.sheet.toLowerCase().includes(q) || x.d.cat.toLowerCase().includes(q));

  items.sort((a, b) => ((b.info.hikePct ?? -999) - (a.info.hikePct ?? -999)) || ((a.info.residual ?? 99) - (b.info.residual ?? 99)));

  if (!items.length) {{
    el.innerHTML = '<p style="color:var(--muted);">Tidak ada produk yang terindikasi harga gorengan pada filter kategori ini.</p>';
    return;
  }}

  el.innerHTML = items.slice(0, 60).map(({{ d, info }}) => {{
    const alts = findAlternatives(d, 3);
    return `
      <div class="rec-card">
        <div>
          <div class="rec-meta" style="margin-bottom:6px;">
            <span class="gor-badge">${{info.isHike ? 'Naik ' + (info.hikePct > 0 ? '+' : '') + info.hikePct + '%' : 'Overprice'}}</span>
            <span class="lab-badge">${{d.cat}} · ${{d.sheet}}</span>
            <span style="margin-left:auto;text-align:right;">${{formatPriceBadge(d)}}</span>
          </div>
          <h3><a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;">${{d.name}}</a></h3>
          <p class="warn-text" style="margin-top:6px;">${{info.reason}}</p>
        </div>
        <div class="alt-box">
          <strong style="font-size:0.76rem;">Alternatif sepadan (${{d.cat}}):</strong>
          ${{alts.map(a => `
            <div class="alt-row">
              <div>
                <strong><a href="javascript:void(0)" onclick="openModal(${{a.item.id}})" style="color:var(--text);text-decoration:none;">${{a.item.name}}</a></strong><br>
                <span style="color:var(--muted);">${{fmtIDR(a.item.price)}} · ${{a.tag}}</span>
              </div>
              <div style="display:flex;gap:4px;">
                <button class="btn-sm" onclick="openModal(${{a.item.id}})">Rincian</button>
                <button class="btn-sm btn-primary" onclick="comparePair(${{d.id}}, ${{a.item.id}})">Adu</button>
              </div>
            </div>
          `).join('')}}
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;padding-top:4px;border-top:1px solid var(--border);">
          <button class="btn-sm" onclick="openModal(${{d.id}})">Ubah Harga / Detail</button>
          ${{mpButtons(d)}}
        </div>
      </div>
    `;
  }}).join('');
}}

function renderOverview(rows) {{
  const macroCats = CATS.filter(c => c !== 'ALL');
  Plotly.newPlot('chart-cat-overview', [
    {{ x: macroCats.map(c=>c.split(' & ')[0]), y: macroCats.map(c => ALL_DATA.filter(d => d.cat === c).length), name: 'Jumlah produk', type: 'bar', marker: {{ color: '#2563eb' }} }},
    {{ x: macroCats.map(c=>c.split(' & ')[0]), y: macroCats.map(c => (median(ALL_DATA.filter(d => d.cat === c && d.price).map(d => d.price)) || 0)/1e6), name: 'Median harga (juta Rp)', type: 'scatter', mode: 'lines+markers', yaxis: 'y2', line: {{ color: '#d97706', width: 2.6 }} }}
  ], {{
    ...baseLayout, yaxis: {{ ...baseLayout.yaxis, title: 'Produk' }}, yaxis2: {{ title: 'Juta Rp', overlaying: 'y', side: 'right', gridcolor: 'transparent' }},
    legend: {{ orientation: 'h', y: 1.14 }}, margin: {{ t: 30, r: 50, b: 60, l: 45 }}
  }}, {{ responsive: true }});

  const scored = rows.filter(d => d.price && (d.consensus ?? d.score));
  const tierColors = {{ 'S-Tier': '#d97706', 'A-Tier': '#059669', 'B-Tier': '#2563eb', 'C-Tier': '#7c3aed', 'D/E-Tier': '#dc2626' }};
  Plotly.newPlot('chart-scatter', ['S-Tier', 'A-Tier', 'B-Tier', 'C-Tier', 'D/E-Tier'].map(g => {{
    const sub = scored.filter(d => d.tier_group === g);
    return {{
      x: sub.map(d => d.price), y: sub.map(d => d.consensus ?? d.score),
      text: sub.map(d => `<b>${{d.name}}</b><br>${{fmtIDR(d.price)}} | Skor ${{d.consensus ?? d.score}}`),
      hoverinfo: 'text', mode: 'markers', name: g, marker: {{ size: 7, color: tierColors[g], line: {{ color: '#ffffff', width: 0.6 }} }}
    }};
  }}), {{
    ...baseLayout, xaxis: {{ ...baseLayout.xaxis, type: 'log', title: 'Harga pasar (log)' }}, yaxis: {{ ...baseLayout.yaxis, title: 'Skor gabungan' }},
    legend: {{ orientation: 'h', y: 1.14 }}
  }}, {{ responsive: true }});
}}

function renderSegments(rows) {{
  const brackets = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)'];
  Plotly.newPlot('chart-brackets', [
    {{ x: brackets.map(b=>b.split(' (')[0]), y: brackets.map(b => rows.filter(d => d.price_bracket === b).length), name: 'Produk', type: 'bar', marker: {{ color: '#3b82f6' }} }},
    {{ x: brackets.map(b=>b.split(' (')[0]), y: brackets.map(b => {{ const sc = rows.filter(d => d.price_bracket === b && (d.consensus??d.score)).map(d => d.consensus??d.score); return sc.length ? sc.reduce((a,x)=>a+x,0)/sc.length : null; }}), name: 'Rerata skor', type: 'scatter', mode: 'lines+markers', yaxis: 'y2', line: {{ color: '#dc2626', width: 2.6 }} }}
  ], {{
    ...baseLayout, yaxis: {{ ...baseLayout.yaxis, title: 'Produk' }}, yaxis2: {{ title: 'Skor', overlaying: 'y', side: 'right', range: [0, 10], gridcolor: 'transparent' }},
    legend: {{ orientation: 'h', y: 1.14 }}, margin: {{ t: 30, r: 45, b: 60, l: 45 }}
  }}, {{ responsive: true }});

  const sheets = [...new Set(rows.map(d => d.sheet))].slice(0, 16);
  Plotly.newPlot('chart-subcats', [
    {{ x: sheets, y: sheets.map(s => rows.filter(d => d.sheet === s).length), name: 'Produk', type: 'bar', marker: {{ color: '#0891b2' }} }}
  ], {{ ...baseLayout, margin: {{ t: 25, r: 20, b: 95, l: 45 }} }}, {{ responsive: true }});
}}

// DAFTAR LENGKAP
function sortTable(k) {{ if (sortKey === k) sortAsc = !sortAsc; else {{ sortKey = k; sortAsc = false; }} saveUIState(); renderTable(); }}

function renderTable() {{
  const q = document.getElementById('f-search').value.toLowerCase();
  const tier = document.getElementById('f-tier').value;
  const labF = document.getElementById('f-lab').value;
  const genF = document.getElementById('f-genre').value;

  let rows = getFiltered().filter(d => {{
    if (q && !(d.name.toLowerCase().includes(q) || d.specs.toLowerCase().includes(q) || d.sheet.toLowerCase().includes(q) || (d.best_genres||'').toLowerCase().includes(q) || (d.tai_badge||'').toLowerCase().includes(q))) return false;
    if (tier !== 'ALL' && d.tier_group !== tier) return false;
    if (labF === 'MULTI' && (d.source_count || 1) < 2) return false;
    if (labF === 'TRI' && d.source !== '3-Source Verified (Kitab + CSI + ATech)') return false;
    if (labF === 'ATECH' && !d.atech_name) return false;
    if (labF === 'CSI' && !d.csi_name) return false;
    if (labF === 'LIVE_P' && !['Live Tokopedia/Shopee/CSI', 'Harga Pasar ID (Audited)', 'Koreksi Harga User (Live)'].includes(d.price_source) && !d.mp_sold) return false;
    if (labF === 'KITAB_ONLY' && ['CSI-Zone Squiglink Lab', 'ATechReviews Squiglink Lab'].includes(d.source)) return false;
    if (genF !== 'ALL' && !(d.best_genres || '').includes(genF)) return false;
    return true;
  }});

  rows.sort((a, b) => {{
    if (sortKey === 'tier') {{
      const dTier = tierRankScore(a.tier) - tierRankScore(b.tier);
      return sortAsc ? dTier : -dTier;
    }}
    const va = a[sortKey] ?? (sortAsc ? 1e15 : -1e15);
    const vb = b[sortKey] ?? (sortAsc ? 1e15 : -1e15);
    if (typeof va === 'string') return sortAsc ? va.localeCompare(vb) : vb.localeCompare(va);
    return sortAsc ? va - vb : vb - va;
  }});

  document.getElementById('tbody-all').innerHTML = rows.map(d => `
    <tr>
      <td>
        <a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);font-weight:600;text-decoration:none;border-bottom:1px solid var(--border-strong);">${{d.name}}</a>
        ${{d.tai_badge ? `<br><span style="font-size:0.7rem;color:var(--muted);">TAI: ${{d.tai_badge}}</span>` : ''}}
      </td>
      <td><span style="font-size:0.74rem;color:var(--text);font-weight:500;">${{d.source}}</span><br><span style="font-size:0.7rem;color:var(--subtle);">${{d.sheet}}</span></td>
      <td><span class="tier-pill ${{tierClass(d.tier_group)}}">${{d.tier}}</span></td>
      <td>
        ${{formatPriceBadge(d)}}
        ${{d.mp_sold ? `<br><span style="font-size:0.68rem;color:var(--muted);">Rating ${{d.mp_rating || '4.9'}} · ${{d.mp_sold}}</span>` : ''}}
      </td>
      <td><strong>${{d.consensus ?? d.score ?? '-'}}</strong>${{d.meow_score ? `<br><span style="font-size:0.68rem;color:var(--subtle);">Meow: ${{d.meow_score}}</span>` : ''}}</td>
      <td>${{d.lab_score ? `<span class="lab-badge">${{d.lab_score}}</span>` : '-'}}</td>
      <td class="${{(d.residual??0)>=0?'pos':'neg'}}">${{d.residual!=null ? (d.residual>=0?'+':'')+d.residual.toFixed(2) : '-'}}</td>
      <td style="font-size:0.75rem;color:var(--muted);">${{d.best_genres || '-'}}</td>
      <td>
        <div style="display:flex;flex-direction:column;gap:4px;align-items:flex-start;">
          <div style="display:flex;gap:4px;">
            <button class="btn-sm" onclick="sendToCompare(${{d.id}})">Bandingkan</button>
            <button class="btn-sm wish-btn ${{isWished(d.id)?'saved':''}}" onclick="toggleWish(${{d.id}})">${{isWished(d.id)?'Tersimpan':'Simpan'}}</button>
          </div>
          ${{mpButtons(d)}}
        </div>
      </td>
    </tr>
  `).join('');
}}

function openModal(id) {{
  const d = ALL_DATA.find(x => x.id === id);
  if (!d) return;
  document.getElementById('m-title').textContent = d.name;
  document.getElementById('m-sub').textContent = `${{d.source}} · ${{d.cat}} (${{d.sheet}}) · Tier ${{d.tier}}`;
  const gorInfo = getGorenganInfo(d);
  const gorHtml = gorInfo.isGorengan ? `
    <div class="alt-box">
      <div><span class="gor-badge">Indikasi Harga Gorengan</span> <span style="font-size:0.78rem;margin-left:4px;">${{gorInfo.reason}}</span></div>
      <strong style="font-size:0.78rem;margin-top:2px;">Alternatif pengganti di kategori ${{d.cat}}:</strong>
      ${{findAlternatives(d, 3).map(a => `
        <div class="alt-row">
          <div>
            <strong><a href="javascript:void(0)" onclick="openModal(${{a.item.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);">${{a.item.name}}</a></strong>
            <span class="tier-pill ${{tierClass(a.item.tier_group)}}" style="margin-left:4px;">${{a.item.tier}}</span><br>
            <span style="color:var(--muted);">${{fmtIDR(a.item.price)}} · ${{a.tag}}</span>
          </div>
          <button class="btn-sm btn-primary" onclick="closeModal(); comparePair(${{d.id}}, ${{a.item.id}});">Adu langsung</button>
        </div>
      `).join('')}}
    </div>
  ` : '';
  const genreHtml = d.genre_pop != null ? `
    <div style="background:var(--surface-2);padding:12px;border-radius:8px;border:1px solid var(--border);">
      <strong style="color:var(--text);font-size:0.8rem;">Kecocokan per genre (utama: ${{d.best_genres}})</strong>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:6px;margin-top:8px;font-size:0.78rem;color:var(--muted);">
        <div>Pop: <strong style="color:var(--text);">${{d.genre_pop}}</strong></div>
        <div>Rock / Metal: <strong style="color:var(--text);">${{d.genre_rock}}</strong></div>
        <div>EDM / Bass: <strong style="color:var(--text);">${{d.genre_edm}}</strong></div>
        <div>J-Pop / K-Pop: <strong style="color:var(--text);">${{d.genre_jpop}}</strong></div>
        <div>Acoustic / Vokal: <strong style="color:var(--text);">${{d.genre_acoustic}}</strong></div>
        <div>Jazz / Classical: <strong style="color:var(--text);">${{d.genre_classical}}</strong></div>
        <div>Gaming FPS: <strong style="color:var(--text);">${{d.genre_gaming}}</strong></div>
      </div>
    </div>
  ` : '';
  document.getElementById('m-body').innerHTML = `
    <div class="stat-row"><span>Harga pasar</span><span>${{formatPriceBadge(d)}}</span></div>
    <div style="background:var(--surface-2);padding:10px 12px;border-radius:8px;border:1px solid var(--border);display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
      <span style="font-size:0.76rem;color:var(--text);font-weight:600;">Ubah harga pasar (IDR):</span>
      <input type="number" id="override-price-input" value="${{d.price ? Math.round(d.price) : ''}}" placeholder="misal: 350000" style="width:140px;padding:5px 8px;font-size:0.8rem;" />
      <button class="btn-sm btn-primary" onclick="saveCustomPrice(${{d.id}})">Simpan &amp; hitung ulang</button>
      ${{priceOverrides[d.id] ? `<button class="btn-sm" onclick="resetCustomPrice(${{d.id}})">Kembalikan</button>` : ''}}
    </div>
    ${{gorHtml}}
    <div class="stat-row"><span>Kebutuhan daya / DAC</span><span>${{getPowerInfo(d).label}}</span></div>
    <div class="stat-row"><span>Skor gabungan (5 sumber)</span><span><strong>${{d.consensus ?? d.score ?? '-'}} / 10</strong></span></div>
    <div class="stat-row"><span>Kitab / CSI / ATech / Soundmeow</span><span>${{d.kitab_score ?? '-'}} / ${{d.csi_lab_score ?? '-'}} / ${{d.atech_score ?? '-'}} / ${{d.meow_score ?? '-'}}</span></div>
    ${{d.tai_badge ? `
      <div class="note-box" style="margin-bottom:0;">
        <div style="font-weight:700;color:var(--text);font-size:0.81rem;">Komunitas TAI: ${{d.tai_badge}} (${{d.tai_score}}/10)</div>
        <div style="font-size:0.79rem;color:var(--muted);margin-top:4px;">${{d.tai_verdict}}</div>
        ${{d.tai_warning ? `<div style="font-size:0.77rem;color:var(--text);margin-top:4px;"><strong>Catatan:</strong> ${{d.tai_warning}}</div>` : ''}}
      </div>
    ` : ''}}
    ${{genreHtml}}
    <div style="margin-top:4px;">
      <strong style="color:var(--text);font-size:0.81rem;">Ulasan dan spesifikasi</strong>
      <p style="color:var(--muted);margin-top:4px;font-size:0.81rem;line-height:1.6;">${{d.review || d.specs || '-'}}</p>
    </div>
    <div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap;align-items:center;border-top:1px solid var(--border);padding-top:12px;">
      <button class="btn-sm btn-primary" onclick="closeModal(); sendToCompare(${{d.id}});">Bandingkan</button>
      <button class="btn-sm" onclick="closeModal(); openDealCheckFor(${{d.id}});">Cek Worth It</button>
      ${{d.cat === 'IEM' ? `<button class="btn-sm" onclick="closeModal(); openUpgradeFor(${{d.id}});">Cari Upgrade</button>` : ''}}
      ${{mpButtons(d)}}
      ${{d.csi_squig ? `<a class="btn-sm" href="${{d.csi_squig}}" target="_blank">Kurva CSI</a>` : ''}}
      ${{d.atech_squig ? `<a class="btn-sm" href="${{d.atech_squig}}" target="_blank">Kurva ATech</a>` : ''}}
      ${{d.is_custom ? `<button class="btn-sm" style="border-color:#dc2626;color:#b91c1c;" onclick="deleteCustomProduct(${{d.id}}); closeModal();">Hapus Produk Input Sendiri</button>` : ''}}
    </div>
  `;
  document.getElementById('detail-modal').classList.add('open');
}}
function closeModal() {{ document.getElementById('detail-modal').classList.remove('open'); }}

// DAFTAR SIMPAN
let wishlistIds = JSON.parse(localStorage.getItem('kitab_audio_wishlist') || '[]');
function isWished(id) {{ return wishlistIds.includes(id); }}
function saveWishlist() {{
  localStorage.setItem('kitab_audio_wishlist', JSON.stringify(wishlistIds));
  const cntEl = document.getElementById('nav-wish-cnt');
  if (cntEl) cntEl.textContent = wishlistIds.length;
}}
function toggleWish(id) {{
  if (wishlistIds.includes(id)) wishlistIds = wishlistIds.filter(x => x !== id);
  else wishlistIds.push(id);
  saveWishlist();
  renderAdvisor();
  renderTable();
  renderWishlist();
}}
function clearWishlist() {{
  wishlistIds = [];
  saveWishlist();
  renderAdvisor();
  renderTable();
  renderWishlist();
}}
function renderWishlist() {{
  const items = wishlistIds.map(id => ALL_DATA.find(d => d.id === id)).filter(Boolean);
  document.getElementById('wish-total-items').textContent = items.length;
  const totalP = items.reduce((acc, d) => acc + (d.price || 0), 0);
  document.getElementById('wish-total-price').textContent = fmtIDR(totalP);
  const el = document.getElementById('wishlist-cards');
  if (!items.length) {{
    el.innerHTML = '<p style="color:var(--muted);">Daftar simpan masih kosong. Klik tombol <strong>Simpan</strong> pada Pencari Produk atau Daftar Lengkap untuk mengumpulkan kandidat.</p>';
    return;
  }}
  el.innerHTML = items.map(d => `
    <div class="rec-card">
      <div>
        <div class="rec-meta" style="margin-bottom:6px;">
          <span class="tier-pill ${{tierClass(d.tier_group)}}">${{d.tier}}</span>
          <span style="color:var(--muted);font-weight:500;">${{d.sheet}}</span>
          <span style="margin-left:auto;text-align:right;">${{formatPriceBadge(d)}}</span>
        </div>
        <h3>${{d.name}}</h3>
        <div style="font-size:0.75rem;color:var(--muted);margin-top:4px;">Skor: <strong>${{d.consensus ?? d.score ?? '-'}}/10</strong> ${{d.best_genres ? '· '+d.best_genres : ''}}</div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;padding-top:6px;border-top:1px solid var(--border);">
        <div style="display:flex;gap:5px;">
          <button class="btn-sm btn-primary" onclick="openModal(${{d.id}})">Rincian</button>
          <button class="btn-sm" onclick="toggleWish(${{d.id}})">Hapus</button>
        </div>
        ${{mpButtons(d)}}
      </div>
    </div>
  `).join('');
}}
function compareWishlist() {{
  const items = wishlistIds.map(id => ALL_DATA.find(d => d.id === id)).filter(Boolean).slice(0, 4);
  if (items.length < 2) {{ alert('Simpan minimal 2 produk untuk dibandingkan.'); return; }}
  ['cmp-1', 'cmp-2', 'cmp-3', 'cmp-4'].forEach((sid, idx) => {{
    const sel = document.getElementById(sid);
    if (items[idx]) {{
      ensureSelectValue(sid, items[idx].id, () => items[idx].name);
      sel.value = items[idx].id;
    }} else if (idx >= 2) sel.value = '';
  }});
  updateCompare();
  saveUIState();
  switchTab('compare');
}}
function exportWishlistCSV() {{
  const items = wishlistIds.map(id => ALL_DATA.find(d => d.id === id)).filter(Boolean);
  if (!items.length) {{ alert('Daftar simpan masih kosong.'); return; }}
  const hdr = ['Nama Produk', 'Kategori', 'Sub-Kategori', 'Sumber', 'Tier', 'Harga Pasar (IDR)', 'Skor Gabungan', 'Lab FR', 'Value Residual', 'Genre Cocok', 'Catatan TAI', 'Tokopedia', 'Shopee'];
  const rows = items.map(d => [
    d.name, d.cat, d.sheet, d.source, d.tier, d.price ?? '', d.consensus ?? d.score ?? '', d.lab_score ?? '', d.residual ?? '', d.best_genres, d.tai_badge, d.toped_url, d.shopee_url
  ].map(v => `"${{String(v ?? '').replace(/"/g, '""')}}"`).join(','));
  const blob = new Blob([[hdr.join(','), ...rows].join('\\n')], {{ type: 'text/csv;charset=utf-8;' }});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'daftar_simpan_audio.csv';
  a.click();
}}

// SIMULASI PAKET
function setBundleBudget(v) {{ document.getElementById('bnd-budget').value = v; saveUIState(); renderBundle(); }}
function renderBundle() {{
  const totalB = Number(document.getElementById('bnd-budget')?.value) || 1000000;
  const gKey = document.getElementById('bnd-genre')?.value || 'consensus';
  const needDac = (document.getElementById('bnd-dac')?.value || 'YES') === 'YES';

  const allIems = ALL_DATA.filter(d => d.cat === 'IEM' && d.price != null && d.price > 0);
  const allDacs = ALL_DATA.filter(d => d.sheet === 'Dongle DAC' && d.price != null && d.price > 0);
  const allTips = ALL_DATA.filter(d => d.sheet === 'Eartips' && d.price != null && d.price > 0);

  const pickBest = (arr, maxP, sortFn) => [...arr].filter(d => d.price <= maxP).sort(sortFn)[0] || [...arr].sort((a,b) => a.price - b.price)[0];

  const buildPkg = (title, tag, iemShare, dacShare, sortIemFn) => {{
    const dacCap = needDac ? Math.max(110000, Math.round(totalB * dacShare)) : 0;
    const tipCap = totalB >= 450000 ? Math.min(180000, Math.round(totalB * 0.10)) : 0;
    const dac = needDac ? pickBest(allDacs, dacCap, (a,b) => (b.consensus??b.score??0) - (a.consensus??a.score??0)) : null;
    const tip = tipCap > 0 ? pickBest(allTips, tipCap, (a,b) => (a.tier_group==='S-Tier'?0:1) - (b.tier_group==='S-Tier'?0:1) || b.price - a.price) : null;
    const usedAcc = (dac?.price || 0) + (tip?.price || 0);
    const iemCap = Math.max(120000, totalB - usedAcc);
    const iem = pickBest(allIems, iemCap, sortIemFn);
    const sumP = (iem?.price || 0) + usedAcc;
    const sisa = totalB - sumP;
    return {{ title, tag, iem, dac, tip, sumP, sisa }};
  }};

  const scoreFn = d => (gKey === 'consensus' ? (d.consensus ?? d.score ?? 0) : (d[gKey] ?? d.consensus ?? 0));
  const pkgs = [
    buildPkg('Paket 1: Paling Hemat', 'Rasio tertinggi', 0.72, 0.18, (a,b) => ((b.residual??-9) - (a.residual??-9)) || (scoreFn(b) - scoreFn(a))),
    buildPkg('Paket 2: Pilihan Seimbang', 'Terverifikasi lintas sumber', 0.75, 0.18, (a,b) => (((b.source_count||1)>=2?1:0) - ((a.source_count||1)>=2?1:0)) || (scoreFn(b) - scoreFn(a))),
    buildPkg('Paket 3: Fokus Kualitas Suara', 'Skor tertinggi', 0.80, 0.15, (a,b) => (scoreFn(b) - scoreFn(a)) || ((b.consensus??0) - (a.consensus??0)))
  ];

  document.getElementById('bundle-results').innerHTML = pkgs.map(p => `
    <div class="rec-card" style="border-top:3px solid var(--text);">
      <div>
        <div class="rec-meta" style="margin-bottom:8px;">
          <span class="lab-badge">${{p.tag}}</span>
          <span style="margin-left:auto;font-weight:700;color:var(--text);">${{fmtIDR(p.sumP)}}</span>
        </div>
        <h3 style="margin-bottom:10px;">${{p.title}}</h3>
        <div class="stat-row">
          <span>IEM utama</span>
          <span><a href="javascript:void(0)" onclick="openModal(${{p.iem?.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);"><strong>${{p.iem?.name || '-'}}</strong></a><br><small style="color:var(--subtle);">${{fmtIDR(p.iem?.price)}} · Skor ${{scoreFn(p.iem||{{}}).toFixed(2)}}</small></span>
        </div>
        ${{p.dac ? `<div class="stat-row"><span>Dongle DAC</span><span><a href="javascript:void(0)" onclick="openModal(${{p.dac.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);"><strong>${{p.dac.name}}</strong></a><br><small style="color:var(--subtle);">${{fmtIDR(p.dac.price)}} · Tier ${{p.dac.tier}}</small></span></div>` : '<div class="stat-row"><span>Dongle DAC</span><span style="color:var(--subtle);">Tidak disertakan</span></div>'}}
        ${{p.tip ? `<div class="stat-row"><span>Eartips</span><span><a href="javascript:void(0)" onclick="openModal(${{p.tip.id}})" style="color:var(--text);text-decoration:none;border-bottom:1px solid var(--border-strong);"><strong>${{p.tip.name}}</strong></a><br><small style="color:var(--subtle);">${{fmtIDR(p.tip.price)}} · Tier ${{p.tip.tier}}</small></span></div>` : ''}}
        <div class="stat-row">
          <span>Sisa dana</span>
          <span class="${{p.sisa>=0?'pos':'neg'}}">${{p.sisa >= 0 ? 'Sisa ' + fmtIDR(p.sisa) : 'Lebih ' + fmtIDR(Math.abs(p.sisa))}}</span>
        </div>
      </div>
      <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px;">
        ${{p.iem ? `<button class="btn-sm btn-primary" onclick="toggleWish(${{p.iem.id}}); ${{p.dac ? 'toggleWish('+p.dac.id+');' : ''}} alert('Komponen paket ditambahkan ke Daftar Simpan.');">Simpan paket ini</button>` : ''}}
      </div>
    </div>
  `).join('');
}}

// KOREKSI HARGA MANUAL (localStorage, tanpa reload)
let priceOverrides = JSON.parse(localStorage.getItem('kitab_audio_price_overrides') || '{{}}');
function calcBracket(p) {{
  if (!p) return 'Tanpa Harga';
  if (p <= 300000) return '< Rp 300rb (Ultra Budget)';
  if (p <= 1000000) return 'Rp 300rb - 1jt (Budget)';
  if (p <= 3000000) return 'Rp 1jt - 3jt (Mid-Fi)';
  if (p <= 7000000) return 'Rp 3jt - 7jt (Upper-Mid)';
  return '> Rp 7jt (Flagship)';
}}
function applyOnePriceOverride(d, newP) {{
  d.price = Number(newP);
  d.price_source = 'Koreksi Harga User (Live)';
  d.price_bracket = calcBracket(d.price);
  const baseP = d.price_kitab || d.orig_price;
  if (baseP && baseP > 0) d.price_diff_pct = Math.round(((d.price - baseP) / baseP) * 1000) / 10;
  const reg = SUMMARY.regressions && SUMMARY.regressions[d.cat];
  const sc = d.consensus ?? d.score;
  if (reg && sc != null && d.price > 0) {{
    const pred = reg.intercept + reg.slope_per_10x * Math.log10(d.price);
    d.predicted = Math.round(pred * 100) / 100;
    d.residual = Math.round((sc - pred) * 100) / 100;
  }}
}}
function applyAllPriceOverrides() {{
  Object.entries(priceOverrides).forEach(([idStr, p]) => {{
    const d = ALL_DATA.find(x => x.id === Number(idStr));
    if (d && p > 0) applyOnePriceOverride(d, p);
  }});
}}
function saveCustomPrice(id) {{
  const v = Number(document.getElementById('override-price-input').value);
  if (!v || v < 10000) {{ alert('Masukkan angka harga yang wajar (minimal Rp 10.000).'); return; }}
  priceOverrides[id] = v;
  localStorage.setItem('kitab_audio_price_overrides', JSON.stringify(priceOverrides));
  const d = ALL_DATA.find(x => x.id === id);
  if (d) applyOnePriceOverride(d, v);
  saveUIState();
  refreshAll();
  renderBundle();
  renderWishlist();
  openModal(id);
}}
function resetCustomPrice(id) {{
  delete priceOverrides[id];
  localStorage.setItem('kitab_audio_price_overrides', JSON.stringify(priceOverrides));
  const d = ALL_DATA.find(x => x.id === id);
  if (d) {{
    d.price = d.orig_price;
    d.price_source = d.orig_price_source;
    d.price_bracket = d.orig_price_bracket;
    d.price_diff_pct = d.orig_price_diff_pct;
    d.predicted = d.orig_predicted;
    d.residual = d.orig_residual;
  }}
  saveUIState();
  refreshAll();
  renderBundle();
  renderWishlist();
  openModal(id);
}}

// SIMULASI EQ
function populateEqSlot(which, query = '', preserveVal = null) {{
  const sel = document.getElementById('eq-' + which);
  const cnt = document.getElementById('eq-cnt-' + which);
  const cur = preserveVal !== null ? preserveVal : sel.value;
  const q = query.trim().toLowerCase();
  let list = SQUIG.catalog;
  if (q) list = list.filter(c => c.full_name.toLowerCase().includes(q) || c.file.toLowerCase().includes(q));
  sel.innerHTML = '';
  list.forEach(c => {{
    const origIdx = SQUIG.catalog.indexOf(c);
    const o = document.createElement('option');
    o.value = origIdx;
    o.textContent = `${{c.full_name}} (FR ${{c.lab_tonal_score}}/10 | ${{c.tuning_sig}})`;
    sel.appendChild(o);
  }});
  if (cnt) cnt.textContent = q ? `(${{list.length}} cocok)` : '';
  if (cur !== '' && [...sel.options].some(o => o.value == cur)) sel.value = cur;
  else if (q && list.length > 0) sel.value = SQUIG.catalog.indexOf(list[0]);
}}
function filterEqSlot(which) {{ populateEqSlot(which, document.getElementById('eq-search-' + which).value); updateAutoEQ(); saveUIState(); }}
function initAutoEQ() {{
  const findIdx = kw => SQUIG.catalog.findIndex(c => c.full_name.toLowerCase().includes(kw) || c.file.toLowerCase().includes(kw));
  const iSrc = findIdx('cai wenji');
  const iTgt = findIdx('hype 4');
  populateEqSlot('src', '', iSrc >= 0 ? String(iSrc) : '0');
  populateEqSlot('tgt', '', iTgt >= 0 ? String(iTgt) : '1');
  updateAutoEQ();
}}
let lastPeqText = '';
function updateAutoEQ() {{
  const sIdx = Number(document.getElementById('eq-src')?.value);
  const tIdx = Number(document.getElementById('eq-tgt')?.value);
  const src = SQUIG.catalog[sIdx], tgt = SQUIG.catalog[tIdx];
  if (!src || !tgt) return;

  const delta = SQUIG.std_freqs.map((_, i) => Math.round((tgt.fr_curve[i] - src.fr_curve[i]) * 100) / 100);
  const rmseGap = Math.sqrt(delta.reduce((a, x) => a + x * x, 0) / delta.length);
  const feas = Math.round(Math.max(35, Math.min(99, 100 - rmseGap * 11.5)));

  const bands = [
    {{ name: 'Sub-bass shelf', freq: 60, lo: 20, hi: 90, q: 0.7, type: 'LSC (Low Shelf)' }},
    {{ name: 'Mid-bass punch', freq: 160, lo: 100, hi: 260, q: 1.1, type: 'PK (Peaking)' }},
    {{ name: 'Low-mid body', freq: 500, lo: 300, hi: 800, q: 1.2, type: 'PK (Peaking)' }},
    {{ name: 'Upper-mid / pinna', freq: 2500, lo: 1500, hi: 4000, q: 1.4, type: 'PK (Peaking)' }},
    {{ name: 'Kontrol sibilance', freq: 6000, lo: 4500, hi: 8000, q: 2.2, type: 'PK (Peaking)' }},
    {{ name: 'Treble atas', freq: 12000, lo: 9000, hi: 16000, q: 0.8, type: 'HSC (High Shelf)' }}
  ].map(b => {{
    const vals = SQUIG.std_freqs.map((f, i) => (f >= b.lo && f <= b.hi) ? delta[i] : null).filter(v => v != null);
    const avg = vals.length ? vals.reduce((a,x)=>a+x,0)/vals.length : 0;
    const gain = Math.max(-8, Math.min(8, Math.round(avg * 10) / 10));
    return {{ ...b, gain }};
  }});

  const preamp = -Math.max(0, ...bands.map(b => b.gain)) - 0.5;
  lastPeqText = `Preamp: ${{preamp.toFixed(1)}} dB\\n` + bands.map((b, i) => `Filter ${{i+1}}: ON ${{b.type.split(' ')[0]}} Fc ${{b.freq}} Hz Gain ${{b.gain >= 0 ? '+' : ''}}${{b.gain.toFixed(1)}} dB Q ${{b.q}}`).join('\\n');

  document.getElementById('eq-summary-box').innerHTML = `
    <div class="verdict-box" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;">
      <div>
        <div style="font-size:0.72rem;color:var(--muted);font-weight:600;text-transform:uppercase;">Selisih kurva: ${{src.full_name}} ke ${{tgt.full_name}}</div>
        <div style="font-size:1.02rem;color:var(--text);font-weight:700;margin-top:2px;">Tingkat kemiripan setelah EQ: ${{feas}}% (selisih rata-rata ${{rmseGap.toFixed(2)}} dB)</div>
        <div style="font-size:0.79rem;color:var(--muted);margin-top:2px;">${{feas >= 80 ? 'Bentuk kurva dasarnya sudah dekat, sehingga koreksi ringan saja cukup untuk mendekati karakter target.' : (feas >= 65 ? 'Masih dapat didekati lewat 6 band PEQ di bawah memakai Poweramp EQ, Wavelet, atau Peace APO.' : 'Selisih kurvanya cukup lebar. EQ dapat menggeser warna suara, tetapi batas resolusi driver fisik tetap terasa.')}}</div>
      </div>
      <button class="btn-sm btn-primary" style="padding:8px 14px;font-size:0.8rem;" onclick="navigator.clipboard.writeText(lastPeqText); alert('Setelan PEQ berhasil disalin.');">Salin setelan PEQ</button>
    </div>
  `;

  Plotly.newPlot('chart-eq-compare', [
    {{ x: SQUIG.std_freqs, y: src.fr_curve, mode: 'lines', name: 'Sumber: ' + src.full_name, line: {{ color: '#2563eb', width: 2.5 }} }},
    {{ x: SQUIG.std_freqs, y: tgt.fr_curve, mode: 'lines', name: 'Target: ' + tgt.full_name, line: {{ color: '#d97706', width: 2.3, dash: 'dash' }} }}
  ], {{ ...baseLayout, xaxis: {{ ...baseLayout.xaxis, type: 'log', tickvals: [20, 100, 500, 1000, 3000, 8000, 16000] }}, yaxis: {{ ...baseLayout.yaxis, range: [-15, 16], title: 'dB' }}, legend: {{ orientation: 'h', y: 1.14 }} }}, {{ responsive: true }});

  Plotly.newPlot('chart-eq-delta', [
    {{ x: SQUIG.std_freqs, y: delta, type: 'bar', name: 'Koreksi (dB)', marker: {{ color: delta.map(v => v >= 0 ? '#059669' : '#dc2626') }} }}
  ], {{ ...baseLayout, xaxis: {{ ...baseLayout.xaxis, type: 'log', tickvals: [20, 100, 500, 1000, 3000, 8000, 16000] }}, yaxis: {{ ...baseLayout.yaxis, title: 'Gain koreksi (dB)' }} }}, {{ responsive: true }});

  document.getElementById('eq-peq-table').innerHTML = `
    <div class="table-wrap">
      <table>
        <thead><tr><th>Bagian</th><th>Frekuensi</th><th>Tipe Filter</th><th>Gain (dB)</th><th>Q</th><th>Catatan</th></tr></thead>
        <tbody>
          <tr style="background:var(--surface-2);"><td><strong>Preamp</strong></td><td>Semua</td><td>Gain</td><td><strong>${{preamp.toFixed(1)}} dB</strong></td><td>-</td><td>Dipasang agar suara tidak pecah saat gain dinaikkan</td></tr>
          ${{bands.map(b => `<tr><td><strong>${{b.name}}</strong></td><td>${{b.freq}} Hz</td><td>${{b.type}}</td><td class="${{b.gain>=0?'pos':'neg'}}"><strong>${{b.gain>=0?'+':''}}${{b.gain.toFixed(1)}} dB</strong></td><td>${{b.q}}</td><td>${{Math.abs(b.gain)<0.5?'Sudah dekat (boleh dilewati)':(b.gain>0?'Naikkan untuk mengejar target':'Turunkan agar tidak berlebih')}}</td></tr>`).join('')}}
        </tbody>
      </table>
    </div>
  `;
}}

// CEK HARGA WORTH IT & PERBANDINGAN PROMO MULTI-SLOT (localStorage)
const DEAL_SLOTS_KEY = 'katalog_audio_deal_slots_v2';
const DEAL_LEGACY_KEY = 'katalog_audio_deal_list_v1';

function initDefaultDealSlots() {{
  try {{
    const saved = JSON.parse(localStorage.getItem(DEAL_SLOTS_KEY) || 'null');
    if (Array.isArray(saved) && saved.length >= 2) return saved;
  }} catch(e) {{}}
  try {{
    const legacy = JSON.parse(localStorage.getItem(DEAL_LEGACY_KEY) || '[]');
    if (Array.isArray(legacy) && legacy.length > 0) {{
      const res = legacy.map(x => ({{ id: String(x.id ?? ''), price: x.price || '', note: x.note || '', query: '' }}));
      while (res.length < 3) res.push({{ id: '', price: '', note: '', query: '' }});
      return res;
    }}
  }} catch(e) {{}}
  const findByKw = kw => ALL_DATA.find(d => d.cat === 'IEM' && d.price && d.name.toLowerCase().includes(kw));
  const d1 = findByKw('cai wenji') || ALL_DATA.find(d => d.cat === 'IEM' && d.price);
  const d2 = findByKw('red lion') || findByKw('chu 2') || ALL_DATA.find(d => d.cat === 'IEM' && d.price && (!d1 || d.id !== d1.id));
  return [
    {{ id: d1 ? String(d1.id) : '', price: d1 ? Math.round(d1.price) : '', note: '', query: '' }},
    {{ id: d2 ? String(d2.id) : '', price: d2 ? Math.round(d2.price) : '', note: '', query: '' }},
    {{ id: '', price: '', note: '', query: '' }}
  ];
}}

let dealSlots = initDefaultDealSlots();

function saveDealSlots() {{
  localStorage.setItem(DEAL_SLOTS_KEY, JSON.stringify(dealSlots));
  const activeCnt = dealSlots.filter(s => s.id !== '' && Number(s.price) >= 10000).length;
  const badge = document.getElementById('nav-deal-cnt');
  if (badge) badge.textContent = activeCnt;
}}

function evaluateDeal(d, dealPrice, goal = 'balanced', cond = 'new') {{
  const p = Number(dealPrice);
  const normalPrice = d.price || d.price_kitab;
  const discPct = (normalPrice && normalPrice > 0) ? Math.round(((p - normalPrice) / normalPrice) * 1000) / 10 : null;
  const usedRatio = (cond === 'used' && normalPrice && normalPrice > 0) ? Math.round((p / normalPrice) * 100) : null;
  const reg = SUMMARY.regressions && SUMMARY.regressions[d.cat];
  const scBase = d.consensus ?? d.score;
  let predAtDeal = null;
  let resAtDeal = null;
  if (reg && scBase != null && p > 0) {{
    predAtDeal = Math.round((reg.intercept + reg.slope_per_10x * Math.log10(p)) * 100) / 100;
    resAtDeal = Math.round((scBase - predAtDeal) * 100) / 100;
  }}

  const qRaw = (goal && goal.startsWith('genre_') && d[goal] != null) ? d[goal] : effScore(d);
  const valTerm = resAtDeal != null ? Math.max(4.0, Math.min(10.0, 7.2 + resAtDeal * 1.1)) : (qRaw || 6.5);
  let raw10 = 7.0;
  if (goal === 'pure_sound') raw10 = 0.80 * (qRaw || 6.5) + 0.20 * valTerm;
  else if (goal === 'best_value') raw10 = 0.30 * (qRaw || 6.5) + 0.70 * valTerm;
  else if (goal && goal.startsWith('genre_')) raw10 = 0.70 * (qRaw || 6.5) + 0.30 * valTerm;
  else raw10 = 0.55 * (qRaw || 6.5) + 0.45 * valTerm;

  let adj = 0;
  if (cond === 'used' && usedRatio != null) {{
    if (usedRatio >= 85) adj = -2.2;
    else if (usedRatio >= 76) adj = -0.9;
    else if (usedRatio <= 60) adj = 0.75;
    else if (usedRatio <= 70) adj = 0.35;
  }} else if (discPct != null) {{
    if (discPct < 0) adj = Math.min(0.8, Math.abs(discPct) * 0.025);
    else if (discPct > 0) adj = -Math.min(1.8, discPct * 0.05);
  }}
  const worthScore = Math.round(Math.max(25, Math.min(99, (raw10 + adj) * 10)) * 10) / 10;

  let status = 'Kurang Worth It';
  let tierCls = 'tier-C';
  if (cond === 'used' && usedRatio != null) {{
    if (usedRatio >= 85) {{
      status = 'Mending Beli Baru (Bekas Kemahalan)';
      tierCls = 'tier-D';
    }} else if (usedRatio >= 76) {{
      status = 'Bekas Agak Tinggi (Tawar Lagi)';
      tierCls = 'tier-C';
    }} else if (usedRatio <= 62 && (resAtDeal == null || resAtDeal >= 0.8)) {{
      status = 'Sangat Worth It (Bekas)';
      tierCls = 'tier-S';
    }} else if (usedRatio <= 75 && worthScore >= 73) {{
      status = 'Worth It (Bekas)';
      tierCls = 'tier-A';
    }} else {{
      status = 'Cukup Wajar (Bekas)';
      tierCls = 'tier-B';
    }}
  }} else {{
    if ((resAtDeal != null && resAtDeal >= 1.5 && (discPct == null || discPct <= 5)) || (discPct != null && discPct <= -20 && (resAtDeal == null || resAtDeal >= 0.8)) || (worthScore >= 85 && (discPct == null || discPct <= 0))) {{
      status = 'Sangat Worth It';
      tierCls = 'tier-S';
    }} else if (((resAtDeal != null && resAtDeal >= 0.6) || worthScore >= 76) && (discPct == null || discPct <= 8)) {{
      status = 'Worth It';
      tierCls = 'tier-A';
    }} else if (((resAtDeal != null && resAtDeal >= -0.3) || worthScore >= 67) && (discPct == null || discPct <= 15)) {{
      status = 'Cukup Wajar';
      tierCls = 'tier-B';
    }} else if ((discPct != null && discPct >= 20) || (resAtDeal != null && resAtDeal <= -0.8)) {{
      status = 'Tidak Worth It (Kemahalan)';
      tierCls = 'tier-D';
    }}
  }}

  const notes = [];
  if (cond === 'used' && usedRatio != null) {{
    if (usedRatio >= 85) notes.push(`Harga bekas sudah ${{usedRatio}}% dari harga baru (${{fmtIDR(normalPrice)}}); lebih aman beli unit baru bergaransi`);
    else if (usedRatio >= 76) notes.push(`Harga bekas ${{usedRatio}}% dari baru; wajarnya barang seken di kisaran 60%–75% (${{fmtIDR(normalPrice * 0.7)}})`);
    else notes.push(`Harga bekas ${{usedRatio}}% dari harga baru (${{fmtIDR(normalPrice)}}), pastikan cek kondisi driver, nozzle, dan filter sebelum transaksi`);
  }} else if (discPct != null) {{
    if (discPct <= -5) notes.push(`Hemat ${{Math.abs(discPct)}}% dari harga normal ${{fmtIDR(normalPrice)}}`);
    else if (discPct >= 10) notes.push(`Lebih mahal +${{discPct}}% dibanding harga pasar ${{fmtIDR(normalPrice)}}`);
    else notes.push(`Dekat dengan harga pasar normal ${{fmtIDR(normalPrice)}}`);
  }}
  if (resAtDeal != null) {{
    notes.push(`Value residual di harga ini ${{resAtDeal >= 0 ? '+' : ''}}${{resAtDeal.toFixed(2)}} (${{resAtDeal >= 1 ? 'jauh di atas rata-rata kelas harga' : (resAtDeal >= 0 ? 'di atas rata-rata kelas harga' : 'di bawah rata-rata kelas harga')}})`);
  }} else if (d.tier && d.tier !== '-') {{
    notes.push(`Kelas tier ${{d.tier}} di kategori ${{d.cat}}`);
  }}
  if (d.sibilance_db != null && d.sibilance_db > 6.8) {{
    notes.push(`Perhatian treble/sibilance cukup terbuka (+${{d.sibilance_db}} dB), cocok untuk volume sedang`);
  }}

  return {{ dealPrice: p, normalPrice, discPct, usedRatio, cond, predAtDeal, resAtDeal, worthScore, status, tierCls, summary: notes.join(' · ') }};
}}

function populateSingleDealSlotSelect(idx) {{
  const sel = document.getElementById('deal-sel-' + idx);
  const cnt = document.getElementById('deal-cnt-' + idx);
  const slot = dealSlots[idx];
  if (!sel || !slot) return;
  const q = (slot.query || '').trim().toLowerCase();
  let list = [];
  if (q) {{
    list = ALL_DATA.filter(d => d.name.toLowerCase().includes(q) || d.sheet.toLowerCase().includes(q) || d.cat.toLowerCase().includes(q));
  }} else {{
    const pref = ALL_DATA.filter(d => d.cat === 'IEM');
    list = [...pref, ...ALL_DATA.filter(d => d.cat !== 'IEM')];
  }}
  list.sort((a, b) => (a.cat === 'IEM' ? 0 : 1) - (b.cat === 'IEM' ? 0 : 1) || effScore(b) - effScore(a));
  const shown = list.slice(0, 180);
  sel.innerHTML = '<option value="">-- Pilih produk --</option>' +
    shown.map(d => `<option value="${{d.id}}">${{d.name}} (${{d.cat}} · Pasar ${{fmtIDR(d.price)}})</option>`).join('');
  if (slot.id !== '') {{
    ensureSelectValue('deal-sel-' + idx, slot.id, idStr => {{
      const d = ALL_DATA.find(x => x.id === Number(idStr));
      return d ? `${{d.name}} (${{d.cat}} · Pasar ${{fmtIDR(d.price)}})` : null;
    }});
  }}
  if (cnt) cnt.textContent = q ? `(${{list.length}} cocok)` : '';
}}

function renderDealSlots() {{
  const grid = document.getElementById('deal-slots-grid');
  if (!grid) return;
  grid.innerHTML = dealSlots.map((slot, idx) => `
    <div class="compare-card" style="padding:14px;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
        <strong style="font-size:0.86rem;">Kandidat Promo #${{idx + 1}} ${{idx >= 2 ? '(Opsional)' : ''}}</strong>
        ${{idx >= 2
          ? `<button class="btn-sm" onclick="removeDealSlot(${{idx}})">Hapus</button>`
          : `<button class="btn-sm" onclick="clearDealSlot(${{idx}})">Kosongkan</button>`
        }}
      </div>
      <div style="display:flex;flex-direction:column;gap:7px;">
        <div>
          <label style="font-size:0.68rem;color:var(--muted);font-weight:600;text-transform:uppercase;">Cari Produk <span id="deal-cnt-${{idx}}"></span></label>
          <input type="text" id="deal-q-${{idx}}" value="${{String(slot.query || '').replace(/"/g, '&quot;')}}" placeholder="Ketik nama IEM / produk..." oninput="onDealSlotSearch(${{idx}}, this.value)" style="width:100%;margin-top:3px;" />
        </div>
        <div>
          <label style="font-size:0.68rem;color:var(--muted);font-weight:600;text-transform:uppercase;">Produk</label>
          <select id="deal-sel-${{idx}}" onchange="onDealSlotProduct(${{idx}}, this.value)" style="width:100%;margin-top:3px;"></select>
        </div>
        <div style="display:flex;gap:8px;">
          <div style="flex:1;">
            <label style="font-size:0.68rem;color:var(--muted);font-weight:600;text-transform:uppercase;">Harga Didapat (IDR)</label>
            <input type="number" id="deal-price-${{idx}}" value="${{slot.price || ''}}" placeholder="cth: 242000" step="1000" oninput="onDealSlotPrice(${{idx}}, this.value)" style="width:100%;margin-top:3px;" />
          </div>
          <div style="width:108px;">
            <label style="font-size:0.68rem;color:var(--muted);font-weight:600;text-transform:uppercase;">Kondisi</label>
            <select id="deal-cond-${{idx}}" onchange="onDealSlotCond(${{idx}}, this.value)" style="width:100%;margin-top:3px;">
              <option value="new" ${{(slot.cond || 'new') === 'new' ? 'selected' : ''}}>Baru</option>
              <option value="used" ${{slot.cond === 'used' ? 'selected' : ''}}>Bekas</option>
            </select>
          </div>
        </div>
        <div>
          <label style="font-size:0.68rem;color:var(--muted);font-weight:600;text-transform:uppercase;">Catatan Varian / Kelengkapan</label>
          <input type="text" id="deal-note-${{idx}}" value="${{String(slot.note || '').replace(/"/g, '&quot;')}}" placeholder="cth: mic cable, DSP, mulus no box" oninput="onDealSlotNote(${{idx}}, this.value)" style="width:100%;margin-top:3px;" />
        </div>
      </div>
    </div>
  `).join('');
  dealSlots.forEach((_, idx) => populateSingleDealSlotSelect(idx));
  saveDealSlots();
}}

function onDealSlotSearch(idx, val) {{
  if (!dealSlots[idx]) return;
  dealSlots[idx].query = val;
  populateSingleDealSlotSelect(idx);
  saveDealSlots();
}}

function onDealSlotProduct(idx, val) {{
  if (!dealSlots[idx]) return;
  dealSlots[idx].id = val;
  const d = ALL_DATA.find(x => x.id === Number(val));
  const pEl = document.getElementById('deal-price-' + idx);
  if (d && d.price) {{
    dealSlots[idx].price = Math.round(d.price);
    if (pEl) pEl.value = dealSlots[idx].price;
  }} else if (!val) {{
    dealSlots[idx].price = '';
    if (pEl) pEl.value = '';
  }}
  saveDealSlots();
  renderDealCheck();
}}

function onDealSlotPrice(idx, val) {{
  if (!dealSlots[idx]) return;
  dealSlots[idx].price = val === '' ? '' : Number(val);
  saveDealSlots();
  renderDealCheck();
}}

function onDealSlotCond(idx, val) {{
  if (!dealSlots[idx]) return;
  dealSlots[idx].cond = val || 'new';
  saveDealSlots();
  renderDealCheck();
}}

function onDealSlotNote(idx, val) {{
  if (!dealSlots[idx]) return;
  dealSlots[idx].note = val;
  saveDealSlots();
  renderDealCheck();
}}

function addDealSlot() {{
  if (dealSlots.length >= 6) {{
    alert('Maksimal 6 slot pembanding promo sekaligus.');
    return;
  }}
  dealSlots.push({{ id: '', price: '', note: '', query: '' }});
  renderDealSlots();
  renderDealCheck();
}}

function clearDealSlot(idx) {{
  if (!dealSlots[idx]) return;
  dealSlots[idx] = {{ id: '', price: '', note: '', query: '' }};
  renderDealSlots();
  renderDealCheck();
}}

function removeDealSlot(idx) {{
  dealSlots.splice(idx, 1);
  if (dealSlots.length < 2) dealSlots.push({{ id: '', price: '', note: '', query: '' }});
  renderDealSlots();
  renderDealCheck();
}}

function resetDealSlots() {{
  dealSlots = [
    {{ id: '', price: '', note: '', query: '' }},
    {{ id: '', price: '', note: '', query: '' }},
    {{ id: '', price: '', note: '', query: '' }}
  ];
  renderDealSlots();
  renderDealCheck();
}}

function openDealCheckFor(id) {{
  const d = ALL_DATA.find(x => x.id === id);
  if (!d) return;
  let targetIdx = dealSlots.findIndex(s => Number(s.id) === id);
  if (targetIdx < 0) targetIdx = dealSlots.findIndex(s => !s.id);
  if (targetIdx < 0) {{
    if (dealSlots.length < 6) {{
      dealSlots.push({{ id: '', price: '', note: '', query: '' }});
      targetIdx = dealSlots.length - 1;
    }} else {{
      targetIdx = dealSlots.length - 1;
    }}
  }}
  dealSlots[targetIdx] = {{
    id: String(d.id),
    price: d.price ? Math.round(d.price) : 250000,
    note: '',
    query: ''
  }};
  renderDealSlots();
  renderDealCheck();
  switchTab('dealcheck');
}}

function sendDealsToHeadToHead() {{
  const goal = document.getElementById('deal-goal')?.value || 'balanced';
  const ranked = dealSlots
    .map(s => ({{ d: ALL_DATA.find(x => x.id === Number(s.id)), s }}))
    .filter(x => x.d)
    .map(x => ({{ ...x, ev: Number(x.s.price) >= 10000 ? evaluateDeal(x.d, x.s.price, goal) : null }}))
    .sort((a, b) => (b.ev ? b.ev.worthScore : effScore(b.d) * 10) - (a.ev ? a.ev.worthScore : effScore(a.d) * 10))
    .slice(0, 4);
  if (ranked.length < 2) {{
    alert('Pilih minimal 2 produk di slot pembanding dulu.');
    return;
  }}
  ['cmp-1','cmp-2','cmp-3','cmp-4'].forEach((sid, idx) => {{
    const sel = document.getElementById(sid);
    if (ranked[idx]) {{
      ensureSelectValue(sid, ranked[idx].d.id, () => `${{ranked[idx].d.name}} (${{fmtIDR(ranked[idx].d.price)}})`);
      sel.value = String(ranked[idx].d.id);
    }} else if (idx >= 2) sel.value = '';
  }});
  updateCompare();
  saveUIState();
  switchTab('compare');
}}

function renderDealCheck() {{
  saveDealSlots();
  const goal = document.getElementById('deal-goal')?.value || 'balanced';
  const winnerEl = document.getElementById('deal-winner-box');
  const cardsEl = document.getElementById('deal-cards-grid');
  const matrixEl = document.getElementById('deal-matrix-wrap');
  const chartEl = document.getElementById('chart-deal-compare');
  const frEl = document.getElementById('chart-deal-fr');
  if (!winnerEl || !cardsEl || !matrixEl || !chartEl || !frEl) return;

  const evaluated = dealSlots.map((slot, slotIdx) => {{
    const d = ALL_DATA.find(x => x.id === Number(slot.id));
    const p = Number(slot.price);
    if (!d || !p || p < 10000) return null;
    return {{ d, slot, slotIdx, p, ev: evaluateDeal(d, p, goal, slot.cond || 'new') }};
  }}).filter(Boolean).sort((a, b) => b.ev.worthScore - a.ev.worthScore || ((b.ev.resAtDeal ?? -99) - (a.ev.resAtDeal ?? -99)));

  if (!evaluated.length) {{
    winnerEl.innerHTML = '<div class="note-box" style="margin-bottom:0;">Pilih minimal satu produk dan masukkan harga yang Anda dapat di slot di atas untuk melihat status Worth It dan perbandingannya.</div>';
    cardsEl.innerHTML = '';
    matrixEl.innerHTML = '';
    Plotly.purge('chart-deal-compare');
    Plotly.purge('chart-deal-fr');
    chartEl.innerHTML = '';
    frEl.innerHTML = '';
    return;
  }}

  if (evaluated.length >= 2) {{
    const w = evaluated[0], r2 = evaluated[1];
    const cheapestWorth = [...evaluated].filter(x => x.ev.status.includes('Worth It')).sort((a, b) => a.p - b.p)[0];
    const extraCheap = (cheapestWorth && cheapestWorth.d.id !== w.d.id)
      ? `<div style="font-size:0.79rem;color:var(--muted);margin-top:4px;">Opsi paling hemat yang tetap Worth It: <strong>${{cheapestWorth.d.name}}</strong> di harga <strong>${{fmtIDR(cheapestWorth.p)}}</strong> (lebih murah ${{fmtIDR(w.p - cheapestWorth.p)}}).</div>`
      : '';
    winnerEl.innerHTML = `
      <div class="verdict-box">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
          <div>
            <span style="font-size:0.7rem;text-transform:uppercase;letter-spacing:0.06em;color:var(--muted);font-weight:600;">Kesimpulan Perbandingan (${{evaluated.length}} Kandidat Promo)</span>
            <h3 style="font-size:1.1rem;color:var(--text);margin-top:2px;">Paling layak diambil: ${{w.d.name}} pada ${{fmtIDR(w.p)}} (${{w.ev.status}} · Skor ${{w.ev.worthScore}}/100)</h3>
            ${{extraCheap}}
          </div>
          <div style="background:var(--surface);padding:8px 12px;border-radius:8px;border:1px solid var(--border-strong);text-align:right;">
            <div style="font-size:0.7rem;color:var(--muted);">Selisih vs #2 (${{r2.d.name}})</div>
            <div style="font-size:0.94rem;font-weight:700;">+${{(w.ev.worthScore - r2.ev.worthScore).toFixed(1)}} poin</div>
          </div>
        </div>
      </div>
    `;
  }} else {{
    const only = evaluated[0];
    winnerEl.innerHTML = `<div class="note-box" style="margin-bottom:0;"><strong>${{only.d.name}}</strong> pada harga ${{fmtIDR(only.p)}} berstatus <strong>${{only.ev.status}}</strong> (Skor ${{only.ev.worthScore}}/100). Isi produk ke slot berikutnya di atas untuk membandingkan mana yang lebih layak dibeli.</div>`;
  }}

  cardsEl.innerHTML = evaluated.map((x, idx) => {{
    const d = x.d, ev = x.ev;
    const pwr = getPowerInfo(d);
    const condBadge = x.slot.cond === 'used' ? `Bekas · ${{ev.usedRatio ?? '-'}}% dari baru` : 'Baru';
    const discTxt = ev.discPct != null ? `${{ev.discPct > 0 ? '+' : ''}}${{ev.discPct}}% vs normal` : 'Harga acuan';
    const showAlts = ev.status.includes('Kurang') || ev.status.includes('Tidak') || ev.status.includes('Beli Baru') || ev.status.includes('Tawar') || (ev.discPct != null && ev.discPct > 8);
    const alts = showAlts ? findAlternatives(d, 2, x.p) : [];
    return `
      <div class="compare-card" style="border-top: 3px solid ${{SERIES_COLORS[idx] || '#737373'}};">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:6px;flex-wrap:wrap;">
          <span class="tier-pill ${{ev.tierCls}}">#${{idx + 1}} · ${{ev.status}}</span>
          <span class="lab-badge">Skor ${{ev.worthScore}} / 100</span>
        </div>
        <h3><a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;">${{d.name}}</a></h3>
        <div style="font-size:0.74rem;color:var(--muted);margin-bottom:8px;">${{d.cat}} · ${{condBadge}}${{x.slot.note ? ' · <strong>' + x.slot.note + '</strong>' : ''}}</div>
        <div class="stat-row"><span>Harga didapat</span><span><strong>${{fmtIDR(x.p)}}</strong> (${{discTxt}})</span></div>
        <div class="stat-row"><span>Harga baru normal</span><span>${{fmtIDR(ev.normalPrice)}}</span></div>
        <div class="stat-row"><span>Residual di harga ini</span><span class="${{(ev.resAtDeal ?? 0) >= 0 ? 'pos' : 'neg'}}">${{ev.resAtDeal != null ? (ev.resAtDeal >= 0 ? '+' : '') + ev.resAtDeal.toFixed(2) : '-'}}</span></div>
        <div class="stat-row"><span>Skor gabungan / FR</span><span>${{d.consensus ?? d.score ?? d.tier}}${{d.lab_score ? ' / FR ' + d.lab_score : ''}}</span></div>
        <div class="stat-row"><span>Kebutuhan daya</span><span>${{pwr.needDac ? 'Disarankan Dongle DAC' : 'Aman colok HP/laptop'}}</span></div>
        <div class="stat-row"><span>Sub-bass / Sibilance</span><span>${{d.sub_bass_db != null ? '+' + d.sub_bass_db : '-'}} / ${{d.sibilance_db != null ? '+' + d.sibilance_db : '-'}} dB</span></div>
        <p style="font-size:0.76rem;color:var(--muted);margin-top:8px;">${{ev.summary}}</p>
        ${{d.tai_verdict ? `<p style="font-size:0.74rem;color:var(--subtle);margin-top:4px;">Komunitas TAI: ${{d.tai_verdict}}</p>` : ''}}
        ${{alts.length ? `
          <div class="alt-box" style="margin-top:8px;">
            <strong style="font-size:0.74rem;">Alternatif lebih sepadan (${{d.cat}}):</strong>
            ${{alts.map(a => `<div style="font-size:0.73rem;">• <a href="javascript:void(0)" onclick="openModal(${{a.item.id}})" style="color:var(--text);font-weight:600;">${{a.item.name}}</a> (${{fmtIDR(a.item.price)}}) · ${{a.tag}}</div>`).join('')}}
          </div>
        ` : ''}}
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-top:10px;padding-top:8px;border-top:1px solid var(--border);flex-wrap:wrap;">
          <button class="btn-sm" onclick="openModal(${{d.id}})">Rincian</button>
          ${{mpButtons(d)}}
        </div>
      </div>
    `;
  }}).join('');

  if (evaluated.length >= 2) {{
    const dealMetrics = [
      {{ label: 'Kondisi unit', higherBetter: null, get: x => x.slot.cond === 'used' ? `Bekas (${{x.ev.usedRatio ?? '-'}}% baru)` : 'Baru', fmt: v => v }},
      {{ label: 'Harga promo didapat (lebih murah)', higherBetter: false, get: x => x.p, fmt: v => fmtIDR(v) }},
      {{ label: 'Selisih vs harga baru (%)', higherBetter: false, get: x => x.ev.discPct, fmt: v => v != null ? (v > 0 ? '+' : '') + v + '%' : '-' }},
      {{ label: 'Skor Worth It (0–100)', higherBetter: true, get: x => x.ev.worthScore, fmt: v => v + ' / 100' }},
      {{ label: 'Value residual di harga ini', higherBetter: true, get: x => x.ev.resAtDeal, fmt: v => v != null ? (v >= 0 ? '+' : '') + v.toFixed(2) : '-' }},
      {{ label: 'Skor gabungan (5 sumber)', higherBetter: true, get: x => x.d.consensus ?? x.d.score, fmt: v => v != null ? v + ' / 10' : '-' }},
      {{ label: 'Kitab Audio (spreadsheet)', higherBetter: true, get: x => x.d.kitab_score, fmt: v => v != null ? v + ' / 10' : '-' }},
      {{ label: 'Pengukuran CSI-Zone', higherBetter: true, get: x => x.d.csi_lab_score, fmt: v => v != null ? v + ' / 10' : '-' }},
      {{ label: 'Pengukuran ATechReviews', higherBetter: true, get: x => x.d.atech_score, fmt: v => v != null ? v + ' / 10' : '-' }},
      {{ label: 'Soundmeow global', higherBetter: true, get: x => x.d.meow_score, fmt: v => v != null ? v + ' / 10' : '-' }},
      {{ label: 'Penilaian komunitas TAI', higherBetter: true, get: x => x.d.tai_score, fmt: v => v != null ? v + ' / 10' : '-' }},
      {{ label: 'Deviasi target RMSE (lebih kecil dekat)', higherBetter: false, get: x => x.d.rmse_db, fmt: v => v != null ? v + ' dB' : '-' }},
      {{ label: 'Sub-bass 20–80 Hz', higherBetter: true, get: x => x.d.sub_bass_db, fmt: v => v != null ? (v >= 0 ? '+' : '') + v + ' dB' : '-' }},
      {{ label: 'Mid-bass 80–250 Hz', higherBetter: true, get: x => x.d.mid_bass_db, fmt: v => v != null ? (v >= 0 ? '+' : '') + v + ' dB' : '-' }},
      {{ label: 'Upper-mid 1,5–4 kHz', higherBetter: true, get: x => x.d.upper_mid_db, fmt: v => v != null ? (v >= 0 ? '+' : '') + v + ' dB' : '-' }},
      {{ label: 'Puncak sibilance (lebih rendah aman)', higherBetter: false, get: x => x.d.sibilance_db, fmt: v => v != null ? (v >= 0 ? '+' : '') + v + ' dB' : '-' }},
      {{ label: 'Genre cocok', higherBetter: null, get: x => x.d.best_genres || '-', fmt: v => v || '-' }}
    ];

    const mRows = dealMetrics.map(m => {{
      const vals = evaluated.map(x => m.get(x));
      const nums = vals.filter(v => typeof v === 'number' && !Number.isNaN(v));
      const bestVal = (m.higherBetter != null && nums.length >= 2) ? (m.higherBetter ? Math.max(...nums) : Math.min(...nums)) : null;
      const cells = vals.map(v => {{
        const isWin = bestVal != null && v === bestVal;
        return `<td style="${{isWin ? 'background:#111111;color:#ffffff;font-weight:600;' : ''}}">${{m.fmt(v)}}</td>`;
      }}).join('');
      return `<tr><td><strong>${{m.label}}</strong></td>${{cells}}</tr>`;
    }}).join('');

    matrixEl.innerHTML = `
      <div class="table-wrap">
        <table>
          <thead><tr><th>Parameter Perbandingan</th>${{evaluated.map((x, idx) => `<th style="border-bottom:3px solid ${{SERIES_COLORS[idx] || '#737373'}};color:var(--text);">#${{idx + 1}} ${{x.d.name}} (${{fmtIDR(x.p)}})</th>`).join('')}}</tr></thead>
          <tbody>${{mRows}}</tbody>
        </table>
      </div>
    `;
  }} else {{
    matrixEl.innerHTML = '';
  }}

  Plotly.purge('chart-deal-compare');
  const traces = [{{
    x: evaluated.map(x => x.p),
    y: evaluated.map(x => effScore(x.d)),
    text: evaluated.map((x, idx) => `#${{idx + 1}} ${{x.d.name}} (${{fmtIDR(x.p)}})`),
    hovertext: evaluated.map(x => `<b>${{x.d.name}}</b><br>Harga promo: ${{fmtIDR(x.p)}}<br>Skor: ${{effScore(x.d).toFixed(2)}}<br>Status: ${{x.ev.status}}`),
    hoverinfo: 'text',
    mode: 'markers+text',
    textposition: 'top center',
    name: 'Kandidat Promo',
    marker: {{ size: evaluated.map((_, idx) => idx === 0 ? 12 : 9), color: evaluated.map((_, idx) => SERIES_COLORS[idx] || '#737373'), line: {{ color: '#ffffff', width: 1 }} }}
  }}];
  const regIem = SUMMARY.regressions && SUMMARY.regressions['IEM'];
  if (regIem && evaluated.some(x => x.d.cat === 'IEM')) {{
    const ps = evaluated.map(x => x.p);
    const minP = Math.max(50000, Math.min(...ps) * 0.8), maxP = Math.max(...ps) * 1.2;
    traces.push({{
      x: [minP, maxP],
      y: [regIem.intercept + regIem.slope_per_10x * Math.log10(minP), regIem.intercept + regIem.slope_per_10x * Math.log10(maxP)],
      mode: 'lines', name: 'Rata-rata kelas harga IEM', line: {{ color: '#64748b', width: 1.8, dash: 'dash' }}
    }});
  }}
  Plotly.newPlot('chart-deal-compare', traces, {{
    ...baseLayout,
    xaxis: {{ ...baseLayout.xaxis, type: 'log', title: 'Harga Promo Didapat (IDR, log)' }},
    yaxis: {{ ...baseLayout.yaxis, title: 'Skor Kualitas / Tier' }},
    legend: {{ orientation: 'h', y: 1.14 }},
    margin: {{ t: 28, r: 24, b: 48, l: 48 }}
  }}, {{ responsive: true }});

  Plotly.purge('chart-deal-fr');
  const withFr = evaluated.filter(x => Array.isArray(x.d.fr_curve) && x.d.fr_curve.length);
  if (withFr.length) {{
    Plotly.newPlot('chart-deal-fr', [
      {{ x: SQUIG.std_freqs, y: SQUIG.target_db, mode: 'lines', name: 'Target', line: {{ color: '#64748b', width: 1.6, dash: 'dot' }} }},
      ...withFr.map((x, idx) => ({{
        x: SQUIG.std_freqs, y: x.d.fr_curve, mode: 'lines', name: x.d.name,
        line: {{ color: SERIES_COLORS[idx] || '#737373', width: idx === 0 ? 2.6 : 2.2, dash: SERIES_DASH[idx] || 'solid' }}
      }}))
    ], {{
      ...baseLayout,
      xaxis: {{ ...baseLayout.xaxis, type: 'log', tickvals: [20, 100, 500, 1000, 3000, 8000, 16000] }},
      yaxis: {{ ...baseLayout.yaxis, range: [-15, 16], title: 'dB' }},
      legend: {{ orientation: 'h', y: 1.16 }},
      margin: {{ t: 28, r: 14, b: 40, l: 40 }}
    }}, {{ responsive: true }});
  }} else {{
    frEl.innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:0.82rem;">Kurva FR belum tersedia untuk kandidat yang dipilih.</div>';
  }}
}}

// PANDUAN CEPAT PEMULA (4 LANGKAH)
const WIZ_OPTS = {{
  cat: [
    {{ v: 'IEM', l: 'IEM (Earphone Kabel)' }},
    {{ v: 'TWS & OWS', l: 'TWS / Wireless' }},
    {{ v: 'Headphone & Headset', l: 'Headphone' }},
    {{ v: 'Speaker & Soundbar', l: 'Speaker' }},
    {{ v: 'DAC, Amp & DAP', l: 'Dongle DAC / DAP' }},
    {{ v: 'Mikrofon', l: 'Mikrofon' }},
    {{ v: 'Eartips', l: 'Eartips' }}
  ],
  budget: [
    {{ v: 300000, l: '≤ 300rb' }},
    {{ v: 600000, l: '≤ 600rb' }},
    {{ v: 1000000, l: '≤ 1 Juta' }},
    {{ v: 2500000, l: '≤ 2,5 Juta' }},
    {{ v: 5000000, l: '≤ 5 Juta' }},
    {{ v: 500000000, l: 'Bebas' }}
  ],
  use: [
    {{ v: 'all', l: 'Serba Bisa / Harian' }},
    {{ v: 'genre_pop', l: 'Pop & Musik Modern' }},
    {{ v: 'genre_rock', l: 'Rock / Metal' }},
    {{ v: 'genre_edm', l: 'EDM / Hip-Hop' }},
    {{ v: 'genre_jpop', l: 'J-Pop / K-Pop / Anime' }},
    {{ v: 'genre_acoustic', l: 'Akustik & Vokal' }},
    {{ v: 'genre_gaming', l: 'Game FPS / Call' }}
  ],
  taste: [
    {{ v: 'balanced', l: 'Aman & Seimbang' }},
    {{ v: 'bass', l: 'Bass Terasa Nendang' }},
    {{ v: 'vocal', l: 'Vokal Jelas & Bersih' }},
    {{ v: 'antisib', l: 'Sensitif Treble (Anti-Pedas)' }},
    {{ v: 'smallear', l: 'Telinga Kecil (Nozzle Ramping)' }}
  ]
}};

function setWiz(field, val) {{
  wizState[field] = field === 'budget' ? Number(val) : val;
  saveUIState();
  renderWizard();
}}

function renderWizard() {{
  const mapGrp = (elId, field, arr) => {{
    const el = document.getElementById(elId);
    if (!el) return;
    el.innerHTML = arr.map(o => `<button class="pill-choice ${{String(wizState[field]) === String(o.v) ? 'active' : ''}}" onclick="setWiz('${{field}}', '${{o.v}}')">${{o.l}}</button>`).join('');
  }};
  mapGrp('wiz-cat-pills', 'cat', WIZ_OPTS.cat);
  mapGrp('wiz-budget-pills', 'budget', WIZ_OPTS.budget);
  mapGrp('wiz-use-pills', 'use', WIZ_OPTS.use);
  mapGrp('wiz-taste-pills', 'taste', WIZ_OPTS.taste);

  const outEl = document.getElementById('wizard-results');
  if (!outEl) return;

  let pool = ALL_DATA.filter(d => d.cat === wizState.cat && !getGorenganInfo(d).isGorengan);
  let withinB = wizState.budget < 500000000 ? pool.filter(d => d.price != null && d.price <= wizState.budget) : pool;
  if (!withinB.length) withinB = pool.filter(d => d.price != null).sort((a, b) => a.price - b.price);
  if (!withinB.length) withinB = pool;

  if (wizState.taste === 'antisib') {{
    const f = withinB.filter(d => (d.sibilance_db == null || d.sibilance_db <= 5.8) && !(d.tai_warning || '').toLowerCase().includes('bright'));
    if (f.length >= 2) withinB = f;
  }} else if (wizState.taste === 'smallear') {{
    const f = withinB.filter(d => !(d.tai_warning || '').toLowerCase().includes('nozzle') || !(d.tai_warning || '').toLowerCase().includes('besar'));
    if (f.length >= 2) withinB = f;
  }}

  const scoreItem = d => {{
    let sc = effScore(d) * 1.0 + (d.residual ?? 0) * 0.45 + ((d.source_count || 1) >= 2 ? 0.5 : 0);
    if (wizState.use !== 'all' && d[wizState.use] != null) sc += (d[wizState.use] - 7.5) * 0.9;
    if (wizState.taste === 'bass' && d.sub_bass_db != null) sc += d.sub_bass_db * 0.12;
    if (wizState.taste === 'vocal' && d.upper_mid_db != null) sc += Math.min(8, d.upper_mid_db) * 0.12;
    if (wizState.taste === 'antisib' && d.sibilance_db != null) sc -= Math.max(0, d.sibilance_db - 5.5) * 0.3;
    return sc;
  }};

  const sorted = [...withinB].sort((a, b) => scoreItem(b) - scoreItem(a));
  const p1 = sorted[0];
  const cheaperCandidates = sorted.slice(1).filter(x => x.price && (!p1?.price || x.price < p1.price * 0.85));
  const p2 = cheaperCandidates[0] || sorted[1];
  const p3 = sorted.find(x => x.id !== p1?.id && x.id !== p2?.id) || sorted[2];
  const picks = [
    p1 ? {{ d: p1, badge: 'Pilihan #1 Paling Aman' }} : null,
    p2 && p2.id !== p1?.id ? {{ d: p2, badge: 'Alternatif Lebih Hemat' }} : null,
    p3 && p3.id !== p1?.id && p3.id !== p2?.id ? {{ d: p3, badge: 'Opsi Pembanding Lain' }} : null
  ].filter(Boolean);

  if (!picks.length) {{
    outEl.innerHTML = '<p style="color:var(--muted);">Belum ada produk yang cocok untuk kombinasi ini.</p>';
    return;
  }}

  outEl.innerHTML = picks.map(({{ d, badge }}) => {{
    const pwr = getPowerInfo(d);
    let simpleDesc = 'Suaranya seimbang untuk pemakaian harian tanpa membuat telinga cepat lelah.';
    if (wizState.taste === 'bass') simpleDesc = 'Porsi bass lebih berisi sehingga ketukan drum dan musik modern terasa bertenaga.';
    else if (wizState.taste === 'vocal') simpleDesc = 'Suara vokal terdengar jelas dan bersih di depan instrumen.';
    else if (wizState.taste === 'antisib') simpleDesc = 'Suara atasnya lebih kalem dan minim desis tajam sehingga nyaman dipakai lama.';
    else if (d.tai_verdict) simpleDesc = d.tai_verdict;

    return `
      <div class="rec-card">
        <div>
          <div class="rec-meta" style="margin-bottom:8px;">
            <span class="tier-pill ${{tierClass(d.tier_group)}}">${{badge}}</span>
            <span style="margin-left:auto;text-align:right;">${{formatPriceBadge(d)}}</span>
          </div>
          <h3>${{d.name}}</h3>
          <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:6px;">
            <span class="power-tag">${{pwr.label}}</span>
          </div>
          <p style="font-size:0.79rem;color:var(--text);margin-top:8px;">${{simpleDesc}}</p>
          ${{d.tai_warning ? `<p class="warn-text">Perhatian: ${{d.tai_warning}}</p>` : ''}}
        </div>
        <div class="rec-reason">Skor gabungan <strong>${{d.consensus ?? d.score ?? d.tier}}</strong>${{d.best_genres ? ' · Cocok untuk: ' + d.best_genres : ''}}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;padding-top:6px;border-top:1px solid var(--border);">
          <div style="display:flex;gap:5px;">
            <button class="btn-sm btn-primary" onclick="openModal(${{d.id}})">Rincian</button>
            <button class="btn-sm" onclick="openDealCheckFor(${{d.id}})">Cek Harga</button>
          </div>
          ${{mpButtons(d)}}
        </div>
      </div>
    `;
  }}).join('');
}}

// PENCARI JALUR UPGRADE
function calcFrRmse(c1, c2) {{
  if (!Array.isArray(c1) || !Array.isArray(c2) || !c1.length || c1.length !== c2.length) return null;
  let sum = 0;
  for (let i = 0; i < c1.length; i++) {{
    const diff = c1[i] - c2[i];
    sum += diff * diff;
  }}
  return Math.sqrt(sum / c1.length);
}}

function filterUpgBaseList() {{
  const sel = document.getElementById('upg-select');
  const cnt = document.getElementById('upg-cnt-label');
  if (!sel) return;
  const prev = sel.value;
  const q = (document.getElementById('upg-search')?.value || '').trim().toLowerCase();
  let list = ALL_DATA.filter(d => d.cat === 'IEM');
  if (q) list = list.filter(d => d.name.toLowerCase().includes(q) || d.sheet.toLowerCase().includes(q));
  list.sort((a, b) => (Array.isArray(b.fr_curve) ? 1 : 0) - (Array.isArray(a.fr_curve) ? 1 : 0) || effScore(b) - effScore(a));
  const shown = list.slice(0, 220);
  sel.innerHTML = shown.map(d => `<option value="${{d.id}}">${{d.name}} (${{fmtIDR(d.price)}} · Skor ${{effScore(d).toFixed(2)}})</option>`).join('');
  if (prev && [...sel.options].some(o => o.value === prev)) {{
    sel.value = prev;
  }} else if (!prev && shown.length) {{
    const def = shown.find(d => d.name.toLowerCase().includes('chu 2')) || shown.find(d => d.name.toLowerCase().includes('cai wenji')) || shown[0];
    sel.value = String(def.id);
  }} else if (q && shown.length) {{
    sel.value = String(shown[0].id);
  }}
  if (cnt) cnt.textContent = q ? `(${{list.length}} cocok)` : '';
}}

function setUpgBudget(v) {{
  document.getElementById('upg-budget').value = v;
  saveUIState();
  renderUpgradePath();
}}

function openUpgradeFor(id) {{
  const d = ALL_DATA.find(x => x.id === id);
  if (!d) return;
  const sEl = document.getElementById('upg-search');
  if (sEl) sEl.value = '';
  filterUpgBaseList();
  ensureSelectValue('upg-select', id, () => `${{d.name}} (${{fmtIDR(d.price)}})`);
  document.getElementById('upg-select').value = String(id);
  const bEl = document.getElementById('upg-budget');
  if (bEl && d.price && Number(bEl.value) <= d.price) bEl.value = Math.round(d.price * 3.5);
  renderUpgradePath();
  saveUIState();
  switchTab('upgrade');
}}

function renderUpgradePath() {{
  const sel = document.getElementById('upg-select');
  const baseInfoEl = document.getElementById('upg-base-info');
  const simEl = document.getElementById('upg-similar-cards');
  const conEl = document.getElementById('upg-contrast-cards');
  const chartEl = document.getElementById('chart-upg-fr');
  if (!sel || !baseInfoEl || !simEl || !conEl || !chartEl) return;

  const base = ALL_DATA.find(d => d.id === Number(sel.value));
  const maxB = Number(document.getElementById('upg-budget')?.value) || 500000000;
  const taste = document.getElementById('upg-taste')?.value || 'all';
  if (!base) {{
    baseInfoEl.innerHTML = '';
    simEl.innerHTML = '';
    conEl.innerHTML = '';
    return;
  }}

  const baseSc = effScore(base);
  const pwrBase = getPowerInfo(base);
  baseInfoEl.innerHTML = `
    <div class="verdict-box" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
      <div>
        <span style="font-size:0.7rem;text-transform:uppercase;letter-spacing:0.05em;color:var(--muted);font-weight:600;">IEM acuan saat ini</span>
        <h3 style="font-size:1.05rem;margin-top:2px;">${{base.name}} (${{fmtIDR(base.price)}})</h3>
        <div style="font-size:0.78rem;color:var(--muted);">Skor ${{baseSc.toFixed(2)}}/10 · ${{base.tuning_sig || base.sheet}}${{base.sub_bass_db != null ? ` · Sub-bass +${{base.sub_bass_db}} dB, Sibilance +${{base.sibilance_db}} dB` : ''}}</div>
      </div>
      <span class="power-tag">${{pwrBase.label}}</span>
    </div>
  `;

  let cands = ALL_DATA.filter(d => d.cat === 'IEM' && d.id !== base.id && d.price != null && d.price <= maxB && !getGorenganInfo(d).isGorengan);
  let realUpgrades = cands.filter(d => effScore(d) > baseSc + 0.08 && (!base.price || d.price >= base.price * 0.9));
  if (realUpgrades.length < 4) realUpgrades = cands.filter(d => effScore(d) >= baseSc - 0.15);

  if (taste === 'bassier') {{
    const f = realUpgrades.filter(d => d.sub_bass_db != null && base.sub_bass_db != null ? d.sub_bass_db >= base.sub_bass_db + 1.0 : true);
    if (f.length >= 2) realUpgrades = f;
  }} else if (taste === 'warmer') {{
    const f = realUpgrades.filter(d => (d.sibilance_db == null || d.sibilance_db <= 6.2) && ((d.mid_bass_db ?? 3) >= 2.5));
    if (f.length >= 2) realUpgrades = f;
  }} else if (taste === 'cleaner') {{
    const f = realUpgrades.filter(d => (d.rmse_db == null || d.rmse_db <= 3.0) && (d.upper_mid_db == null || d.upper_mid_db >= 5.5));
    if (f.length >= 2) realUpgrades = f;
  }}

  const enriched = realUpgrades.map(d => {{
    const rmse = calcFrRmse(base.fr_curve, d.fr_curve);
    const simPct = rmse != null ? Math.max(30, Math.min(99, Math.round(100 - rmse * 12))) : null;
    let featDist = 2.0;
    if (rmse != null) featDist = rmse;
    else if (d.sub_bass_db != null && base.sub_bass_db != null) {{
      featDist = Math.abs(d.sub_bass_db - base.sub_bass_db) * 0.35 + Math.abs((d.upper_mid_db || 6) - (base.upper_mid_db || 6)) * 0.45;
    }}
    return {{ d, rmse, simPct, featDist, scoreGain: Math.round((effScore(d) - baseSc) * 100) / 100 }};
  }});

  const similarList = [...enriched].sort((a, b) => a.featDist - b.featDist || b.scoreGain - a.scoreGain).slice(0, 4);
  const similarIds = new Set(similarList.map(x => x.d.id));
  const contrastList = [...enriched].filter(x => !similarIds.has(x.d.id))
    .sort((a, b) => (b.featDist >= 2.0 ? 1 : 0) - (a.featDist >= 2.0 ? 1 : 0) || b.scoreGain - a.scoreGain)
    .slice(0, 4);

  const renderUpgCard = (x, labelTag) => {{
    const d = x.d;
    const pwr = getPowerInfo(d);
    const diffP = base.price && d.price ? d.price - base.price : null;
    return `
      <div class="compare-card" style="padding:14px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap;margin-bottom:4px;">
          <span class="tier-pill ${{tierClass(d.tier_group)}}">${{labelTag}} · ${{d.tier}}</span>
          <span class="lab-badge">${{x.simPct != null ? 'Mirip ' + x.simPct + '%' : (d.tuning_sig || d.sheet)}}</span>
        </div>
        <h3><a href="javascript:void(0)" onclick="openModal(${{d.id}})" style="color:var(--text);text-decoration:none;">${{d.name}}</a></h3>
        <div style="font-size:0.78rem;color:var(--muted);margin:4px 0;">
          <strong>${{fmtIDR(d.price)}}</strong>${{diffP != null && diffP > 0 ? ` (nambah ${{fmtIDR(diffP)}})` : ''}} · Skor <strong>${{effScore(d).toFixed(2)}}</strong> (${{x.scoreGain >= 0 ? '+' : ''}}${{x.scoreGain}})
        </div>
        <div style="margin-bottom:6px;"><span class="power-tag">${{pwr.label}}</span></div>
        <div style="display:flex;gap:6px;flex-wrap:wrap;">
          <button class="btn-sm" onclick="openModal(${{d.id}})">Rincian</button>
          <button class="btn-sm btn-primary" onclick="comparePair(${{base.id}}, ${{d.id}})">Adu dengan ${{base.name}}</button>
          <button class="btn-sm" onclick="openDealCheckFor(${{d.id}})">Cek Harga</button>
        </div>
      </div>
    `;
  }};

  simEl.innerHTML = similarList.length
    ? similarList.map((x, idx) => renderUpgCard(x, `Searah #${{idx + 1}}`)).join('')
    : '<p style="color:var(--muted);font-size:0.82rem;">Tidak ditemukan kandidat upgrade searah di batas dana ini. Naikkan anggaran upgrade di atas.</p>';

  conEl.innerHTML = contrastList.length
    ? contrastList.map((x, idx) => renderUpgCard(x, `Kontras #${{idx + 1}}`)).join('')
    : '<p style="color:var(--muted);font-size:0.82rem;">Tidak ada kandidat kontras tambahan di rentang harga ini.</p>';

  Plotly.purge('chart-upg-fr');
  const topSim = similarList[0]?.d;
  const frTraces = [{{ x: SQUIG.std_freqs, y: SQUIG.target_db, mode: 'lines', name: 'Target Harman/Balanced', line: {{ color: '#94a3b8', width: 1.6, dash: 'dot' }} }}];
  if (Array.isArray(base.fr_curve) && base.fr_curve.length) {{
    frTraces.push({{ x: SQUIG.std_freqs, y: base.fr_curve, mode: 'lines', name: 'Sekarang: ' + base.name, line: {{ color: '#64748b', width: 2.2, dash: 'dash' }} }});
  }}
  if (topSim && Array.isArray(topSim.fr_curve) && topSim.fr_curve.length) {{
    frTraces.push({{ x: SQUIG.std_freqs, y: topSim.fr_curve, mode: 'lines', name: 'Upgrade #1: ' + topSim.name, line: {{ color: '#2563eb', width: 2.7 }} }});
  }}
  if (frTraces.length > 1) {{
    Plotly.newPlot('chart-upg-fr', frTraces, {{
      ...baseLayout,
      xaxis: {{ ...baseLayout.xaxis, type: 'log', tickvals: [20, 100, 500, 1000, 3000, 8000, 16000] }},
      yaxis: {{ ...baseLayout.yaxis, range: [-15, 16], title: 'dB' }},
      legend: {{ orientation: 'h', y: 1.14 }},
      margin: {{ t: 28, r: 16, b: 40, l: 42 }}
    }}, {{ responsive: true }});
  }} else {{
    chartEl.innerHTML = '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:0.82rem;">Salah satu model belum memiliki kurva pengukuran FR di database.</div>';
  }}
}}

// KAMUS ISTILAH
function openGlossary() {{ document.getElementById('glossary-modal')?.classList.add('open'); }}
function closeGlossary() {{ document.getElementById('glossary-modal')?.classList.remove('open'); }}

// LINK BAGIKAN HASIL (SHAREABLE URL)
function copyShareUrl(mode) {{
  const params = new URLSearchParams();
  params.set('tab', mode);
  if (mode === 'dealcheck') {{
    params.set('goal', document.getElementById('deal-goal')?.value || 'balanced');
    const enc = dealSlots.filter(s => s.id !== '' && Number(s.price) >= 10000)
      .map(s => `${{s.id}}:${{Math.round(s.price)}}:${{s.cond || 'new'}}:${{encodeURIComponent(s.note || '')}}`).join('|');
    params.set('deals', enc);
  }} else if (mode === 'compare') {{
    params.set('goal', document.getElementById('cmp-goal')?.value || 'balanced');
    const ids = ['cmp-1','cmp-2','cmp-3','cmp-4'].map(id => document.getElementById(id)?.value).filter(Boolean);
    params.set('ids', ids.join(','));
  }} else if (mode === 'upgrade') {{
    params.set('base', document.getElementById('upg-select')?.value || '');
    params.set('max', document.getElementById('upg-budget')?.value || '1500000');
    params.set('taste', document.getElementById('upg-taste')?.value || 'all');
  }} else if (mode === 'squig') {{
    const sq = ['sq-1','sq-2','sq-3','sq-4'].map(id => document.getElementById(id)?.value).filter(v => v !== '');
    params.set('sq', sq.join(','));
  }} else if (mode === 'autoeq') {{
    params.set('src', document.getElementById('eq-src')?.value || '');
    params.set('tgt', document.getElementById('eq-tgt')?.value || '');
  }}
  const baseUrl = window.location.href.split('?')[0].split('#')[0];
  const fullUrl = `${{baseUrl}}?${{params.toString()}}`;
  if (navigator.clipboard && window.isSecureContext) {{
    navigator.clipboard.writeText(fullUrl).then(() => alert('Link perbandingan berhasil disalin ke clipboard:\\n' + fullUrl))
      .catch(() => window.prompt('Salin link perbandingan berikut:', fullUrl));
  }} else {{
    window.prompt('Salin link perbandingan berikut:', fullUrl);
  }}
}}

function applyUrlParams() {{
  if (!window.location.search) return false;
  const params = new URLSearchParams(window.location.search);
  const tab = params.get('tab');
  if (!tab || !document.getElementById('tab-' + tab)) return false;

  if (tab === 'dealcheck') {{
    if (params.get('goal')) document.getElementById('deal-goal').value = params.get('goal');
    const rawDeals = params.get('deals');
    if (rawDeals) {{
      const parsed = rawDeals.split('|').map(part => {{
        const [id, price, cond, note] = part.split(':');
        return {{ id: id || '', price: Number(price) || '', cond: cond === 'used' ? 'used' : 'new', note: decodeURIComponent(note || ''), query: '' }};
      }}).filter(x => x.id);
      if (parsed.length) {{
        while (parsed.length < 3) parsed.push({{ id: '', price: '', cond: 'new', note: '', query: '' }});
        dealSlots = parsed;
        renderDealSlots();
        renderDealCheck();
      }}
    }}
  }} else if (tab === 'compare') {{
    if (params.get('goal')) document.getElementById('cmp-goal').value = params.get('goal');
    const ids = (params.get('ids') || '').split(',').filter(Boolean);
    if (ids.length) {{
      ['cmp-1','cmp-2','cmp-3','cmp-4'].forEach((sid, idx) => {{
        const v = ids[idx] || '';
        ensureSelectValue(sid, v, idStr => {{
          const d = ALL_DATA.find(x => x.id === Number(idStr));
          return d ? `${{d.name}} (${{fmtIDR(d.price)}})` : null;
        }});
        if (!v) document.getElementById(sid).value = '';
      }});
      updateCompare();
    }}
  }} else if (tab === 'upgrade') {{
    if (params.get('max')) document.getElementById('upg-budget').value = params.get('max');
    if (params.get('taste')) document.getElementById('upg-taste').value = params.get('taste');
    if (params.get('base')) {{
      const bId = params.get('base');
      ensureSelectValue('upg-select', bId, idStr => {{
        const d = ALL_DATA.find(x => x.id === Number(idStr));
        return d ? `${{d.name}} (${{fmtIDR(d.price)}})` : null;
      }});
      document.getElementById('upg-select').value = String(bId);
    }}
    renderUpgradePath();
  }} else if (tab === 'squig') {{
    const sq = (params.get('sq') || '').split(',').filter(v => v !== '');
    if (sq.length) {{
      ['sq-1','sq-2','sq-3','sq-4'].forEach((sid, idx) => {{
        document.getElementById(sid).value = sq[idx] ?? '';
      }});
      updateSquigChart();
    }}
  }} else if (tab === 'autoeq') {{
    if (params.get('src')) document.getElementById('eq-src').value = params.get('src');
    if (params.get('tgt')) document.getElementById('eq-tgt').value = params.get('tgt');
    updateAutoEQ();
  }}

  const bEl = document.getElementById('share-banner');
  if (bEl) {{
    bEl.innerHTML = `<div class="note-box" style="display:flex;justify-content:space-between;align-items:center;gap:10px;">
      <span>Anda membuka halaman dari link bagikan (<strong>${{tab}}</strong>). Seluruh pilihan dan harga sudah dimuat otomatis.</span>
      <button class="btn-sm" onclick="document.getElementById('share-banner').innerHTML=''">Tutup</button>
    </div>`;
  }}
  switchTab(tab, null, true);
  return true;
}}

// TAMBAH PRODUK SENDIRI (localStorage)
const CUSTOM_PRODUCTS_KEY = 'katalog_audio_custom_products_v1';
let customProducts = [];

function updateCustomBadges() {{
  const cnt = customProducts.length;
  const b1 = document.getElementById('custom-prod-cnt');
  if (b1) b1.textContent = cnt ? `(${{cnt}})` : '';
  const b2 = document.getElementById('sb-total-txt');
  if (b2) b2.textContent = ALL_DATA.length.toLocaleString('id-ID');
  const b3 = document.getElementById('nav-total-cnt');
  if (b3) b3.textContent = ALL_DATA.length;
}}

function computeCustomRegression(rec) {{
  const reg = SUMMARY.regressions && SUMMARY.regressions[rec.cat];
  const sc = rec.consensus ?? rec.score;
  if (reg && sc != null && rec.price > 0) {{
    const pred = reg.intercept + reg.slope_per_10x * Math.log10(rec.price);
    rec.predicted = Math.round(pred * 100) / 100;
    rec.residual = Math.round((sc - pred) * 100) / 100;
  }} else {{
    rec.predicted = null;
    rec.residual = null;
  }}
  rec.orig_predicted = rec.predicted;
  rec.orig_residual = rec.residual;
}}

function loadCustomProducts() {{
  try {{
    customProducts = JSON.parse(localStorage.getItem(CUSTOM_PRODUCTS_KEY) || '[]');
    if (!Array.isArray(customProducts)) customProducts = [];
  }} catch(e) {{ customProducts = []; }}
  for (let i = ALL_DATA.length - 1; i >= 0; i--) {{
    if (ALL_DATA[i].is_custom) ALL_DATA.splice(i, 1);
  }}
  customProducts.forEach((cp, idx) => {{
    const p = cp.price > 0 ? Number(cp.price) : null;
    const sc = cp.score != null && cp.score !== '' ? Number(cp.score) : null;
    let tier = cp.tier || '-';
    if (tier === 'AUTO' || !tier) {{
      tier = sc == null ? '-' : (sc >= 9.0 ? 'S' : sc >= 8.35 ? 'A' : sc >= 7.65 ? 'B' : sc >= 6.8 ? 'C' : 'D');
    }}
    const tierGroup = tier !== '-' ? `${{tier}}-Tier` : 'Unknown';
    const rec = {{
      id: Number(cp.id) || (100000 + idx),
      is_custom: true,
      cat: cp.cat || 'IEM',
      sheet: cp.sheet || `${{cp.cat || 'Produk'}} (Input Sendiri)`,
      name: String(cp.name || 'Produk Kustom'),
      highlight: cp.review ? cp.review.slice(0, 75) : 'Produk input pengguna (tersimpan di browser)',
      tier: `${{tier}} (User)`,
      tier_group: tierGroup,
      price: p,
      orig_price: p,
      price_kitab: p,
      price_diff_pct: 0,
      orig_price_diff_pct: 0,
      price_source: p ? 'Input Pengguna' : 'Tanpa Harga',
      orig_price_source: p ? 'Input Pengguna' : 'Tanpa Harga',
      price_bracket: calcBracket(p),
      orig_price_bracket: calcBracket(p),
      score: sc,
      kitab_score: sc,
      csi_lab_score: null,
      consensus: sc,
      source: 'Input Pengguna (Lokal)',
      source_count: 1,
      agreement_pct: null,
      fr_curve: null,
      mid_bass_db: null,
      treble_air_db: null,
      predicted: null,
      residual: null,
      bass: sc,
      lo_mid: sc,
      hi_mid: sc,
      treble: sc,
      voc: sc,
      specs: cp.specs || '',
      review: cp.review || 'Ditambahkan langsung oleh pengguna melalui form Katalog Audio.',
      csi_name: null,
      csi_price: null,
      csi_shop: cp.url || '',
      csi_squig: '',
      lab_score: null,
      rmse_db: null,
      tuning_sig: cp.tuning || '',
      sub_bass_db: null,
      upper_mid_db: null,
      sibilance_db: null,
      toped_url: cp.url || '',
      shopee_url: '',
      tiktok_url: '',
      live_price: null,
      live_orig: null,
      in_stock: null,
      mp_rating: '',
      mp_sold: '',
      atech_name: null,
      atech_squig: '',
      atech_score: null,
      meow_score: null,
      genre_pop: sc,
      genre_rock: sc,
      genre_edm: sc,
      genre_jpop: sc,
      genre_acoustic: sc,
      genre_classical: sc,
      genre_gaming: sc,
      best_genres: cp.tuning || '',
      tai_score: null,
      tai_badge: '',
      tai_verdict: '',
      tai_warning: ''
    }};
    computeCustomRegression(rec);
    ALL_DATA.push(rec);
  }});
  updateCustomBadges();
}}

function openAddProductModal() {{
  const catSel = document.getElementById('cp-cat');
  if (catSel && activeCat !== 'ALL') catSel.value = activeCat;
  renderCustomProductList();
  document.getElementById('add-product-modal')?.classList.add('open');
}}
function closeAddProductModal() {{
  document.getElementById('add-product-modal')?.classList.remove('open');
}}
function resetCustomProductForm() {{
  ['cp-name','cp-sheet','cp-price','cp-score','cp-specs','cp-url','cp-review'].forEach(id => {{
    const el = document.getElementById(id);
    if (el) el.value = '';
  }});
  document.getElementById('cp-tier').value = 'AUTO';
  document.getElementById('cp-tuning').value = '';
}}
function renderCustomProductList() {{
  const box = document.getElementById('custom-products-list');
  if (!box) return;
  if (!customProducts.length) {{
    box.innerHTML = '<div style="color:var(--subtle);">Belum ada produk yang kamu tambahkan sendiri.</div>';
    return;
  }}
  box.innerHTML = customProducts.map(cp => `
    <div style="border:1px solid var(--border);border-radius:8px;padding:10px 12px;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;">
      <div>
        <strong>${{cp.name}}</strong> <span class="badge">${{cp.cat}}</span>
        <div style="font-size:0.75rem;color:var(--muted);margin-top:2px;">
          ${{cp.price ? fmtIDR(cp.price) : 'Tanpa harga'}} | Skor: ${{cp.score ?? '-'}}/10 ${{cp.tuning ? '| ' + cp.tuning : ''}}
        </div>
      </div>
      <div style="display:flex;gap:6px;flex-wrap:wrap;">
        <button class="btn-sm" onclick="closeAddProductModal(); openModal(${{cp.id}});">Detail</button>
        <button class="btn-sm" onclick="closeAddProductModal(); openDealCheckFor(${{cp.id}});">Cek Worth It</button>
        <button class="btn-sm" onclick="closeAddProductModal(); sendToCompare(${{cp.id}});">Bandingkan</button>
        <button class="btn-sm" style="border-color:#dc2626;color:#b91c1c;" onclick="deleteCustomProduct(${{cp.id}})">Hapus</button>
      </div>
    </div>
  `).join('');
}}
function saveCustomProduct() {{
  const name = (document.getElementById('cp-name')?.value || '').trim();
  if (!name) {{ alert('Masukkan nama produk terlebih dahulu.'); return; }}
  const cat = document.getElementById('cp-cat')?.value || 'IEM';
  const sheet = (document.getElementById('cp-sheet')?.value || '').trim();
  const priceVal = Number(document.getElementById('cp-price')?.value || 0);
  const price = priceVal >= 5000 ? priceVal : null;
  const scRaw = document.getElementById('cp-score')?.value;
  let score = scRaw !== '' && !isNaN(Number(scRaw)) ? Math.min(10, Math.max(1, Number(scRaw))) : null;
  if (score != null) score = Math.round(score * 10) / 10;
  const tier = document.getElementById('cp-tier')?.value || 'AUTO';
  const tuning = document.getElementById('cp-tuning')?.value || '';
  const specs = (document.getElementById('cp-specs')?.value || '').trim();
  const url = (document.getElementById('cp-url')?.value || '').trim();
  const review = (document.getElementById('cp-review')?.value || '').trim();

  const nextId = Math.max(100000, ...customProducts.map(x => Number(x.id) || 100000)) + 1;
  customProducts.push({{ id: nextId, name, cat, sheet, price, score, tier, tuning, specs, url, review }});
  localStorage.setItem(CUSTOM_PRODUCTS_KEY, JSON.stringify(customProducts));

  loadCustomProducts();
  applyAllPriceOverrides();
  initCatBar(true);
  refreshAll();
  renderDealSlots();
  renderDealCheck();
  renderGorengan();
  renderBundle();
  renderWishlist();
  filterUpgBaseList();
  renderCustomProductList();
  resetCustomProductForm();
}}
function deleteCustomProduct(id) {{
  customProducts = customProducts.filter(x => Number(x.id) !== Number(id));
  localStorage.setItem(CUSTOM_PRODUCTS_KEY, JSON.stringify(customProducts));
  wishlistIds = wishlistIds.filter(w => Number(w) !== Number(id));
  saveWishlist();
  loadCustomProducts();
  applyAllPriceOverrides();
  initCatBar(true);
  refreshAll();
  renderDealSlots();
  renderDealCheck();
  renderGorengan();
  renderBundle();
  renderWishlist();
  filterUpgBaseList();
  renderCustomProductList();
}}

// BACKUP & IMPOR PENGATURAN JSON
function exportBackupJSON() {{
  const payload = {{
    app: 'katalog-audio-id',
    version: 2,
    exportedAt: new Date().toISOString(),
    wishlistIds,
    priceOverrides,
    dealSlots,
    customProducts,
    uiState: JSON.parse(localStorage.getItem(UI_STATE_KEY) || '{{}}')
  }};
  const blob = new Blob([JSON.stringify(payload, null, 2)], {{ type: 'application/json;charset=utf-8;' }});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `backup_katalog_audio_${{new Date().toISOString().slice(0,10)}}.json`;
  a.click();
}}

function triggerImportBackup() {{
  const inp = document.getElementById('backup-file-input');
  if (inp) inp.click();
}}

function importBackupJSON(ev) {{
  const file = ev.target?.files?.[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {{
    try {{
      const parsed = JSON.parse(String(reader.result || '{{}}'));
      if (Array.isArray(parsed.customProducts)) {{
        customProducts = parsed.customProducts;
        localStorage.setItem(CUSTOM_PRODUCTS_KEY, JSON.stringify(customProducts));
        loadCustomProducts();
      }}
      if (Array.isArray(parsed.wishlistIds)) {{
        wishlistIds = parsed.wishlistIds;
        localStorage.setItem('kitab_audio_wishlist', JSON.stringify(wishlistIds));
      }}
      if (parsed.priceOverrides && typeof parsed.priceOverrides === 'object') {{
        priceOverrides = parsed.priceOverrides;
        localStorage.setItem('kitab_audio_price_overrides', JSON.stringify(priceOverrides));
        ALL_DATA.forEach(d => {{
          d.price = d.orig_price; d.price_source = d.orig_price_source; d.price_bracket = d.orig_price_bracket;
          d.price_diff_pct = d.orig_price_diff_pct; d.predicted = d.orig_predicted; d.residual = d.orig_residual;
        }});
        applyAllPriceOverrides();
      }}
      if (Array.isArray(parsed.dealSlots) && parsed.dealSlots.length >= 2) {{
        dealSlots = parsed.dealSlots;
        localStorage.setItem(DEAL_SLOTS_KEY, JSON.stringify(dealSlots));
      }}
      if (parsed.uiState && typeof parsed.uiState === 'object') {{
        localStorage.setItem(UI_STATE_KEY, JSON.stringify(parsed.uiState));
      }}
      restoreUIState();
      alert('Backup pengaturan, produk tambahan, daftar simpan, koreksi harga, dan promo berhasil dipulihkan.');
    }} catch (err) {{
      alert('File JSON tidak valid atau rusak.');
    }} finally {{
      ev.target.value = '';
    }}
  }};
  reader.readAsText(file);
}}

function restoreUIState() {{
  isRestoring = true;
  let st = null;
  try {{ st = JSON.parse(localStorage.getItem(UI_STATE_KEY) || 'null'); }} catch(e) {{ st = null; }}

  if (st) {{
    if (st.activeCat) {{
      if (CATS.includes(st.activeCat)) activeCat = st.activeCat;
      else if (st.activeCat === 'Mic & Aksesoris') activeCat = 'Mikrofon';
    }}
    if (st.activeSubcat) activeSubcat = st.activeSubcat;
    if (st.wizState && typeof st.wizState === 'object') {{
      wizState = {{ ...wizState, ...st.wizState }};
      if (wizState.cat === 'Mic & Aksesoris') wizState.cat = 'Mikrofon';
    }}
    if (st.advBudget != null) document.getElementById('adv-budget').value = st.advBudget;
    if (st.advPriority) document.getElementById('adv-priority').value = st.advPriority;
    if (st.advSource) document.getElementById('adv-source').value = st.advSource;
    document.getElementById('fit-antisib').checked = !!st.fitAntiSib;
    document.getElementById('fit-smallear').checked = !!st.fitSmallEar;
    if (st.genBudget != null) document.getElementById('gen-budget').value = st.genBudget;
    if (st.bndBudget != null) document.getElementById('bnd-budget').value = st.bndBudget;
    if (st.bndGenre) document.getElementById('bnd-genre').value = st.bndGenre;
    if (st.bndDac) document.getElementById('bnd-dac').value = st.bndDac;
    if (st.cmpGoal) document.getElementById('cmp-goal').value = st.cmpGoal;
    if (st.dealGoal) document.getElementById('deal-goal').value = st.dealGoal;
    if (st.upgBudget != null) document.getElementById('upg-budget').value = st.upgBudget;
    if (st.upgTaste) document.getElementById('upg-taste').value = st.upgTaste;
    if (st.gorMode) document.getElementById('gor-mode').value = st.gorMode;
    if (st.gorSearch != null) document.getElementById('gor-search').value = st.gorSearch;
    if (st.fSearch != null) document.getElementById('f-search').value = st.fSearch;
    if (st.fTier) document.getElementById('f-tier').value = st.fTier;
    if (st.fLab) document.getElementById('f-lab').value = st.fLab;
    if (st.fGenre) document.getElementById('f-genre').value = st.fGenre;
    if (st.sortKey) sortKey = st.sortKey;
    if (st.sortAsc != null) sortAsc = !!st.sortAsc;
  }}

  initCatBar(true);
  refreshAll();
  initSquigTab();
  initAutoEQ();
  filterUpgBaseList();

  if (st) {{
    if (Array.isArray(st.cmpIds) && (st.cmpIds[0] || st.cmpIds[1])) {{
      ['cmp-1','cmp-2','cmp-3','cmp-4'].forEach((sid, idx) => {{
        const v = st.cmpIds[idx] ?? '';
        ensureSelectValue(sid, v, idStr => {{
          const d = ALL_DATA.find(x => x.id === Number(idStr));
          return d ? `${{d.name}} (${{fmtIDR(d.price)}})` : null;
        }});
        if (v === '') document.getElementById(sid).value = '';
      }});
      updateCompare();
    }}
    if (st.upgBaseId) {{
      ensureSelectValue('upg-select', st.upgBaseId, idStr => {{
        const d = ALL_DATA.find(x => x.id === Number(idStr));
        return d ? `${{d.name}} (${{fmtIDR(d.price)}})` : null;
      }});
      document.getElementById('upg-select').value = String(st.upgBaseId);
    }}
    if (Array.isArray(st.sqIds) && st.sqIds.some(v => v !== '')) {{
      ['sq-1','sq-2','sq-3','sq-4'].forEach((sid, idx) => {{
        const v = st.sqIds[idx] ?? '';
        if (v === '') document.getElementById(sid).value = '';
        else if ([...document.getElementById(sid).options].some(o => o.value === String(v))) document.getElementById(sid).value = String(v);
      }});
      updateSquigChart();
    }}
    if (st.eqSrc != null && st.eqSrc !== '') document.getElementById('eq-src').value = String(st.eqSrc);
    if (st.eqTgt != null && st.eqTgt !== '') document.getElementById('eq-tgt').value = String(st.eqTgt);
    updateAutoEQ();
  }}

  saveWishlist();
  renderWishlist();
  renderBundle();
  renderGorengan();
  renderDealSlots();
  renderDealCheck();
  renderWizard();
  renderUpgradePath();

  const fromUrl = applyUrlParams();
  if (!fromUrl) {{
    const targetTab = (st && st.activeTab && document.getElementById('tab-' + st.activeTab)) ? st.activeTab : 'advisor';
    switchTab(targetTab, null, true);
  }}
  isRestoring = false;
  saveUIState();
}}

loadCustomProducts();
applyAllPriceOverrides();
restoreUIState();
</script>
</body>
</html>
"""

out_path = os.path.join(BASE_DIR, 'outputs', 'dashboard_perbandingan_iem_kitab_audio.html')
idx_path = os.path.join(BASE_DIR, 'index.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html)
with open(idx_path, 'w', encoding='utf-8') as f:
    f.write(html)
print('Dashboard rebuilt:', out_path, 'and', idx_path, '| total records:', total_count_num)
