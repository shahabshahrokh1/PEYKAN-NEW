@echo off
chcp 65001 >nul
echo ========================================
echo ⚡ نصب سریع پروژه (پکیج‌های ضروری)
echo ========================================
echo.

cd backend

REM بازسازی virtual environment
echo [1/4] بازسازی virtual environment...
if exist "venv" (
    rmdir /s /q venv
)
python -m venv venv
echo ✅ Virtual environment ایجاد شد

REM نصب پکیج‌های ضروری
echo.
echo [2/4] نصب پکیج‌های ضروری...
venv\Scripts\python.exe -m pip install --upgrade pip --quiet
venv\Scripts\pip.exe install Django==5.1.5 djangorestframework==3.15.2 django-cors-headers==4.6.0 --quiet
venv\Scripts\pip.exe install django-filter==24.3 django-environ==0.11.2 python-decouple==3.8 --quiet
venv\Scripts\pip.exe install dj-database-url==2.3.0 djangorestframework-simplejwt==5.4.0 --quiet
venv\Scripts\pip.exe install whitenoise==6.8.2 requests==2.32.3 python-dotenv==1.0.1 --quiet
venv\Scripts\pip.exe install Pillow==11.1.0 --quiet
echo ✅ پکیج‌های ضروری نصب شدند

REM ایجاد .env
echo.
echo [3/4] تنظیم فایل .env...
if not exist ".env" (
    copy env.development .env >nul
    echo ✅ فایل .env ایجاد شد
) else (
    echo ✅ فایل .env موجود است
)

REM اجرای migrations
echo.
echo [4/4] راه‌اندازی database...
venv\Scripts\python.exe manage.py migrate
echo ✅ Database آماده است

cd ..

echo.
echo ========================================
echo ✅ نصب سریع کامل شد!
echo ========================================
echo.
echo 💡 برای اجرای پروژه:
echo    start-servers.bat
echo.
pause
