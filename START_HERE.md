# 🎯 از اینجا شروع کنید!

## برای کاربران فارسی‌زبان 🇮🇷

### گام 1: باز کردن فایل راهنما
📄 **[راهنمای_اجرا_ویندوز.txt](./راهنمای_اجرا_ویندوز.txt)** را باز کنید

### گام 2: اجرای پروژه
دابل کلیک روی:
```
run-local-windows.bat
```

### گام 3: دسترسی به سایت
بعد از اجرا، این آدرس‌ها را باز کنید:
- 🌐 صفحه اصلی: http://localhost:3000
- 🔐 پنل ادمین: http://localhost:8000/admin

---

## For English Users 🇬🇧

### Step 1: Read the Guide
📄 Open **[WINDOWS_QUICK_START.md](./WINDOWS_QUICK_START.md)**

### Step 2: Run the Project
Double-click on:
```
run-local-windows.bat
```

### Step 3: Access the Site
After running, open these URLs:
- 🌐 Homepage: http://localhost:3000
- 🔐 Admin Panel: http://localhost:8000/admin

---

## 📁 فایل‌های مهم / Important Files

### اسکریپت‌های اجرا / Run Scripts
| فایل | کاربرد | Usage |
|------|--------|-------|
| `run-local-windows.bat` | نصب و اجرای اولیه | First-time setup & run |
| `start-servers.bat` | اجرای سریع | Quick start |
| `stop-servers.bat` | توقف سرورها | Stop servers |

### راهنماها / Guides
| فایل | زبان | Language |
|------|------|----------|
| `راهنمای_اجرا_ویندوز.txt` | فارسی | Persian |
| `شروع_سریع_ویندوز.md` | فارسی | Persian |
| `WINDOWS_QUICK_START.md` | انگلیسی | English |
| `README.md` | انگلیسی | English |

---

## 🚀 دستورات سریع / Quick Commands

### اولین بار / First Time
```cmd
run-local-windows.bat
```

### دفعات بعدی / Next Times
```cmd
start-servers.bat
```

### توقف / Stop
```cmd
stop-servers.bat
```

---

## 📍 لینک‌ها / Links

| سرویس / Service | آدرس / URL |
|----------------|-----------|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000/api/v1 |
| Admin Panel | http://localhost:8000/admin |
| API Docs | http://localhost:8000/api/schema/swagger-ui/ |

---

## 💡 نکته مهم / Important Note

**فارسی:** پس از اجرای پروژه، حتماً یک کاربر ادمین بسازید:
```cmd
cd backend
venv\Scripts\activate
python manage.py createsuperuser
```

**English:** After running the project, create an admin user:
```cmd
cd backend
venv\Scripts\activate
python manage.py createsuperuser
```

---

## 🆘 کمک / Help

**مشکل دارید؟ / Having issues?**

1. فایل `راهنمای_اجرا_ویندوز.txt` را بخوانید / Read `WINDOWS_QUICK_START.md`
2. بخش "رفع مشکلات" را ببینید / Check "Troubleshooting" section
3. `stop-servers.bat` را اجرا کنید و دوباره تلاش کنید / Run `stop-servers.bat` and try again

---

## ✅ چک‌لیست / Checklist

- [ ] Python نصب شده / Python installed
- [ ] Node.js نصب شده / Node.js installed
- [ ] `run-local-windows.bat` اجرا شده / Ran `run-local-windows.bat`
- [ ] Backend اجراست / Backend running
- [ ] Frontend اجراست / Frontend running
- [ ] کاربر ادمین ساخته شده / Admin user created
- [ ] دسترسی به سایت تست شده / Site access tested

---

**🎉 موفق باشید! / Good Luck!**
