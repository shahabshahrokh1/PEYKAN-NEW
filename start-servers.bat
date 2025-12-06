@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 اجرای سرورهای Peykan Tourism
echo ========================================
echo.

REM بررسی Backend
if not exist "backend\venv" (
    echo ❌ Virtual environment یافت نشد!
    echo 💡 لطفاً ابتدا run-local-windows.bat را اجرا کنید
    pause
    exit /b 1
)

REM بررسی Frontend
if not exist "frontend\node_modules" (
    echo ❌ Node modules یافت نشد!
    echo 💡 لطفاً ابتدا run-local-windows.bat را اجرا کنید
    pause
    exit /b 1
)

echo ✅ محیط آماده است
echo.
echo 🔧 در حال اجرای Backend...
start "Django Backend - Port 8000" cmd /k "cd /d %CD%\backend && venv\Scripts\python.exe manage.py runserver"

timeout /t 3 /nobreak >nul

echo 🎨 در حال اجرای Frontend...
start "Next.js Frontend - Port 3000" cmd /k "cd /d %CD%\frontend && npm run dev"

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
echo 💡 برای توقف: Ctrl+C در هر پنجره
echo.
pause
