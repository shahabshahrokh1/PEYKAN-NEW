# Python 3.14 Compatibility Fix Guide

## Problem
Django 5.1.5 does not officially support Python 3.14 yet. The error occurs in Django's template context copying mechanism:

```
AttributeError: 'super' object has no attribute 'dicts' and no __dict__ for setting new attributes
```

## Quick Fix (Temporary Workaround)

I've applied a temporary patch to make Django work with Python 3.14. To test it:

1. Run the test script:
   ```bash
   test_python314_fix.bat
   ```

2. If successful, you can continue development, but be aware this is not officially supported.

## Recommended Solution (Downgrade Python)

The proper fix is to use Python 3.12 or 3.13, which are officially supported by Django 5.1.5.

### Step-by-Step Instructions:

#### 1. Download Python 3.12
- Visit: https://www.python.org/downloads/
- Download Python 3.12.x (latest stable)
- Install it (make sure to check "Add Python to PATH")

#### 2. Delete Old Virtual Environment
```bash
cd backend
rmdir /s /q venv
```

#### 3. Create New Virtual Environment with Python 3.12
```bash
# If you have multiple Python versions installed
py -3.12 -m venv venv

# Or if Python 3.12 is your default
python -m venv venv
```

#### 4. Activate Virtual Environment
```bash
venv\Scripts\activate
```

#### 5. Verify Python Version
```bash
python --version
# Should show: Python 3.12.x
```

#### 6. Upgrade pip
```bash
python -m pip install --upgrade pip
```

#### 7. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 8. Run Migrations
```bash
python manage.py migrate
```

#### 9. Create Superuser (if needed)
```bash
python manage.py createsuperuser
```

#### 10. Start Development Server
```bash
python manage.py runserver
```

## Alternative: Upgrade Django (Experimental)

You could try upgrading to Django 5.2 (when available) which may support Python 3.14:

```bash
pip install --upgrade django
```

**Warning:** This may break compatibility with other packages and is not recommended for production.

## What the Patch Does

The temporary patch (`peykan/python314_patch.py`) modifies Django's `Context.__copy__` method to handle Python 3.14's changes to the `super()` object. It:

1. Detects if you're running Python 3.14+
2. Patches the Context class to safely copy template contexts
3. Handles edge cases where objects can't be copied normally

## Verification

After applying either fix, verify everything works:

1. Check for errors:
   ```bash
   python manage.py check
   ```

2. Access the admin panel:
   ```
   http://127.0.0.1:8000/admin/users/user/
   ```

3. Test user management features

## Support Matrix

| Python Version | Django 5.1.5 | Status |
|---------------|--------------|--------|
| 3.10          | ✅ Supported | Stable |
| 3.11          | ✅ Supported | Stable |
| 3.12          | ✅ Supported | Stable |
| 3.13          | ✅ Supported | Stable |
| 3.14          | ❌ Not Supported | Use patch (temporary) |

## Need Help?

If you encounter issues:

1. Check Django's official compatibility: https://docs.djangoproject.com/en/5.1/faq/install/
2. Review the error logs in `backend/logs/debug.log`
3. Try the recommended Python 3.12 downgrade

## Files Modified

- `backend/peykan/settings.py` - Added patch import
- `backend/peykan/python314_patch.py` - Compatibility patch (new file)
- `fix_python_version.bat` - Downgrade instructions
- `test_python314_fix.bat` - Test script

---

**Recommendation:** Use Python 3.12 for production stability. The patch is only for temporary development use.
