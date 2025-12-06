@echo off
REM Theme Integration Test Script for Windows
REM Tests the theme functionality according to requirements 5.1-5.5

echo ==========================================
echo Theme ^& Language Integration Test
echo Plus Istanbul - Default Language ^& Theme Fix
echo ==========================================
echo.

set PASS=0
set FAIL=0
set TOTAL=0

echo [Test 1: Verifying ThemeContext Implementation]
echo ----------------------------------------

if exist "frontend\lib\contexts\ThemeContext.tsx" (
    findstr /C:"Priority 1: Check for saved user preference" frontend\lib\contexts\ThemeContext.tsx >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m ThemeContext has priority logic documentation
        set /a PASS+=1
    ) else (
        echo [31m[FAIL][0m ThemeContext has priority logic documentation
        set /a FAIL+=1
    )
    set /a TOTAL+=1
    
    findstr /C:"savedTheme === 'light' || savedTheme === 'dark'" frontend\lib\contexts\ThemeContext.tsx >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m ThemeContext validates savedTheme
        set /a PASS+=1
    ) else (
        echo [31m[FAIL][0m ThemeContext validates savedTheme
        set /a FAIL+=1
    )
    set /a TOTAL+=1
    
    findstr /C:"window.matchMedia('(prefers-color-scheme: dark)')" frontend\lib\contexts\ThemeContext.tsx >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m ThemeContext checks system preference
        set /a PASS+=1
    ) else (
        echo [31m[FAIL][0m ThemeContext checks system preference
        set /a FAIL+=1
    )
    set /a TOTAL+=1
    
    findstr /C:"try {" frontend\lib\contexts\ThemeContext.tsx >nul
    if %errorlevel% equ 0 (
        findstr /C:"catch" frontend\lib\contexts\ThemeContext.tsx >nul
        if %errorlevel% equ 0 (
            echo [32m[PASS][0m ThemeContext has error handling
            set /a PASS+=1
        ) else (
            echo [31m[FAIL][0m ThemeContext has error handling
            set /a FAIL+=1
        )
    ) else (
        echo [31m[FAIL][0m ThemeContext has error handling
        set /a FAIL+=1
    )
    set /a TOTAL+=1
) else (
    echo [31m[FAIL][0m ThemeContext.tsx not found
    set /a FAIL+=1
    set /a TOTAL+=1
)

echo.
echo [Test 2: Verifying i18n Configuration]
echo ----------------------------------------

if exist "frontend\i18n\config.js" (
    findstr /C:"defaultLocale" frontend\i18n\config.js | findstr /C:"'fa'" >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m i18n defaultLocale is 'fa'
        set /a PASS+=1
    ) else (
        echo [31m[FAIL][0m i18n defaultLocale is 'fa'
        set /a FAIL+=1
    )
    set /a TOTAL+=1
) else (
    echo [31m[FAIL][0m i18n config.js not found
    set /a FAIL+=1
    set /a TOTAL+=1
)

echo.
echo [Test 3: Verifying Middleware Configuration]
echo ----------------------------------------

if exist "frontend\middleware.ts" (
    findstr /C:"localePrefix" frontend\middleware.ts | findstr /C:"'always'" >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m Middleware has localePrefix: 'always'
        set /a PASS+=1
    ) else (
        echo [31m[FAIL][0m Middleware has localePrefix: 'always'
        set /a FAIL+=1
    )
    set /a TOTAL+=1
) else (
    echo [31m[FAIL][0m middleware.ts not found
    set /a FAIL+=1
    set /a TOTAL+=1
)

echo.
echo [Test 4: Verifying Backend Django Settings]
echo ----------------------------------------

if exist "backend\peykan\settings.py" (
    findstr /C:"LANGUAGE_CODE" backend\peykan\settings.py | findstr /C:"'fa'" >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m Django LANGUAGE_CODE defaults to 'fa'
        set /a PASS+=1
    ) else (
        findstr /C:"DEFAULT_LANGUAGE" backend\peykan\settings.py | findstr /C:"'fa'" >nul
        if %errorlevel% equ 0 (
            echo [32m[PASS][0m Django LANGUAGE_CODE defaults to 'fa'
            set /a PASS+=1
        ) else (
            echo [31m[FAIL][0m Django LANGUAGE_CODE defaults to 'fa'
            set /a FAIL+=1
        )
    )
    set /a TOTAL+=1
) else (
    echo [31m[FAIL][0m Django settings.py not found
    set /a FAIL+=1
    set /a TOTAL+=1
)

echo.
echo [Test 5: Verifying Backend Language Middleware]
echo ----------------------------------------

if exist "backend\peykan\middleware.py" (
    findstr /C:"request.LANGUAGE_CODE" backend\peykan\middleware.py | findstr /C:"'fa'" >nul
    if %errorlevel% equ 0 (
        echo [32m[PASS][0m Language middleware defaults to 'fa'
        set /a PASS+=1
    ) else (
        echo [31m[FAIL][0m Language middleware defaults to 'fa'
        set /a FAIL+=1
    )
    set /a TOTAL+=1
) else (
    echo [31m[FAIL][0m Language middleware.py not found
    set /a FAIL+=1
    set /a TOTAL+=1
)

echo.
echo [Test 6: Frontend Runtime Tests]
echo ----------------------------------------
echo Checking if frontend is running...

curl -s http://localhost:3000 >nul 2>&1
if %errorlevel% equ 0 (
    echo [32m[PASS][0m Frontend is running on http://localhost:3000
    echo.
    echo For complete runtime testing, please:
    echo 1. Open http://localhost:3000 in a fresh browser
    echo 2. Open browser DevTools ^(F12^)
    echo 3. Clear LocalStorage: localStorage.clear^(^)
    echo 4. Reload the page
    echo 5. Check that light theme is applied by default
    echo 6. Toggle theme and verify it saves to LocalStorage
    echo.
    echo Or open the test validation page:
    echo file:///%CD%\test-theme-validation.html
) else (
    echo [33m[SKIP][0m Frontend is not running
    echo Please start the frontend with: cd frontend ^&^& npm run dev
)

echo.
echo ==========================================
echo Test Summary
echo ==========================================
echo Total Tests: %TOTAL%
echo Passed: %PASS%
echo Failed: %FAIL%
echo.

if %FAIL% equ 0 (
    echo [32mAll tests passed![0m
    exit /b 0
) else (
    echo [31mSome tests failed. Please review the output above.[0m
    exit /b 1
)
