@echo off
chcp 65001 >nul
echo ========================================
echo 🛑 توقف سرورهای Peykan Tourism
echo ========================================
echo.

echo در حال جستجوی پروسه‌های Django...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do (
    echo یافت شد: PID %%a
    taskkill /PID %%a /F >nul 2>&1
    if not errorlevel 1 (
        echo ✅ Django متوقف شد
    )
)

echo.
echo در حال جستجوی پروسه‌های Next.js...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do (
    echo یافت شد: PID %%a
    taskkill /PID %%a /F >nul 2>&1
    if not errorlevel 1 (
        echo ✅ Next.js متوقف شد
    )
)

echo.
echo ========================================
echo ✅ تمام سرورها متوقف شدند
echo ========================================
echo.
pause
