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
        'predicted': round(float(r['predicted_score']), 2) if pd.notna(r['predicted_score']) else None,
        'residual': round(float(r['value_residual']), 2) if pd.notna(r['value_residual']) else None,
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
      max-width: 700px; width: 100%; padding: 24px; max-height: 86vh; overflow-y: auto;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.14);
    }}

    .verdict-box {{
      background: var(--surface-2); border: 1px solid var(--text); border-radius: 10px; padding: 18px;
    }}
    .note-box {{
      background: var(--surface-2); border-left: 2px solid var(--text); padding: 10px 12px;
      border-radius: 0 6px 6px 0; font-size: 0.8rem;
    }}
    .warn-text {{
      font-size: 0.73rem; color: var(--muted); margin-top: 4px; padding-left: 8px;
      border-left: 2px solid var(--border-strong);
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
    <div class="nav-group-label">Pencarian & Panduan</div>
    <button class="nav-item active" data-tab="advisor" onclick="switchTab('advisor', this)">Pencari Produk <span class="nav-badge">Top 6</span></button>
    <button class="nav-item" data-tab="genres" onclick="switchTab('genres', this)">Pilihan per Genre <span class="nav-badge">7</span></button>
    <button class="nav-item" data-tab="bundle" onclick="switchTab('bundle', this)">Simulasi Paket</button>
    <button class="nav-item" data-tab="community" onclick="switchTab('community', this)">Komunitas TAI</button>
  </div>

  <div class="nav-group">
    <div class="nav-group-label">Perbandingan & Lab</div>
    <button class="nav-item" data-tab="compare" onclick="switchTab('compare', this)">Bandingkan Produk <span class="nav-badge">28</span></button>
    <button class="nav-item" data-tab="squig" onclick="switchTab('squig', this)">Grafik FR Squiglink <span class="nav-badge">777</span></button>
    <button class="nav-item" data-tab="autoeq" onclick="switchTab('autoeq', this)">Simulasi EQ <span class="nav-badge">PEQ</span></button>
  </div>

  <div class="nav-group">
    <div class="nav-group-label">Pasar & Data</div>
    <button class="nav-item" data-tab="leaders" onclick="switchTab('leaders', this)">Pilihan Utama</button>
    <button class="nav-item" data-tab="market" onclick="switchTab('market', this)">Peta Harga</button>
    <button class="nav-item" data-tab="explorer" onclick="switchTab('explorer', this)">Daftar Lengkap <span class="nav-badge" id="nav-total-cnt">1161</span></button>
    <button class="nav-item" data-tab="wishlist" onclick="switchTab('wishlist', this)">Daftar Simpan <span class="nav-badge" id="nav-wish-cnt">0</span></button>
  </div>

  <div class="sidebar-footer">
    <strong>Ringkasan Data</strong><br>
    1.161 produk (497 IEM)<br>
    310 terverifikasi lintas sumber<br>
    777 kurva FR laboratorium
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
    </div>
  </header>

  <main class="content">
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

    <!-- TAB 1: PENCARI PRODUK -->
    <section id="tab-advisor" class="tab-panel active">
      <div class="page-header">
        <h1>Pencari Produk Sesuai Anggaran</h1>
        <p>Saring enam pilihan teratas berdasarkan batas anggaran, genre musik yang sering Anda dengar, dan catatan kecocokan fisik telinga.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Batas Anggaran (IDR)</label>
            <input type="number" id="adv-budget" value="2000000" step="100000" oninput="renderAdvisor()" />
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
            <select id="adv-priority" onchange="renderAdvisor()">
              <optgroup label="Penilaian & Rasio Harga">
                <option value="consensus_val" selected>Skor Gabungan + Paling Layak Beli</option>
                <option value="value">Rasio Harga ke Kualitas Tertinggi</option>
                <option value="score">Skor Suara Tertinggi</option>
                <option value="lab">Kurva FR Paling Dekat Target</option>
              </optgroup>
              <optgroup label="Kecocokan Genre Musik">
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
            <select id="adv-source" onchange="renderAdvisor()">
              <option value="ALL">Semua Sumber (1.161)</option>
              <option value="MULTI">Terverifikasi ≥2 Sumber (310)</option>
              <option value="TRI">Cocok di Kitab + CSI + ATech (39)</option>
              <option value="LIVE">Harga Pasar ID / Terverifikasi</option>
              <option value="ATECH">Data Pengukuran ATechReviews (348)</option>
              <option value="CSI">Data Pengukuran CSI-Zone (193)</option>
              <option value="KITAB">Kitab Audio Fernanda Gunsan</option>
            </select>
          </div>
          <div class="control-group" style="min-width:240px;">
            <label>Filter Kenyamanan Telinga</label>
            <div style="display:flex;flex-direction:column;gap:6px;padding:4px 0;font-size:0.79rem;">
              <label style="display:flex;align-items:center;gap:6px;text-transform:none;color:var(--text);cursor:pointer;font-weight:500;">
                <input type="checkbox" id="fit-antisib" onchange="renderAdvisor()" /> Sensitif treble (hindari puncak sibilance &gt; 5,5 dB)
              </label>
              <label style="display:flex;align-items:center;gap:6px;text-transform:none;color:var(--text);cursor:pointer;font-weight:500;">
                <input type="checkbox" id="fit-smallear" onchange="renderAdvisor()" /> Lubang telinga kecil (hindari nozzle besar)
              </label>
            </div>
          </div>
        </div>
        <div class="grid-3" id="advisor-results"></div>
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
            <input type="number" id="gen-budget" value="3000000" step="100000" oninput="renderGenreMatrix()" />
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
            <input type="number" id="bnd-budget" value="1000000" step="50000" oninput="renderBundle()" />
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
            <select id="bnd-genre" onchange="renderBundle()">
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
            <select id="bnd-dac" onchange="renderBundle()">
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
            <select id="cmp-1" onchange="updateCompare()"></select>
          </div>
          <div class="control-group">
            <label>Produk 2 <span id="cmp-cnt-2" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-2" placeholder="Ketik nama produk 2..." oninput="filterCompareSlot(2)" style="margin-bottom:4px;" />
            <select id="cmp-2" onchange="updateCompare()"></select>
          </div>
          <div class="control-group">
            <label>Produk 3 (Opsional) <span id="cmp-cnt-3" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-3" placeholder="Ketik nama produk 3..." oninput="filterCompareSlot(3)" style="margin-bottom:4px;" />
            <select id="cmp-3" onchange="updateCompare()"></select>
          </div>
          <div class="control-group">
            <label>Produk 4 (Opsional) <span id="cmp-cnt-4" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="cmp-search-4" placeholder="Ketik nama produk 4..." oninput="filterCompareSlot(4)" style="margin-bottom:4px;" />
            <select id="cmp-4" onchange="updateCompare()"></select>
          </div>
          <div class="control-group" style="min-width:210px;">
            <label>Acuan Penilaian</label>
            <select id="cmp-goal" onchange="updateCompare()">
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
        <h1>Grafik Frequency Response (777 Kurva CSI-Zone &amp; ATechReviews)</h1>
        <p>Tumpuk hingga empat kurva pengukuran REW yang disamakan pada titik 1 kHz = 0 dB. Garis putus-putus abu-abu menunjukkan kurva acuan Harman/Balanced.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Model 1 <span id="sq-cnt-1" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-1" placeholder="Cari model 1 (misal: Cai Wenji)..." oninput="filterSquigSlot(1)" style="margin-bottom:4px;" />
            <select id="sq-1" onchange="updateSquigChart()"></select>
          </div>
          <div class="control-group">
            <label>Model 2 <span id="sq-cnt-2" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-2" placeholder="Cari model 2..." oninput="filterSquigSlot(2)" style="margin-bottom:4px;" />
            <select id="sq-2" onchange="updateSquigChart()"></select>
          </div>
          <div class="control-group">
            <label>Model 3 (Opsional) <span id="sq-cnt-3" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-3" placeholder="Cari model 3..." oninput="filterSquigSlot(3)" style="margin-bottom:4px;" />
            <select id="sq-3" onchange="updateSquigChart()"></select>
          </div>
          <div class="control-group">
            <label>Model 4 (Opsional) <span id="sq-cnt-4" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="sq-search-4" placeholder="Cari model 4..." oninput="filterSquigSlot(4)" style="margin-bottom:4px;" />
            <select id="sq-4" onchange="updateSquigChart()"></select>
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
                <th>Harga Pasar</th>
                <th>Selisih</th>
                <th>Gabungan</th>
                <th>Skor FR (RMSE)</th>
                <th>Sub / Pinna / Sib.</th>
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
            <select id="eq-src" onchange="updateAutoEQ()"></select>
          </div>
          <div class="control-group">
            <label>IEM Target (Acuan Suara) <span id="eq-cnt-tgt" style="color:var(--text);font-weight:500;"></span></label>
            <input type="text" id="eq-search-tgt" placeholder="Cari IEM target (misal: Hype 4, Monarch)..." oninput="filterEqSlot('tgt')" style="margin-bottom:4px;" />
            <select id="eq-tgt" onchange="updateAutoEQ()"></select>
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
        <h1>Pilihan Utama &amp; Pergerakan Harga</h1>
        <p>Ringkasan produk dengan skor tertinggi per kelas harga, daftar penurunan harga terbaru, serta peringkat rasio harga ke performa terbaik.</p>
      </div>
      <div class="grid-3" id="best-iem-matrix"></div>
      <div class="grid-2">
        <div class="card">
          <h2>10 Produk Paling Layak Beli (<span class="active-cat-label">Semua</span>)</h2>
          <p class="card-desc">Diurutkan berdasarkan selisih skor di atas rata-rata kelas harganya (value residual).</p>
          <div id="chart-gk-top" style="height: 380px;"></div>
        </div>
        <div class="card">
          <h2>10 Skor Gabungan Tertinggi (<span class="active-cat-label">Semua</span>)</h2>
          <p class="card-desc">Produk dengan nilai rata-rata tertinggi lintas sumber ulasan dan pengukuran.</p>
          <div id="chart-score-top" style="height: 380px;"></div>
        </div>
      </div>
    </section>

    <!-- TAB 9: PETA HARGA -->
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

    <!-- TAB 10: DAFTAR LENGKAP -->
    <section id="tab-explorer" class="tab-panel">
      <div class="page-header">
        <h1>Daftar Produk Lengkap (<span class="active-cat-label">Semua</span>)</h1>
        <p>Cari dan urutkan seluruh 1.161 produk. Klik nama produk untuk melihat rincian lengkap atau mengubah harganya jika Anda menemukan harga terbaru di toko.</p>
      </div>
      <div class="card">
        <div class="controls">
          <div class="control-group">
            <label>Kata Kunci</label>
            <input type="text" id="f-search" placeholder="Nama produk, spesifikasi, atau genre..." oninput="renderTable()" />
          </div>
          <div class="control-group">
            <label>Kelas Tier</label>
            <select id="f-tier" onchange="renderTable()">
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
            <select id="f-lab" onchange="renderTable()">
              <option value="ALL">Semua Sumber (1.161)</option>
              <option value="MULTI">Terverifikasi ≥2 Sumber (310)</option>
              <option value="TRI">Cocok di 3 Sumber Utama (39)</option>
              <option value="ATECH">Ada di ATechReviews (348)</option>
              <option value="CSI">Ada di CSI-Zone (193)</option>
              <option value="LIVE_P">Harga Pasar ID / Live</option>
              <option value="KITAB_ONLY">Kitab Audio Saja</option>
            </select>
          </div>
          <div class="control-group">
            <label>Genre Cocok</label>
            <select id="f-genre" onchange="renderTable()">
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
                <th onclick="sortTable('tier')">Tier</th>
                <th onclick="sortTable('price')">Harga Pasar</th>
                <th onclick="sortTable('consensus')">Skor</th>
                <th onclick="sortTable('lab_score')">Lab FR</th>
                <th onclick="sortTable('residual')">Residual</th>
                <th>Genre Cocok</th>
                <th>Aksi</th>
              </tr>
            </thead>
            <tbody id="tbody-all"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 11: DAFTAR SIMPAN -->
    <section id="tab-wishlist" class="tab-panel">
      <div class="page-header">
        <h1>Daftar Simpan &amp; Ekspor</h1>
        <p>Kumpulkan beberapa kandidat yang ingin Anda pertimbangkan, lalu bandingkan langsung, unduh ke format CSV, atau cetak sebagai dokumen PDF.</p>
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
            <button class="btn-sm" onclick="clearWishlist()" style="padding:7px 14px;font-size:0.8rem;">Kosongkan</button>
          </div>
        </div>
        <div class="grid-3" id="wishlist-cards"></div>
      </div>
    </section>
  </main>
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
const CATS = ['ALL', 'IEM', 'TWS & OWS', 'Headphone & Headset', 'Speaker & Soundbar', 'DAC, Amp & DAP', 'Mic & Aksesoris'];
let activeCat = 'ALL';
let activeSubcat = 'ALL';
let sortKey = 'consensus', sortAsc = false;
let cmpPool = [];

const fmtIDR = v => v == null ? '-' : 'Rp ' + Math.round(v).toLocaleString('id-ID');
const tierClass = g => g.startsWith('S') ? 'tier-S' : g.startsWith('A') ? 'tier-A' : g.startsWith('B') ? 'tier-B' : g.startsWith('C') ? 'tier-C' : 'tier-D';
const median = arr => {{
  if (!arr.length) return null;
  const s = [...arr].sort((a,b) => a-b);
  const m = Math.floor(s.length/2);
  return s.length % 2 ? s[m] : (s[m-1]+s[m])/2;
}};

const SERIES_COLORS = ['#111111', '#525252', '#8a8a8a', '#b5b5b5'];
const SERIES_DASH = ['solid', 'dash', 'dot', 'dashdot'];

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

function getFiltered() {{
  return ALL_DATA.filter(d => {{
    if (activeCat !== 'ALL' && d.cat !== activeCat) return false;
    if (activeSubcat !== 'ALL' && d.sheet !== activeSubcat) return false;
    return true;
  }});
}}

function initCatBar() {{
  document.getElementById('cat-pills').innerHTML = CATS.map(c => {{
    const cnt = c === 'ALL' ? ALL_DATA.length : ALL_DATA.filter(d => d.cat === c).length;
    const label = c === 'ALL' ? 'Semua' : c.split(' & ')[0];
    return `<button class="cat-pill ${{c === activeCat ? 'active' : ''}}" onclick="selectCat('${{c}}')">${{label}} (${{cnt}})</button>`;
  }}).join('');
  updateSubcatOptions();
}}

function updateSubcatOptions() {{
  const pool = activeCat === 'ALL' ? ALL_DATA : ALL_DATA.filter(d => d.cat === activeCat);
  const sheets = [...new Set(pool.map(d => d.sheet))];
  const sel = document.getElementById('subcat-select');
  sel.innerHTML = `<option value="ALL">Semua sub-kategori (${{sheets.length}})</option>` +
    sheets.map(s => `<option value="${{s}}">${{s}} (${{pool.filter(d => d.sheet === s).length}})</option>`).join('');
  activeSubcat = 'ALL';
}}

function selectCat(c) {{ activeCat = c; initCatBar(); refreshAll(); }}
function onSubcatChange() {{ activeSubcat = document.getElementById('subcat-select').value; refreshAll(); }}

function switchTab(id, btn) {{
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  document.getElementById('tab-' + id).classList.add('active');
  if (btn) btn.classList.add('active');
  else {{
    const targetBtn = document.querySelector(`.nav-item[data-tab="${{id}}"]`);
    if (targetBtn) targetBtn.classList.add('active');
  }}
  document.getElementById('sidebar').classList.remove('open');
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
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
  const label = activeSubcat !== 'ALL' ? `${{activeCat}} / ${{activeSubcat}}` : (activeCat === 'ALL' ? 'Semua Kategori' : activeCat);
  document.querySelectorAll('.active-cat-label').forEach(el => el.textContent = label);
  const navCnt = document.getElementById('nav-total-cnt');
  if (navCnt) navCnt.textContent = rows.length;

  const prices = rows.map(d => d.price).filter(Boolean);
  const scores = rows.map(d => d.consensus ?? d.score).filter(Boolean);
  const multiCnt = rows.filter(d => (d.source_count || 1) >= 2).length;
  const topGK = [...rows].filter(d => d.residual != null).sort((a,b) => b.residual - a.residual)[0];

  document.getElementById('kpi-count').textContent = rows.length;
  document.getElementById('kpi-priced').textContent = `${{prices.length}} produk memiliki data harga`;
  document.getElementById('kpi-median').textContent = prices.length ? fmtIDR(median(prices)) : '-';
  document.getElementById('kpi-range').textContent = prices.length ? `${{fmtIDR(Math.min(...prices))}} s.d. ${{fmtIDR(Math.max(...prices))}}` : '-';
  document.getElementById('kpi-score').textContent = scores.length ? (scores.reduce((a,b)=>a+b,0)/scores.length).toFixed(2) + ' / 10' : 'N/A';
  document.getElementById('kpi-scored-n').textContent = scores.length ? `Dari ${{scores.length}} produk berskor` : 'Berdasarkan tier dan spesifikasi';
  document.getElementById('kpi-lab-count').textContent = `${{multiCnt}} produk`;
  document.getElementById('kpi-gk-sub').textContent = topGK ? `Rasio tertinggi: ${{topGK.name}} (+${{topGK.residual.toFixed(2)}})` : '777 kurva FR tersedia';

  renderAdvisor();
  renderGenreMatrix();
  renderBriefs();
  renderOverview(rows);
  initCompare(rows);
  renderLeaders(rows);
  renderSegments(rows);
  renderTable();
}}

function setBudget(val) {{ document.getElementById('adv-budget').value = val; renderAdvisor(); }}
function setGenBudget(val) {{ document.getElementById('gen-budget').value = val; renderGenreMatrix(); }}

function renderGenreMatrix() {{
  const matEl = document.getElementById('genre-matrix-cards');
  if (!matEl) return;
  const maxB = Number(document.getElementById('gen-budget')?.value) || 3000000;
  let basePool = getFiltered().filter(d => d.price != null && d.price <= maxB && d.genre_pop != null);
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

  let pool = getFiltered().filter(d => d.price != null && d.price <= maxB);
  const isMulti = d => (d.source_count || 1) >= 2;

  if (srcF === 'MULTI') pool = pool.filter(isMulti);
  else if (srcF === 'TRI') pool = pool.filter(d => d.source === '3-Source Verified (Kitab + CSI + ATech)');
  else if (srcF === 'LIVE') pool = pool.filter(d => ['Live Tokopedia/Shopee/CSI', 'Harga Pasar ID (Audited)', 'Koreksi Harga User (Live)'].includes(d.price_source) || d.mp_sold);
  else if (srcF === 'ATECH') pool = pool.filter(d => d.atech_name != null);
  else if (srcF === 'CSI') pool = pool.filter(d => d.csi_name != null);
  else if (srcF === 'KITAB') pool = pool.filter(d => !['CSI-Zone Squiglink Lab', 'ATechReviews Squiglink Lab'].includes(d.source));

  const antiSib = document.getElementById('fit-antisib')?.checked;
  const smallEar = document.getElementById('fit-smallear')?.checked;
  if (antiSib) pool = pool.filter(d => (d.sibilance_db == null || d.sibilance_db <= 5.5) && !(d.tai_warning || '').toLowerCase().includes('bright'));
  if (smallEar) pool = pool.filter(d => !(d.tai_warning || '').toLowerCase().includes('nozzle') || !(d.tai_warning || '').toLowerCase().includes('besar'));

  if (prio === 'lab') pool = pool.filter(d => d.lab_score != null);
  if (prio.startsWith('genre_')) pool = pool.filter(d => d[prio] != null);

  const tierRank = g => g === 'S-Tier' ? 5 : g === 'A-Tier' ? 4 : g === 'B-Tier' ? 3 : g === 'C-Tier' ? 2 : 1;

  pool.sort((a, b) => {{
    if (prio.startsWith('genre_')) return ((b[prio] ?? 0) - (a[prio] ?? 0)) || ((b.consensus ?? 0) - (a.consensus ?? 0));
    if (prio === 'consensus_val') return ((isMulti(b)?1:0) - (isMulti(a)?1:0)) || ((b.residual ?? -99) - (a.residual ?? -99)) || ((b.consensus ?? 0) - (a.consensus ?? 0));
    if (prio === 'value') return ((b.residual ?? -99) - (a.residual ?? -99)) || ((b.consensus ?? 0) - (a.consensus ?? 0)) || (tierRank(b.tier_group) - tierRank(a.tier_group));
    if (prio === 'score') return ((b.consensus ?? 0) - (a.consensus ?? 0)) || ((b.score ?? 0) - (a.score ?? 0)) || (tierRank(b.tier_group) - tierRank(a.tier_group));
    if (prio === 'lab') return ((b.lab_score ?? 0) - (a.lab_score ?? 0)) || ((a.rmse_db ?? 99) - (b.rmse_db ?? 99));
    return 0;
  }});

  const top6 = pool.slice(0, 6);
  const div = document.getElementById('advisor-results');
  if (!top6.length) {{
    div.innerHTML = '<p style="color:var(--muted);">Belum ada produk yang memenuhi filter saat ini. Coba naikkan batas anggaran atau longgarkan pilihan sumber data.</p>';
    return;
  }}

  div.innerHTML = top6.map((d, idx) => {{
    let reason = '';
    if (prio.startsWith('genre_') && GENRE_INFO[prio]) {{
      reason = `Kecocokan ${{GENRE_INFO[prio].label}}: <strong>${{d[prio]}}/10</strong> · `;
    }}
    reason += `${{d.source}} · Skor gabungan <strong>${{d.consensus ?? d.score}}/10</strong>`;
    if (d.lab_score) reason += ` · Lab FR <strong>${{d.lab_score}}</strong> (${{d.tuning_sig}})`;
    if (d.residual != null && d.residual >= 0.4) reason += ` · Di atas rata-rata kelas harganya (+${{d.residual.toFixed(2)}}).`;

    return `
      <div class="rec-card">
        <div>
          <div class="rec-meta" style="margin-bottom:8px;">
            <span class="tier-pill ${{tierClass(d.tier_group)}}">#${{idx+1}} · ${{d.tier}}</span>
            <span style="margin-left:auto;text-align:right;">${{formatPriceBadge(d)}}</span>
          </div>
          <h3>${{d.name}}</h3>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;font-size:0.72rem;color:var(--muted);">
            ${{d.tai_badge ? `<span class="lab-badge">TAI: ${{d.tai_badge}}</span>` : ''}}
            ${{d.best_genres ? `<span>Cocok: <strong>${{d.best_genres}}</strong></span>` : ''}}
            ${{d.mp_sold ? `<span>Rating ${{d.mp_rating || '4.9'}} (${{d.mp_sold}})</span>` : ''}}
          </div>
          <p style="font-size:0.77rem;color:var(--muted);margin-top:6px;">${{d.tai_verdict || d.specs || ''}}</p>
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
        '<strong>Headphone dan DAC/Amp:</strong> Porsi dana terbesar sebaiknya tetap dialokasikan ke IEM atau headphone terlebih dahulu sebelum membeli dongle DAC yang lebih mahal.'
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
function filterSquigSlot(slotNum) {{ populateSquigSlot(slotNum, document.getElementById('sq-search-' + slotNum).value); updateSquigChart(); }}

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
    {{ x: SQUIG.std_freqs, y: SQUIG.target_db, mode: 'lines', name: 'Target Harman/Balanced', line: {{ color: '#a3a3a3', width: 1.8, dash: 'dot' }} }},
    ...items.map((c, i) => ({{ x: SQUIG.std_freqs, y: c.fr_curve, mode: 'lines', name: c.full_name, line: {{ color: SERIES_COLORS[i], width: i === 0 ? 2.6 : 2.1, dash: SERIES_DASH[i] }} }}))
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
      marker: {{ size: 7, color: bothPriced.map(d => d.price < d.price_kitab ? '#111111' : (d.price > d.price_kitab ? '#a3a3a3' : '#525252')), line: {{ color: '#ffffff', width: 0.6 }} }}
    }},
    {{ x: [50000, maxP], y: [50000, maxP], mode: 'lines', name: 'Garis tetap (1:1)', line: {{ color: '#737373', dash: 'dash', width: 1.5 }} }}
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
    hoverinfo: 'text', mode: 'markers', marker: {{ size: 7, color: '#111111', opacity: 0.8 }}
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

// BANDINGKAN PRODUK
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
    o.textContent = `${{d.name}} (${{fmtIDR(d.price)}} | Skor ${{d.consensus ?? d.score ?? '-'}})`;
    sel.appendChild(o);
  }});
  if (cntSpan) cntSpan.textContent = q ? `(${{list.length}})` : '';
  if (currentVal && [...sel.options].some(o => o.value == currentVal)) sel.value = currentVal;
  else if (q && list.length > 0) sel.value = list[0].id;
}}
function filterCompareSlot(slotNum) {{ populateCompareSlot(slotNum, document.getElementById('cmp-search-' + slotNum).value); updateCompare(); }}

function initCompare(rows) {{
  cmpPool = [...rows].sort((a,b) => (b.source_count||1) - (a.source_count||1) || (b.consensus||0) - (a.consensus||0));
  [1, 2, 3, 4].forEach(slotNum => {{
    const sEl = document.getElementById('cmp-search-' + slotNum);
    if (sEl) sEl.value = '';
    populateCompareSlot(slotNum, '', (slotNum <= 2 && cmpPool[slotNum-1]) ? String(cmpPool[slotNum-1].id) : '');
  }});
  updateCompare();
}}

function sendToCompare(id) {{
  const s1 = document.getElementById('cmp-1'), s2 = document.getElementById('cmp-2'), s3 = document.getElementById('cmp-3'), s4 = document.getElementById('cmp-4');
  [s1, s2, s3, s4].forEach(sel => {{
    if (![...sel.options].some(o => Number(o.value) === id)) {{
      const d = ALL_DATA.find(x => x.id === id);
      if (d) {{ const o = document.createElement('option'); o.value = d.id; o.textContent = d.name; sel.appendChild(o); }}
    }}
  }});
  if (!s3.value) s3.value = id; else if (!s4.value) s4.value = id; else s2.value = id;
  updateCompare();
  switchTab('compare');
}}

function updateCompare() {{
  const ids = ['cmp-1', 'cmp-2', 'cmp-3', 'cmp-4'].map(id => document.getElementById(id).value).filter(v => v !== '').map(Number);
  const items = ids.map(id => ALL_DATA.find(d => d.id === id)).filter(Boolean);
  const dims = ['bass', 'lo_mid', 'hi_mid', 'treble', 'voc'];
  const dimLabels = ['Bass', 'Lo Mid', 'Hi Mid', 'Treble', 'Vokal'];
  const goal = document.getElementById('cmp-goal')?.value || 'balanced';

  const valNorm = d => d.residual != null ? Math.max(4.0, Math.min(10.0, 7.2 + d.residual * 1.1)) : (d.consensus ?? d.score ?? 6.5);
  const sndNorm = d => d.consensus ?? d.score ?? d.lab_score ?? 6.5;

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
              <div style="font-size:0.73rem;color:var(--muted);">${{fmtIDR(s.d.price)}} · Unggul ${{s.wins}} parameter</div>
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
      fill: 'toself', fillcolor: 'rgba(17,17,17,0.06)', line: {{ color: SERIES_COLORS[i], width: 2.2, dash: SERIES_DASH[i] }}, name: d.name
    }})), {{
      paper_bgcolor: '#ffffff', font: {{ family: 'Inter, sans-serif', color: '#111111', size: 10 }},
      polar: {{ bgcolor: '#fafafa', radialaxis: {{ visible: true, range: [0, 10], gridcolor: '#e5e5e5' }} }},
      legend: {{ orientation: 'h', y: -0.18 }}, margin: {{ t: 15, b: 45, l: 35, r: 35 }}
    }}, {{ responsive: true }});
  }}

  const withFr = items.map((d, i) => ({{ d, color: SERIES_COLORS[i], dash: SERIES_DASH[i] }})).filter(x => Array.isArray(x.d.fr_curve) && x.d.fr_curve.length);
  if (withFr.length) {{
    Plotly.newPlot('h2h-fr-chart', [
      {{ x: SQUIG.std_freqs, y: SQUIG.target_db, mode: 'lines', name: 'Target', line: {{ color: '#a3a3a3', width: 1.6, dash: 'dot' }} }},
      ...withFr.map(x => ({{ x: SQUIG.std_freqs, y: x.d.fr_curve, mode: 'lines', name: x.d.name, line: {{ color: x.color, width: 2.3, dash: x.dash }} }}))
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
      <div class="stat-row"><span>Harga pasar</span><span>${{fmtIDR(d.price)}}</span></div>
      <div class="stat-row"><span>Toko</span><span>${{mpButtons(d)}}</span></div>
      <div class="stat-row"><span>Catatan TAI</span><span>${{d.tai_badge || '-'}} (${{d.tai_score ?? '-'}})</span></div>
      <p style="font-size:0.77rem;color:var(--muted);margin-top:8px;">${{d.tai_verdict || d.review || ''}}</p>
      ${{d.tai_warning ? `<p class="warn-text">Catatan: ${{d.tai_warning}}</p>` : ''}}
    </div>
  `).join('');
}}

// PILIHAN UTAMA & PETA HARGA
function renderLeaders(rows) {{
  const allIems = ALL_DATA.filter(d => d.cat === 'IEM');
  const multiIems = allIems.filter(d => (d.source_count || 1) >= 2);
  const topDualScore = [...multiIems].sort((a,b) => (b.consensus||0) - (a.consensus||0)).slice(0, 4);
  const topDualValue = [...multiIems].filter(d => d.residual != null).sort((a,b) => b.residual - a.residual).slice(0, 4);
  const brackets = ['< Rp 300rb (Ultra Budget)', 'Rp 300rb - 1jt (Budget)', 'Rp 1jt - 3jt (Mid-Fi)', 'Rp 3jt - 7jt (Upper-Mid)', '> Rp 7jt (Flagship)'];
  const bestByBracket = brackets.map(b => {{
    const sub = allIems.filter(d => d.price_bracket === b && d.consensus != null);
    const best = [...sub].sort((a,x) => (x.consensus||0) - (a.consensus||0))[0];
    const bestVal = [...sub].filter(d => d.residual != null).sort((a,x) => x.residual - a.residual)[0];
    return `<li><strong>${{b.split(' (')[0]}}:</strong> Skor tertinggi ${{best ? best.name + ' (' + best.consensus + ')' : '-'}} · Paling hemat ${{bestVal ? bestVal.name + ' (+' + bestVal.residual + ')' : '-'}}</li>`;
  }});
  const ps = SUMMARY.price_shift_stats || {{}};
  const drops = (ps.top_drops || []).slice(0, 4).map(d => `<li><strong>${{d.name}}:</strong> ${{fmtIDR(d.old_price_idr)}} ke <strong class="pos">${{fmtIDR(d.real_price_idr)}} (${{d.price_diff_pct}}%)</strong></li>`).join('');
  const hikes = (ps.top_hikes || []).slice(0, 4).map(d => `<li><strong>${{d.name}}:</strong> ${{fmtIDR(d.old_price_idr)}} ke <strong class="neg">${{fmtIDR(d.real_price_idr)}} (+${{d.price_diff_pct}}%)</strong></li>`).join('');

  document.getElementById('best-iem-matrix').innerHTML = `
    <div class="brief-box"><h3>Teratas Lintas Sumber</h3><ul>
      <li><strong>Skor tertinggi:</strong> ${{topDualScore.map(d => `${{d.name}} (<strong>${{d.consensus}}</strong>)`).join(', ')}}</li>
      <li><strong>Rasio harga terbaik:</strong> ${{topDualValue.map(d => `${{d.name}} (<strong>+${{d.residual}}</strong>)`).join(', ')}}</li>
    </ul></div>
    <div class="brief-box"><h3>Patokan per Rentang Harga</h3><ul>${{bestByBracket.join('')}}</ul></div>
    <div class="brief-box"><h3>Perubahan Harga Pasar</h3><ul>${{drops}}${{hikes}}</ul></div>
  `;

  const gks = [...rows].filter(d => d.residual != null).sort((a,b) => b.residual - a.residual).slice(0, 10).reverse();
  if (gks.length) {{
    Plotly.newPlot('chart-gk-top', [{{
      x: gks.map(d => d.residual), y: gks.map(d => `${{d.name}} (${{fmtIDR(d.price).replace('Rp ','')}})`),
      type: 'bar', orientation: 'h', marker: {{ color: '#111111' }}, text: gks.map(d => `+${{d.residual.toFixed(2)}}`), textposition: 'outside'
    }}], {{ ...baseLayout, margin: {{ t: 15, r: 65, b: 40, l: 210 }}, xaxis: {{ ...baseLayout.xaxis, title: 'Value residual' }} }}, {{ responsive: true }});
  }}

  const tops = [...rows].filter(d => (d.consensus ?? d.score) != null).sort((a,b) => (b.consensus??b.score) - (a.consensus??a.score)).slice(0, 10).reverse();
  if (tops.length) {{
    Plotly.newPlot('chart-score-top', [{{
      x: tops.map(d => d.consensus ?? d.score), y: tops.map(d => d.name),
      type: 'bar', orientation: 'h', marker: {{ color: '#525252' }}, text: tops.map(d => `${{d.consensus ?? d.score}}`), textposition: 'outside'
    }}], {{ ...baseLayout, margin: {{ t: 15, r: 60, b: 40, l: 210 }}, xaxis: {{ ...baseLayout.xaxis, range: [0, 10.6], title: 'Skor gabungan' }} }}, {{ responsive: true }});
  }}
}}

function renderOverview(rows) {{
  const macroCats = CATS.filter(c => c !== 'ALL');
  Plotly.newPlot('chart-cat-overview', [
    {{ x: macroCats.map(c=>c.split(' & ')[0]), y: macroCats.map(c => ALL_DATA.filter(d => d.cat === c).length), name: 'Jumlah produk', type: 'bar', marker: {{ color: '#111111' }} }},
    {{ x: macroCats.map(c=>c.split(' & ')[0]), y: macroCats.map(c => (median(ALL_DATA.filter(d => d.cat === c && d.price).map(d => d.price)) || 0)/1e6), name: 'Median harga (juta Rp)', type: 'scatter', mode: 'lines+markers', yaxis: 'y2', line: {{ color: '#737373', width: 2.5, dash: 'dash' }} }}
  ], {{
    ...baseLayout, yaxis: {{ ...baseLayout.yaxis, title: 'Produk' }}, yaxis2: {{ title: 'Juta Rp', overlaying: 'y', side: 'right', gridcolor: 'transparent' }},
    legend: {{ orientation: 'h', y: 1.14 }}, margin: {{ t: 30, r: 50, b: 60, l: 45 }}
  }}, {{ responsive: true }});

  const scored = rows.filter(d => d.price && (d.consensus ?? d.score));
  const tierColors = {{ 'S-Tier': '#111111', 'A-Tier': '#404040', 'B-Tier': '#737373', 'C-Tier': '#a3a3a3', 'D/E-Tier': '#d4d4d4' }};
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
    {{ x: brackets.map(b=>b.split(' (')[0]), y: brackets.map(b => rows.filter(d => d.price_bracket === b).length), name: 'Produk', type: 'bar', marker: {{ color: '#111111' }} }},
    {{ x: brackets.map(b=>b.split(' (')[0]), y: brackets.map(b => {{ const sc = rows.filter(d => d.price_bracket === b && (d.consensus??d.score)).map(d => d.consensus??d.score); return sc.length ? sc.reduce((a,x)=>a+x,0)/sc.length : null; }}), name: 'Rerata skor', type: 'scatter', mode: 'lines+markers', yaxis: 'y2', line: {{ color: '#737373', width: 2.5, dash: 'dash' }} }}
  ], {{
    ...baseLayout, yaxis: {{ ...baseLayout.yaxis, title: 'Produk' }}, yaxis2: {{ title: 'Skor', overlaying: 'y', side: 'right', range: [0, 10], gridcolor: 'transparent' }},
    legend: {{ orientation: 'h', y: 1.14 }}, margin: {{ t: 30, r: 45, b: 60, l: 45 }}
  }}, {{ responsive: true }});

  const sheets = [...new Set(rows.map(d => d.sheet))].slice(0, 16);
  Plotly.newPlot('chart-subcats', [
    {{ x: sheets, y: sheets.map(s => rows.filter(d => d.sheet === s).length), name: 'Produk', type: 'bar', marker: {{ color: '#404040' }} }}
  ], {{ ...baseLayout, margin: {{ t: 25, r: 20, b: 95, l: 45 }} }}, {{ responsive: true }});
}}

// DAFTAR LENGKAP
function sortTable(k) {{ if (sortKey === k) sortAsc = !sortAsc; else {{ sortKey = k; sortAsc = false; }} renderTable(); }}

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
    <div class="stat-row"><span>Skor gabungan (5 sumber)</span><span><strong>${{d.consensus ?? d.score ?? '-'}} / 10</strong></span></div>
    <div class="stat-row"><span>Kitab / CSI / ATech / Soundmeow</span><span>${{d.kitab_score ?? '-'}} / ${{d.csi_lab_score ?? '-'}} / ${{d.atech_score ?? '-'}} / ${{d.meow_score ?? '-'}}</span></div>
    ${{d.tai_badge ? `
      <div class="note-box">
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
      ${{mpButtons(d)}}
      ${{d.csi_squig ? `<a class="btn-sm" href="${{d.csi_squig}}" target="_blank">Kurva CSI</a>` : ''}}
      ${{d.atech_squig ? `<a class="btn-sm" href="${{d.atech_squig}}" target="_blank">Kurva ATech</a>` : ''}}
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
      if (![...sel.options].some(o => Number(o.value) === items[idx].id)) {{
        const o = document.createElement('option'); o.value = items[idx].id; o.textContent = items[idx].name; sel.appendChild(o);
      }}
      sel.value = items[idx].id;
    }} else if (idx >= 2) sel.value = '';
  }});
  updateCompare();
  switchTab('compare');
}}
function exportWishlistCSV() {{
  const items = wishlistIds.map(id => ALL_DATA.find(d => d.id === id)).filter(Boolean);
  if (!items.length) {{ alert('Daftar simpan masih kosong.'); return; }}
  const hdr = ['Nama Produk', 'Kategori', 'Sumber', 'Tier', 'Harga Pasar (IDR)', 'Skor Gabungan', 'Lab FR', 'Value Residual', 'Genre Cocok', 'Catatan TAI', 'Tokopedia', 'Shopee'];
  const rows = items.map(d => [
    d.name, d.sheet, d.source, d.tier, d.price ?? '', d.consensus ?? d.score ?? '', d.lab_score ?? '', d.residual ?? '', d.best_genres, d.tai_badge, d.toped_url, d.shopee_url
  ].map(v => `"${{String(v ?? '').replace(/"/g, '""')}}"`).join(','));
  const blob = new Blob([[hdr.join(','), ...rows].join('\\n')], {{ type: 'text/csv;charset=utf-8;' }});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'daftar_simpan_audio.csv';
  a.click();
}}

// SIMULASI PAKET
function setBundleBudget(v) {{ document.getElementById('bnd-budget').value = v; renderBundle(); }}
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

// KOREKSI HARGA MANUAL (localStorage)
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
  if (d.price_kitab && d.price_kitab > 0) d.price_diff_pct = Math.round(((d.price - d.price_kitab) / d.price_kitab) * 1000) / 10;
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
  refreshAll();
  renderBundle();
  renderWishlist();
  openModal(id);
}}
function resetCustomPrice(id) {{
  delete priceOverrides[id];
  localStorage.setItem('kitab_audio_price_overrides', JSON.stringify(priceOverrides));
  location.reload();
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
function filterEqSlot(which) {{ populateEqSlot(which, document.getElementById('eq-search-' + which).value); updateAutoEQ(); }}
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
    {{ x: SQUIG.std_freqs, y: src.fr_curve, mode: 'lines', name: 'Sumber: ' + src.full_name, line: {{ color: '#111111', width: 2.4 }} }},
    {{ x: SQUIG.std_freqs, y: tgt.fr_curve, mode: 'lines', name: 'Target: ' + tgt.full_name, line: {{ color: '#737373', width: 2.2, dash: 'dash' }} }}
  ], {{ ...baseLayout, xaxis: {{ ...baseLayout.xaxis, type: 'log', tickvals: [20, 100, 500, 1000, 3000, 8000, 16000] }}, yaxis: {{ ...baseLayout.yaxis, range: [-15, 16], title: 'dB' }}, legend: {{ orientation: 'h', y: 1.14 }} }}, {{ responsive: true }});

  Plotly.newPlot('chart-eq-delta', [
    {{ x: SQUIG.std_freqs, y: delta, type: 'bar', name: 'Koreksi (dB)', marker: {{ color: delta.map(v => v >= 0 ? '#111111' : '#a3a3a3') }} }}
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

applyAllPriceOverrides();
initCatBar();
refreshAll();
initSquigTab();
initAutoEQ();
saveWishlist();
renderWishlist();
renderBundle();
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
print('Monochrome clean dashboard generated:', out_path, 'and', idx_path)
