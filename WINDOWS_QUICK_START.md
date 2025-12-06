# 🚀 راهنمای سریع اجرای پروژه در ویندوز

## پیش‌نیازها

قبل از شروع، این موارد را نصب کنید:

### 1. Python 3.10 یا بالاتر
- دانلود: https://www.python.org/downloads/
- ⚠️ حتماً گزینه "Add Python to PATH" را فعال کنید

### 2. Node.js 18 یا بالاتر
- دانلود: https://nodejs.org/
- نسخه LTS را انتخاب کنید

### 3. Git (اختیاری)
- دانلود: https://git-scm.com/download/win

---

## روش 1️⃣: اجرای خودکار (پیشنهادی) ⚡

فقط یک دستور:

```cmd
run-local-windows.bat
```

این اسکریپت:
- ✅ Python و Node.js را چک می‌کند
- ✅ Virtual environment می‌سازد
- ✅ تمام پکیج‌ها را نصب می‌کند
- ✅ فایل‌های .env را می‌سازد
- ✅ Database را راه‌اندازی می‌کند
- ✅ Backend و Frontend را اجرا می‌کند

---

## روش 2️⃣: اجرای دستی (گام به گام) 📝

### Backend (Django)

```cmd
cd backend

REM ایجاد virtual environment
python -m venv venv

REM فعال‌سازی
venv\Scripts\activate

REM نصب پکیج‌ها
pip install -r requirements.txt

REM ایجاد .env
copy env.development .env

REM اجرای migrations
python manage.py migrate

REM اجرای سرور
python manage.py runserver
```

### Frontend (Next.js)

پنجره CMD جدید باز کنید:

```cmd
cd frontend

REM نصب پکیج‌ها
npm install

REM ایجاد .env.local
echo NODE_ENV=development > .env.local
echo NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1 >> .env.local
echo NEXT_PUBLIC_SITE_URL=http://localhost:3000 >> .env.local
echo NEXT_TELEMETRY_DISABLED=1 >> .env.local

REM اجرای سرور
npm run dev
```

---

## 🌐 دسترسی به پروژه

بعد از اجرا، این آدرس‌ها در دسترس هستند:

| سرویس | آدرس | توضیحات |
|-------|------|---------|
| **Frontend** | http://localhost:3000 | صفحه اصلی سایت |
| **Backend API** | http://localhost:8000/api/v1 | REST API |
| **Admin Panel** | http://localhost:8000/admin | پنل مدیریت Django |
| **API Docs** | http://localhost:8000/api/schema/swagger-ui/ | مستندات API |

---

## 👤 ایجاد کاربر ادمین

برای دسترسی به Admin Panel:

```cmd
cd backend
venv\Scripts\activate
python manage.py createsuperuser
```

سپس اطلاعات را وارد کنید:
- Username: admin
- Email: admin@example.com
- Password: (رمز دلخواه)

---

## 🛑 توقف سرورها

در هر پنجره CMD:
```
Ctrl + C
```

---

## 🔧 مشکلات رایج و راه‌حل

### ❌ خطا: Python not found
**راه‌حل:** Python را نصب کنید و به PATH اضافه کنید

### ❌ خطا: Node not found
**راه‌حل:** Node.js را نصب کنید

### ❌ خطا: psycopg2 installation failed
**راه‌حل:** نگران نباشید! پروژه از SQLite استفاده می‌کند و نیازی به PostgreSQL ندارد

### ❌ خطا: Port 8000 already in use
**راه‌حل:** 
```cmd
netstat -ano | findstr :8000
taskkill /PID <شماره_پروسه> /F
```

### ❌ خطا: Port 3000 already in use
**راه‌حل:**
```cmd
netstat -ano | findstr :3000
taskkill /PID <شماره_پروسه> /F
```

### ❌ خطا: CORS error در مرورگر
**راه‌حل:** مطمئن شوید Backend روی پورت 8000 در حال اجراست

### ❌ خطا: Module not found
**راه‌حل:** Virtual environment را فعال کنید:
```cmd
cd backend
venv\Scripts\activate
```

---

## 📊 ساختار پروژه

```
plusistanbul/
├── backend/              # Django Backend
│   ├── venv/            # Virtual Environment
│   ├── manage.py        # Django Management
│   ├── requirements.txt # Python Dependencies
│   └── .env            # Environment Variables
│
├── frontend/            # Next.js Frontend
│   ├── node_modules/   # Node Dependencies
│   ├── package.json    # NPM Config
│   └── .env.local      # Environment Variables
│
└── run-local-windows.bat  # اسکریپت راه‌اندازی خودکار
```

---

## 🎯 مراحل بعدی

### 1. ایجاد داده‌های تستی

```cmd
cd backend
venv\Scripts\activate
python manage.py create_all_test_data
```

### 2. مشاهده API Documentation

باز کنید: http://localhost:8000/api/schema/swagger-ui/

### 3. تست Frontend

باز کنید: http://localhost:3000

---

## 📚 مستندات بیشتر

- [README.md](README.md) - مستندات کامل پروژه
- [راهنمای راه‌اندازی لوکال](docs/setup/راهنمای_راه_اندازی_لوکال.md) - راهنمای تفصیلی
- [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) - فهرست کامل مستندات

---

## 💡 نکات مهم

1. **Virtual Environment:** همیشه قبل از کار با Backend، virtual environment را فعال کنید
2. **دو پنجره CMD:** Backend و Frontend باید همزمان اجرا شوند
3. **SQLite:** پروژه از SQLite استفاده می‌کند، نیازی به نصب PostgreSQL نیست
4. **Hot Reload:** تغییرات کد به صورت خودکار اعمال می‌شوند
5. **CORS:** Backend برای localhost:3000 تنظیم شده است

---

## 🆘 کمک بیشتر

اگر مشکلی داشتید:

1. لاگ‌های خطا را بررسی کنید
2. مستندات را مطالعه کنید
3. با تیم توسعه تماس بگیرید

---

## ✅ چک‌لیست راه‌اندازی

- [ ] Python 3.10+ نصب شده
- [ ] Node.js 18+ نصب شده
- [ ] Virtual environment ایجاد شده
- [ ] پکیج‌های Python نصب شده
- [ ] پکیج‌های Node.js نصب شده
- [ ] فایل .env در backend ایجاد شده
- [ ] فایل .env.local در frontend ایجاد شده
- [ ] Migrations اجرا شده
- [ ] Backend روی پورت 8000 اجرا شده
- [ ] Frontend روی پورت 3000 اجرا شده
- [ ] کاربر ادمین ایجاد شده
- [ ] دسترسی به Admin Panel تست شده

---

**🎉 موفق باشید!**
