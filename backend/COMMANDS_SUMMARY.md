# خلاصه کامندهای ایجاد داده تستی

## کامندهای اجرا شده با موفقیت

### 1. داده‌های Shared (اطلاعات مشترک)

```bash
# ایجاد تمام داده‌های تستی shared در 3 زبان (انگلیسی، فارسی، ترکی)
python manage.py create_shared_test_data
```

**داده‌های ایجاد شده:**
- ✅ Static Pages (صفحات استاتیک): About, Terms, Privacy, FAQ, Contact
- ✅ Contact Info (اطلاعات تماس): شرکت، آدرس، تلفن، ایمیل، شبکه‌های اجتماعی
- ✅ Contact Messages (پیام‌های تماس): 3 پیام نمونه با وضعیت‌های مختلف
- ✅ FAQ Categories (دسته‌بندی سوالات): Booking, Payment, Cancellation, General
- ✅ FAQs (سوالات متداول): 3 سوال نمونه
- ✅ Support FAQs (سوالات پشتیبانی): 4 سوال برای WhatsApp
- ✅ Hero Sliders (اسلایدرهای صفحه اصلی): 3 اسلایدر
- ✅ Banners (بنرها): Homepage Top, Homepage Bottom, Sidebar
- ✅ Site Settings (تنظیمات سایت): تنظیمات عمومی
- ✅ About Section (بخش درباره ما): با آمار و ویژگی‌ها
  - 4 آمار: 10000+ مشتری، 500+ تور، 15+ سال تجربه، 50+ مقصد
  - 3 ویژگی: راهنمایان متخصص، بهترین قیمت‌ها، پشتیبانی 24/7
- ✅ CTA Section (بخش فراخوان): با دکمه‌ها و ویژگی‌ها
  - 2 دکمه: Browse Tours, Contact Us
  - 3 ویژگی: تضمین بهترین قیمت، لغو رایگان، پشتیبانی 24/7
- ✅ Footer (فوتر): با لینک‌ها
  - 6 لینک: About, Tours, Contact, Terms, Privacy, FAQ
- ✅ Transfer Booking Section (بخش رزرو ترانسفر)
- ✅ Navigation Menu (منوی ناوبری): Home, Tours, About, Contact
- ✅ FAQ Settings (تنظیمات FAQ)

---

### 2. داده‌های Transfers (ترانسفر)

```bash
# ایجاد مکان‌های تستی استانبول
python manage.py create_test_locations
```

**داده‌های ایجاد شده:**
- ✅ 10 مکان: فرودگاه‌ها، میدان‌ها، هتل‌ها
  - Istanbul Airport (IST)
  - Sabiha Gökçen Airport (SAW)
  - Taksim Square
  - Sultanahmet (Blue Mosque)
  - Besiktas
  - Kadikoy
  - Grand Bazaar
  - Galata Tower
  - Hilton Istanbul Bosphorus
  - Four Seasons Sultanahmet

---

### 3. داده‌های Static Pages (صفحات استاتیک)

```bash
# ایجاد/به‌روزرسانی صفحات Privacy و Terms
python manage.py create_static_pages_test_data
```

**داده‌های ایجاد شده:**
- ✅ Privacy Policy (حریم خصوصی)
- ✅ Terms & Conditions (شرایط و قوانین)

---

## کامندهای موجود اما نیاز به رفع مشکل دارند

### Tours (تورها)

```bash
# این کامندها خطا می‌دهند به دلیل مشکل در ترجمه‌ها
python manage.py create_simple_test_tour  # ❌ خطا: FieldError
python manage.py create_complete_tour     # نیاز به بررسی
python manage.py create_all_istanbul_tours  # نیاز به بررسی
```

**مشکل:** فیلدهای ترجمه (name_en, name_fa, name_tr) به درستی تعریف نشده‌اند.

**راه‌حل موقت:** باید از Django Admin برای ایجاد تورها استفاده شود.

---

### Events (رویدادها)

```bash
# کامندهای موجود برای ایجاد رویدادها
python manage.py create_simple_event
python manage.py create_complete_event
python manage.py create_test_event_full
```

**وضعیت:** نیاز به تست دارند.

---

### Car Rentals (اجاره خودرو)

```bash
# کامندهای موجود برای ایجاد خودروها
python manage.py create_sample_car_rentals
python manage.py create_complete_test_car
python manage.py create_hourly_rental_cars
```

**وضعیت:** نیاز به تست دارند.

---

## نحوه استفاده

### 1. فعال‌سازی Virtual Environment

```bash
# ویندوز
venv_new\Scripts\activate

# لینوکس/مک
source venv_new/bin/activate
```

### 2. اجرای کامندها

```bash
# رفتن به پوشه backend
cd backend

# اجرای کامند
python manage.py <command_name>

# مثال
python manage.py create_shared_test_data
```

### 3. بررسی داده‌ها

```bash
# ورود به Django Admin
# آدرس: http://127.0.0.1:8000/admin/
# یوزرنیم/پسورد: باید superuser ایجاد کنید

# ایجاد superuser
python manage.py createsuperuser
```

---

## API Endpoints برای تست

### Shared Data

```
GET /api/v1/shared/pages/                    # لیست صفحات
GET /api/v1/shared/pages/about/              # صفحه درباره ما
GET /api/v1/shared/contact-info/             # اطلاعات تماس
GET /api/v1/shared/faqs/                     # سوالات متداول
GET /api/v1/shared/hero-sliders/             # اسلایدرها
GET /api/v1/shared/banners/                  # بنرها
GET /api/v1/shared/about-section/            # بخش درباره ما
GET /api/v1/shared/cta-section/              # بخش CTA
GET /api/v1/shared/footer/                   # فوتر
GET /api/v1/shared/navigation-menu/          # منوی ناوبری
```

### Transfers

```
GET /api/v1/transfers/locations/             # لیست مکان‌ها
GET /api/v1/transfers/routes/                # لیست مسیرها
```

---

## نکات مهم

1. **زبان‌ها:** تمام داده‌های shared در 3 زبان ایجاد شده‌اند:
   - `en` - English (انگلیسی)
   - `fa` - Persian (فارسی)
   - `tr` - Turkish (ترکی)

2. **تغییر زبان در API:** از header یا query parameter استفاده کنید:
   ```
   GET /api/v1/shared/pages/?language=fa
   # یا
   Header: Accept-Language: fa
   ```

3. **ویرایش داده‌ها:** از Django Admin استفاده کنید:
   ```
   http://127.0.0.1:8000/admin/
   ```

4. **حذف داده‌های تستی:** 
   ```bash
   # حذف دیتابیس و ایجاد مجدد
   rm db.sqlite3
   python manage.py migrate
   python manage.py create_shared_test_data
   ```

---

## کامندهای مفید دیگر

```bash
# مشاهده لیست تمام کامندها
python manage.py help

# مشاهده کامندهای یک اپ خاص
python manage.py help | findstr shared
python manage.py help | findstr tours
python manage.py help | findstr transfers

# اجرای migrations
python manage.py migrate

# ایجاد superuser
python manage.py createsuperuser

# جمع‌آوری فایل‌های static
python manage.py collectstatic

# اجرای سرور
python manage.py runserver
```

---

## خلاصه وضعیت

| اپ | کامند | وضعیت | توضیحات |
|---|---|---|---|
| shared | create_shared_test_data | ✅ موفق | تمام داده‌های shared در 3 زبان |
| shared | create_static_pages_test_data | ✅ موفق | صفحات Privacy و Terms |
| shared | create_sample_contact_info | ✅ موفق | اطلاعات تماس |
| shared | create_sample_support_faqs | ✅ موفق | سوالات پشتیبانی |
| transfers | create_test_locations | ✅ موفق | 10 مکان استانبول |
| transfers | create_istanbul_locations | ⚠️ خطا | مشکل duplicate slug |
| tours | create_simple_test_tour | ❌ خطا | مشکل ترجمه‌ها |
| peykan | create_test_data | ❌ خطا | مشکل import |

---

## پیشنهادات

1. **برای ایجاد تورها:** از Django Admin استفاده کنید تا مشکل ترجمه‌ها حل شود
2. **برای تست API:** از Postman یا curl استفاده کنید
3. **برای مشاهده داده‌ها:** از Django Admin استفاده کنید
4. **برای رفع مشکلات:** لاگ‌های Django را بررسی کنید

---

## تاریخ ایجاد

تاریخ: 16 نوامبر 2025
نسخه Django: 5.2.8
محیط: Development (SQLite)
