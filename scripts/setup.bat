@echo off
echo ==========================================
echo  Lead Scraper Setup
echo ==========================================

echo Creating virtual environment...
python -m venv venv

echo Installing dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

echo Installing Playwright browsers...
playwright install chromium

echo.
echo ==========================================
echo Setup complete!
echo ==========================================
echo.
echo Next steps:
echo   1. Create .token file with your JWT token
echo   2. Run: python src/scraper.py
echo   3. Or run: python src/complete_scraper.py
echo.
pause
