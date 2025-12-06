@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 راه‌اندازی پروژه Peykan Tourism
echo ========================================
echo.

REM بررسی Python
echo [1/6] بررسی Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python نصب نیست! لطفاً Python 3.10+ را نصب کنید.
    echo    دانلود: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✅ Python نصب است

REM بررسی Node.js
echo [2/6] بررسی Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js نصب نیست! لطفاً Node.js 18+ را نصب کنید.
    echo    دانلود: https://nodejs.org/
    pause
    exit /b 1
)
echo ✅ Node.js نصب است
echo.

REM راه‌اندازی Backend
echo ========================================
echo 🔧 راه‌اندازی Backend (Django)
echo ========================================
cd backend

REM بررسی virtual environment
echo [3/6] بررسی virtual environment...
if exist "venv\Scripts\python.exe" (
    REM تست virtual environment
    venv\Scripts\python.exe --version >nul 2>&1
    if errorlevel 1 (
        echo ⚠️ Virtual environment قدیمی است، در حال بازسازی...
        rmdir /s /q venv
        python -m venv venv
        if errorlevel 1 (
            echo ❌ خطا در ایجاد virtual environment
            pause
            exit /b 1
        )
        echo ✅ Virtual environment جدید ایجاد شد
    ) else (
        echo ✅ Virtual environment موجود و سالم است
    )
) else (
    echo ایجاد virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ خطا در ایجاد virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment ایجاد شد
)

REM فعال‌سازی virtual environment
echo [4/6] فعال‌سازی virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ خطا در فعال‌سازی virtual environment
    pause
    exit /b 1
)
echo ✅ Virtual environment فعال شد

REM نصب پکیج‌های Python
echo [5/6] بررسی و نصب پکیج‌های Python...
venv\Scripts\python.exe -c "import django" >nul 2>&1
if errorlevel 1 (
    echo نصب پکیج‌های Python... (ممکن است چند دقیقه طول بکشد)
    venv\Scripts\python.exe -m pip install --upgrade pip --quiet
    venv\Scripts\pip.exe install -r requirements.txt --quiet
    if errorlevel 1 (
        echo ❌ خطا در نصب پکیج‌ها
        echo 💡 اگر مشکل psycopg2 دارید، نگران نباشید - SQLite استفاده می‌شود
        echo.
        echo در حال تلاش مجدد بدون psycopg2...
        venv\Scripts\pip.exe install Django djangorestframework django-cors-headers --quiet
        if errorlevel 1 (
            pause
            exit /b 1
        )
    )
    echo ✅ پکیج‌های Python نصب شدند
) else (
    echo ✅ پکیج‌های Python نصب هستند
)

REM بررسی فایل .env
if not exist ".env" (
    echo [6/6] ایجاد فایل .env...
    copy env.development .env >nul
    echo ✅ فایل .env ایجاد شد
) else (
    echo [6/6] فایل .env موجود است
)

REM اجرای migrations
echo.
echo اجرای migrations...
venv\Scripts\python.exe manage.py migrate
if errorlevel 1 (
    echo ⚠️ خطا در migrations - ممکن است دیتابیس قبلاً ایجاد شده باشد
)

echo.
echo ========================================
echo ✅ Backend آماده است!
echo ========================================
echo.
echo 🌐 Backend در حال اجرا روی: http://localhost:8000
echo 🔐 Admin Panel: http://localhost:8000/admin
echo 📚 API Docs: http://localhost:8000/api/schema/swagger-ui/
echo.
echo 💡 برای ایجاد کاربر ادمین:
echo    python manage.py createsuperuser
echo.
echo 🚀 در حال اجرای Django server...
echo.

REM اجرای Django server
start "Django Backend" cmd /k "cd /d %CD% && venv\Scripts\python.exe manage.py runserver"

REM بازگشت به root directory
cd ..

REM راه‌اندازی Frontend
echo.
echo ========================================
echo 🎨 راه‌اندازی Frontend (Next.js)
echo ========================================
cd frontend

REM بررسی node_modules
if not exist "node_modules" (
    echo نصب پکیج‌های Node.js... (ممکن است چند دقیقه طول بکشد)
    call npm install
    if errorlevel 1 (
        echo ❌ خطا در نصب پکیج‌های Node.js
        pause
        exit /b 1
    )
    echo ✅ پکیج‌های Node.js نصب شدند
) else (
    echo ✅ پکیج‌های Node.js نصب هستند
)

REM بررسی فایل .env.local
if not exist ".env.local" (
    echo ایجاد فایل .env.local...
    (
        echo NODE_ENV=development
        echo NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
        echo NEXT_PUBLIC_SITE_URL=http://localhost:3000
        echo NEXT_TELEMETRY_DISABLED=1
    ) > .env.local
    echo ✅ فایل .env.local ایجاد شد
) else (
    echo ✅ فایل .env.local موجود است
)

echo.
echo ========================================
echo ✅ Frontend آماده است!
echo ========================================
echo.
echo 🌐 Frontend در حال اجرا روی: http://localhost:3000
echo.
echo 🚀 در حال اجرای Next.js server...
echo.

REM اجرای Next.js server
start "Next.js Frontend" cmd /k "cd /d %CD% && npm run dev"

REM بازگشت به root directory
cd ..

echo.
echo ========================================
echo 🎉 پروژه با موفقیت راه‌اندازی شد!
echo ========================================
echo.
echo 📍 لینک‌های مهم:
echo    Frontend:  http://localhost:3000
echo    Backend:   http://localhost:8000
echo    Admin:     http://localhost:8000/admin
echo    API Docs:  http://localhost:8000/api/schema/swagger-ui/
echo.
echo 💡 نکات:
echo    - دو پنجره CMD باز شده‌اند (Backend و Frontend)
echo    - برای توقف سرورها: Ctrl+C در هر پنجره
echo    - برای ایجاد کاربر ادمین: python manage.py createsuperuser
echo.
echo 📚 مستندات بیشتر:
echo    - README.md
echo    - docs/setup/راهنمای_راه_اندازی_لوکال.md
echo.
pause
