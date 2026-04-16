@echo off
title  Lead Scraper
color 0A

echo ========================================
echo     Lead Scraper
echo ========================================
echo.

:: Check if token exists
if not exist .token (
    echo [INFO] No token found. Attempting auto-login...
    echo.

    python -c "import requests; r=requests.post('http://localhost:5000/api/auth/login', json={'username':'admin','password':'admin123'}); token=r.json().get('token',''); open('.token','w').write(token); print('Token saved' if token else 'Login failed')" 2>nul

    if not exist .token (
        echo.
        echo [ERROR] Auto-login failed. Please enter credentials:
        echo.

        set /p username=Username (admin): 
        if "%username%"=="" set username=admin

        set /p password=Password (admin123): 
        if "%password%"=="" set password=admin123

        python -c "import requests; r=requests.post('http://localhost:5000/api/auth/login', json={'username':'%username%','password':'%password%'}); token=r.json().get('token',''); open('.token','w').write(token); print('Token saved' if token else 'Login failed')"
    )
)

:: Check if token was created
if exist .token (
    echo.
    echo [OK] Token ready! Starting scraper...
    echo.

    python src/scraper_auto.py
) else (
    echo.
    echo [ERROR] Could not get authentication token.
    echo Make sure backend is running on port 5000
    echo.
    pause
)