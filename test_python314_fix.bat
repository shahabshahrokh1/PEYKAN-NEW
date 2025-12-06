@echo off
echo ========================================
echo Testing Python 3.14 Compatibility Fix
echo ========================================
echo.

cd backend

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Current Python version:
python --version

echo.
echo Testing Django with the patch...
python manage.py check

echo.
echo If the check passes, try accessing the admin panel:
echo http://127.0.0.1:8000/admin/users/user/
echo.
echo Press any key to start the development server...
pause

python manage.py runserver

deactivate
