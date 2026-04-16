@echo off
echo ========================================
echo Koombiyo Token Setup
echo ========================================
echo.

echo This script will help you get your API token.
echo.
echo Make sure Koombiyo backend is running on port 5000
echo.

set /p username="Username (admin): "
if "%username%"=="" set username=admin

set /p password="Password (admin123): "
if "%password%"=="" set password=admin123

echo.
echo Logging in to Koombiyo...

python -c "import requests; r=requests.post('http://localhost:5000/api/auth/login', json={'username':'%username%','password':'%password%'}); token=r.json().get('token',''); open('.token','w').write(token); print('✅ Token saved!' if token else '❌ Login failed')"

echo.
if exist .token (
    echo ✅ Setup complete! You can now run the scraper.
) else (
    echo ❌ Setup failed. Please check if backend is running.
)

pause
