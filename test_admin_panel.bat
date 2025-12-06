@echo off
echo ========================================
echo Testing Admin Panel After Python 3.14 Fix
echo ========================================
echo.
echo Server is running at: http://127.0.0.1:8000
echo.
echo Please test the following URLs in your browser:
echo.
echo 1. Admin Login Page:
echo    http://127.0.0.1:8000/admin/
echo.
echo 2. User Management:
echo    http://127.0.0.1:8000/admin/users/user/
echo.
echo 3. API Root:
echo    http://127.0.0.1:8000/api/v1/
echo.
echo ========================================
echo Test Results:
echo ========================================
echo.

echo Testing Admin Login Page...
curl -s -o nul -w "Admin Login: %%{http_code}\n" http://127.0.0.1:8000/admin/

echo Testing User Management (will redirect to login if not authenticated)...
curl -s -o nul -w "User Management: %%{http_code}\n" http://127.0.0.1:8000/admin/users/user/

echo Testing API Root...
curl -s -o nul -w "API Root: %%{http_code}\n" http://127.0.0.1:8000/api/v1/

echo.
echo ========================================
echo If all tests show 200 or 302, the fix is working!
echo 200 = Success
echo 302 = Redirect (normal for protected pages)
echo 500 = Error (fix not working)
echo ========================================
echo.
echo Now open your browser and login to test the full admin panel:
echo http://127.0.0.1:8000/admin/
echo.
pause
