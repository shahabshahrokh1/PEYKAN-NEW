# راهنمای نصب و اجرای پروژه در ویندوز

## مشکلات رایج و راه‌حل‌ها

### 1. مشکل Virtual Environment قدیمی

**خطا:**
```
did not find executable at 'C:\Users\...\Python313\python.exe': The system cannot find the path specified.
```

**علت:** Virtual environment با نسخه دیگری از Python ساخته شده که دیگر وجود ندارد.

**راه‌حل:**
```bash
# حذف virtual environment قدیمی
rmdir /s /q venv

# ساخت virtual environment جدید
python -m venv venv_new

# فعال‌سازی
venv_new\Scripts\activate
```

---

### 2. مشکل psycopg2-binary

**خطا:**
```
Error: pg_config executable not found.
```

**علت:** psycopg2 برای PostgreSQL است و در ویندوز نیاز به نصب PostgreSQL دارد.

**راه‌حل:**
- در محیط development از SQLite استفاده کنید (پیش‌فرض است)
- از فایل `requirements.windows.txt` استفاده کنید که psycopg2 ندارد
- یا psycopg2 را از requirements حذف کنید

```bash
pip install -r requirements.windows.txt
```

---

### 3. مشکل ModuleNotFoundError

**خطاهای رایج:**
```
ModuleNotFoundError: No module named 'django'
ModuleNotFoundError: No module named 'celery'
ModuleNotFoundError: No module named 'dotenv'
ModuleNotFoundError: No module named 'modeltranslation'
ModuleNotFoundError: No module named 'debug_toolbar'
ModuleNotFoundError: No module named 'django_celery_beat'
```

**علت:** پکیج‌ها نصب نشده‌اند یا virtual environment فعال نیست.

**راه‌حل:**
```bash
# مطمئن شوید virtual environment فعال است
venv_new\Scripts\activate

# نصب پکیج‌ها به ترتیب
pip install --upgrade pip
pip install Django djangorestframework
pip install django-cors-headers django-filter djangorestframework-simplejwt
pip install django-environ python-decouple dj-database-url
pip install whitenoise requests python-dotenv
pip install Pillow reportlab
pip install celery redis django-redis
pip install django-celery-beat
pip install django-modeltranslation django-parler
pip install drf-spectacular arabic-reshaper python-bidi
pip install django-allauth dj-rest-auth
pip install drf-nested-routers google-auth
pip install django-debug-toolbar
```

یا به صورت یکجا:
```bash
pip install -r requirements.windows.txt
```

---

### 4. مشکل قطع شدن اتصال اینترنت

**خطا:**
```
ConnectionResetError: [WinError 10054] An existing connection was forcibly closed by the remote host
```

**علت:** قطع شدن اتصال اینترنت در حین دانلود پکیج‌ها.

**راه‌حل:**
- دوباره دستور نصب را اجرا کنید
- از VPN استفاده کنید
- پکیج‌ها را به صورت جداگانه نصب کنید

---

## دستورات نصب کامل

### گام 1: ساخت Virtual Environment

```bash
# رفتن به پوشه backend
cd backend

# ساخت virtual environment جدید
python -m venv venv_new

# فعال‌سازی
venv_new\Scripts\activate
```

### گام 2: به‌روزرسانی pip

```bash
python -m pip install --upgrade pip
```

### گام 3: نصب پکیج‌ها

**روش اول (پیشنهادی برای ویندوز):**
```bash
pip install -r requirements.windows.txt
```

**روش دوم (نصب مرحله‌ای):**
```bash
# مرحله 1: Django و DRF
pip install Django djangorestframework

# مرحله 2: پکیج‌های اصلی
pip install django-cors-headers django-filter djangorestframework-simplejwt

# مرحله 3: تنظیمات
pip install django-environ python-decouple dj-database-url

# مرحله 4: ابزارها
pip install whitenoise requests python-dotenv

# مرحله 5: پردازش فایل
pip install Pillow reportlab

# مرحله 6: Celery و Redis
pip install celery redis django-redis django-celery-beat

# مرحله 7: چندزبانه
pip install django-modeltranslation django-parler

# مرحله 8: API و PDF
pip install drf-spectacular arabic-reshaper python-bidi

# مرحله 9: احراز هویت
pip install django-allauth dj-rest-auth

# مرحله 10: سایر
pip install drf-nested-routers google-auth django-debug-toolbar
```

### گام 4: بررسی نصب

```bash
pip list
```

باید تمام پکیج‌های زیر را ببینید:
- Django
- djangorestframework
- celery
- redis
- django-celery-beat
- و غیره...

### گام 5: اجرای مایگریشن‌ها

```bash
python manage.py migrate
```

### گام 6: اجرای سرور

```bash
python manage.py runserver
```

سرور روی `http://127.0.0.1:8000/` اجرا می‌شود.

---

## بررسی مشکلات

### بررسی Python

```bash
python --version
```

باید Python 3.10 یا بالاتر باشد.

### بررسی Virtual Environment

```bash
# باید مسیر venv_new را نشان دهد
where python
```

### بررسی پکیج‌های نصب شده

```bash
pip list | findstr django
pip list | findstr celery
```

---

## نکات مهم

1. **همیشه virtual environment را فعال کنید** قبل از اجرای دستورات
2. **از SQLite استفاده کنید** برای development (نیازی به PostgreSQL نیست)
3. **Redis اختیاری است** برای development - اگر ندارید، Celery کار نمی‌کند ولی Django اجرا می‌شود
4. **gunicorn در ویندوز کار نمی‌کند** - از `python manage.py runserver` استفاده کنید
5. **فایل .env را بررسی کنید** - باید `DEBUG=True` و `DATABASE_URL=sqlite:///db.sqlite3` باشد

---

## فایل‌های مهم

- `requirements.txt` - تمام پکیج‌ها (برای production)
- `requirements.windows.txt` - پکیج‌ها برای ویندوز (بدون psycopg2 و gunicorn)
- `.env` - تنظیمات محیطی
- `db.sqlite3` - دیتابیس SQLite

---

## دستورات مفید

```bash
# فعال‌سازی virtual environment
venv_new\Scripts\activate

# غیرفعال‌سازی
deactivate

# نصب یک پکیج جدید
pip install package_name

# ذخیره پکیج‌های نصب شده
pip freeze > requirements_installed.txt

# اجرای سرور
python manage.py runserver

# اجرای مایگریشن
python manage.py migrate

# ساخت superuser
python manage.py createsuperuser
```

---

## پشتیبانی

اگر مشکلی پیش آمد:
1. مطمئن شوید virtual environment فعال است
2. مطمئن شوید Python 3.10+ دارید
3. pip را به‌روزرسانی کنید
4. پکیج‌ها را به صورت مرحله‌ای نصب کنید
5. از فایل `requirements.windows.txt` استفاده کنید
