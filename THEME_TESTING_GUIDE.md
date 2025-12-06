# Theme Testing Guide

Quick reference for testing the default language and theme implementation.

## Quick Start

### Run Automated Tests (Windows)
```cmd
cd plusistanbul
.\test-theme-integration.bat
```

### Run Automated Tests (Linux/Mac)
```bash
cd plusistanbul
chmod +x test-theme-integration.sh
./test-theme-integration.sh
```

### Open Interactive Test Page
Open `test-theme-validation.html` in your browser for interactive testing.

## Manual Testing Steps

### 1. Test Fresh Browser Load
1. Open browser in Incognito/Private mode
2. Navigate to `http://localhost:3000`
3. Verify:
   - ✓ Language is Persian (فارسی)
   - ✓ Text direction is RTL
   - ✓ Theme is Light Mode (if system is light)

### 2. Test Theme Toggle
1. Click theme toggle button
2. Verify theme changes to Dark
3. Open DevTools (F12)
4. Check: `localStorage.getItem('theme')` should be `'dark'`
5. Reload page
6. Verify Dark theme persists

### 3. Test System Preference
1. Enable Dark Mode in your OS
2. Clear browser LocalStorage: `localStorage.clear()`
3. Reload page
4. Verify site respects system Dark Mode
5. Toggle to Light Mode manually
6. Verify user preference overrides system

### 4. Test Language Switching
1. Switch language to English
2. Verify content changes to English
3. Verify text direction changes to LTR
4. Verify theme remains unchanged

## Test Files

- `test-theme-validation.html` - Interactive browser test page
- `test-theme-integration.bat` - Windows automated test script
- `test-theme-integration.sh` - Linux/Mac automated test script
- `.kiro/specs/default-language-theme-fix/TEST_REPORT.md` - Detailed test report

## Expected Results

### Theme Priority Logic
1. **User saved preference** (highest priority)
2. **System color scheme preference**
3. **Default Light Mode** (fallback)

### Language Priority
1. **User saved preference**
2. **Default Persian (fa)**

## Troubleshooting

### Frontend not running?
```bash
cd frontend
npm run dev
```

### Tests failing?
Check that all files exist:
- `frontend/lib/contexts/ThemeContext.tsx`
- `frontend/i18n/config.js`
- `frontend/middleware.ts`
- `backend/peykan/settings.py`
- `backend/peykan/middleware.py`

## Requirements Coverage

- ✅ 5.1: Fresh browser displays Persian + Light theme
- ✅ 5.2: Language switching works correctly
- ✅ 5.3: Theme toggle works and persists
- ✅ 5.4: Backend API defaults to Persian
- ✅ 5.5: Works in dev and production environments

## Next Steps

After completing manual tests:
1. Update test results in TEST_REPORT.md
2. Test in different browsers (Chrome, Firefox, Safari)
3. Test on mobile devices
4. Test API endpoints with curl/Postman
5. Deploy to production

---

For detailed information, see: `.kiro/specs/default-language-theme-fix/TEST_REPORT.md`
