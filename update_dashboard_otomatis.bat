@echo off
echo ====================================================================
echo   AUTO-UPDATE: KITAB AUDIO INTELLIGENCE DASHBOARD (5-SOURCE)
echo ====================================================================
cd /d "%~dp0"

echo [1/5] Mengunduh Spreadsheet Kitab Audio & Soundmeow terbaru...
python -c "import urllib.request; urllib.request.urlretrieve('https://docs.google.com/spreadsheets/d/1KXDCrMErS1ZjjJhxjTYqNax1bjWWl4peXv0eaLMlxVc/export?format=xlsx', 'data/iem_spreadsheet.xlsx'); urllib.request.urlretrieve('https://docs.google.com/spreadsheets/d/1mSC0P8Y1YKM4FOTMYB6QyTvF03oWTsBe7_jA2QOyWhs/export?format=csv&gid=0', 'data/soundmeow_ratings.csv'); print('OK: Spreadsheets updated')"

echo [2/5] Memproses 22 kategori dan mengekstrak link marketplace + harga live CSI-Zone...
python scripts\analyze_iem_kitab.py
python scripts\analyze_all_categories.py
python scripts\extract_marketplace_links_and_live_prices.py

echo [3/5] Menggabungkan 4 Sumber (Kitab + CSI-Zone + ATechReviews + Soundmeow) & Model 7 Genre...
python scripts\integrate_atech_and_genre_model.py

echo [4/5] Mengintegrasikan Sentimen Komunitas Tongkrongan Audio Indonesia (TAI)...
python scripts\integrate_community_tai.py

echo [5/5] Membangun Dashboard HTML (outputs/ & index.html)...
python scripts\build_iem_dashboard.py

echo ====================================================================
echo   SELESAI! Dashboard terbaru siap dibuka di:
echo   - outputs\dashboard_perbandingan_iem_kitab_audio.html
echo   - index.html (http://localhost/project%%20antigrac/perbandingan%%20harga/)
echo ====================================================================
pause
