@echo off
echo ========================================
echo Python 3.14 Compatibility Fix
echo ========================================
echo.
echo Current Python version: 3.14.0
echo Django version: 5.1.5
echo.
echo Problem: Django 5.1.5 does not support Python 3.14 yet
echo.
echo RECOMMENDED SOLUTION:
echo 1. Install Python 3.12 or 3.13 from python.org
echo 2. Recreate your virtual environment with the new Python version
echo.
echo Steps to fix:
echo ========================================
echo.
echo 1. Download Python 3.12 from: https://www.python.org/downloads/
echo.
echo 2. Delete the old virtual environment:
echo    rmdir /s /q backend\venv
echo.
echo 3. Create new virtual environment with Python 3.12:
echo    cd backend
echo    py -3.12 -m venv venv
echo.
echo 4. Activate the new virtual environment:
echo    venv\Scripts\activate
echo.
echo 5. Reinstall dependencies:
echo    python -m pip install --upgrade pip
echo    pip install -r requirements.txt
echo.
echo 6. Run migrations:
echo    python manage.py migrate
echo.
echo 7. Start the server:
echo    python manage.py runserver
echo.
echo ========================================
echo.
pause
