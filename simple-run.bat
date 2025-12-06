@echo off
chcp 65001 >nul
echo ========================================
echo ⚡ اجرای ساده پروژه
echo ========================================
echo.

REM Backend
echo [1/2] راه‌اندازی Backend...
cd backend

REM بررسی Django
venv\Scripts\python.exe -c "import django" >nul 2>&1
if errorlevel 1 (
    echo Django نصب نیست، در حال نصب...
    venv\Scripts\pip.exe install Django djangorestframework django-cors-headers --quiet
)

REM ایجاد .env
if not exist ".env" (
    copy env.development .env >nul
)

REM اجرای migrations
venv\Scripts\python.exe manage.py migrate >nul 2>&1

echo ✅ Backend آماده است
echo 🚀 در حال اجرای Django...
start "Django Backend - http://localhost:8000" cmd /k "cd /d %CD% && venv\Scripts\python.exe manage.py runserver"

cd ..

REM Frontend
echo.
echo [2/2] راه‌اندازی Frontend...
cd frontend

REM بررسی node_modules
if not exist "node_modules" (
    echo Node modules نصب نیست، لطفاً صبر کنید...
    call npm install
)

REM ایجاد .env.local
if not exist ".env.local" (
    (
        echo NODE_ENV=development
        echo NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
        echo NEXT_PUBLIC_SITE_URL=http://localhost:3000
        echo NEXT_TELEMETRY_DISABLED=1
    ) > .env.local
)

echo ✅ Frontend آماده است
echo 🚀 در حال اجرای Next.js...
start "Next.js Frontend - http://localhost:3000" cmd /k "cd /d %CD% && npm run dev"

cd ..

echo.
echo ========================================
echo ✅ سرورها در حال اجرا هستند!
echo ========================================
echo.
echo 📍 لینک‌ها:
echo    Frontend:  http://localhost:3000
echo    Backend:   http://localhost:8000
echo    Admin:     http://localhost:8000/admin
echo.
pause
