# خلاصه کامندهای Shared - داده‌های 3 زبانه

## 🎯 دستور اصلی (همه چیز را ایجاد می‌کند)

```bash
python manage.py setup_all_shared_data
```

این دستور **تمام** داده‌های shared را در 3 زبان ایجاد می‌کند.

---

## 📦 کامندهای جداگانه

### 1. داده‌های اصلی Shared

```bash
python manage.py create_shared_test_data
```

**ایجاد می‌کند:**
- ✅ Static Pages (5 صفحه)
- ✅ Contact Info
- ✅ Contact Messages (3 پیام)
- ✅ FAQ Categories (4 دسته)
- ✅ FAQs (3 سوال)
- ✅ Support FAQs (4 سوال)
- ✅ Hero Sliders (3 اسلایدر)
- ✅ Banners (3 بنر)
- ✅ Site Settings
- ✅ About Section (با آمار و ویژگی‌ها)
- ✅ CTA Section (با دکمه‌ها و ویژگی‌ها)
- ✅ Footer (اطلاعات پایه)
- ✅ Transfer Booking Section
- ✅ FAQ Settings

### 2. Navigation و Footer Links

```bash
python manage.py create_complete_shared_data
```

**ایجاد می‌کند:**
- ✅ Navigation Menu (8 آیتم)
- ✅ Footer Links (12 لینک)
- ✅ Footer Information (به‌روزرسانی کامل)

---

## 📊 جدول کامل داده‌های ایجاد شده

| نوع داده | تعداد | زبان‌ها | توضیحات |
|---------|-------|---------|---------|
| Static Pages | 5 | 3 | About, Terms, Privacy, FAQ, Contact |
| Contact Info | 1 | - | اطلاعات تماس و شبکه‌های اجتماعی |
| Contact Messages | 3 | - | پیام‌های نمونه |
| FAQ Categories | 4 | 3 | Booking, Payment, Cancellation, General |
| FAQs | 3 | 3 | سوالات متداول |
| Support FAQs | 4 | - | سوالات WhatsApp |
| Hero Sliders | 3 | 3 | اسلایدرهای صفحه اصلی |
| Banners | 3 | 3 | Homepage Top, Bottom, Sidebar |
| Site Settings | 1 | - | تنظیمات عمومی سایت |
| About Section | 1 | 3 | بخش درباره ما |
| About Statistics | 4 | 3 | آمارهای درباره ما |
| About Features | 3 | 3 | ویژگی‌های درباره ما |
| CTA Section | 1 | 3 | بخش فراخوان |
| CTA Buttons | 2 | 3 | دکمه‌های CTA |
| CTA Features | 3 | 3 | ویژگی‌های CTA |
| Footer | 1 | 3 | اطلاعات فوتر |
| Footer Links | 12 | 3 | لینک‌های فوتر |
| Transfer Section | 1 | 3 | بخش رزرو ترانسفر |
| Navigation Menu | 8 | 3 | منوی ناوبری |
| FAQ Settings | 1 | 3 | تنظیمات FAQ |

**جمع کل:** بیش از 60 آیتم داده در 3 زبان (انگلیسی، فارسی، ترکی)

---

## 🧭 Navigation Menu (8 آیتم)

| # | URL | Label (EN) | Label (FA) | Label (TR) | Icon |
|---|-----|------------|------------|------------|------|
| 1 | / | Home | خانه | Ana Sayfa | fas fa-home |
| 2 | /tours | Tours | تورها | Turlar | fas fa-map-marked-alt |
| 3 | /events | Events | رویدادها | Etkinlikler | fas fa-calendar-alt |
| 4 | /transfers | Transfers | ترانسفر | Transferler | fas fa-car |
| 5 | /car-rentals | Car Rentals | اجاره خودرو | Araç Kiralama | fas fa-car-side |
| 6 | /about | About Us | درباره ما | Hakkımızda | fas fa-info-circle |
| 7 | /contact | Contact | تماس با ما | İletişim | fas fa-envelope |
| 8 | /faq | FAQ | سوالات متداول | SSS | fas fa-question-circle |

---

## 🔗 Footer Links (12 لینک)

| # | Slug | URL | Label (EN) | Label (FA) | Label (TR) |
|---|------|-----|------------|------------|------------|
| 1 | footer-home | / | Home | خانه | Ana Sayfa |
| 2 | footer-tours | /tours | Tours | تورها | Turlar |
| 3 | footer-events | /events | Events | رویدادها | Etkinlikler |
| 4 | footer-transfers | /transfers | Transfers | ترانسفر | Transferler |
| 5 | footer-car-rentals | /car-rentals | Car Rentals | اجاره خودرو | Araç Kiralama |
| 6 | footer-about | /about | About Us | درباره ما | Hakkımızda |
| 7 | footer-contact | /contact | Contact | تماس با ما | İletişim |
| 8 | footer-faq | /faq | FAQ | سوالات متداول | SSS |
| 9 | footer-terms | /terms | Terms & Conditions | شرایط و قوانین | Şartlar ve Koşullar |
| 10 | footer-privacy | /privacy | Privacy Policy | حریم خصوصی | Gizlilik Politikası |
| 11 | footer-blog | /blog | Blog | بلاگ | Blog |
| 12 | footer-careers | /careers | Careers | فرصت‌های شغلی | Kariyer |

---

## 🌐 API Endpoints

```bash
# Navigation Menu
GET /api/v1/shared/navigation-menu/
GET /api/v1/shared/navigation-menu/?language=en
GET /api/v1/shared/navigation-menu/?language=fa
GET /api/v1/shared/navigation-menu/?language=tr

# Footer
GET /api/v1/shared/footer/
GET /api/v1/shared/footer/?language=fa

# Footer Links
GET /api/v1/shared/footer-links/
GET /api/v1/shared/footer-links/?language=fa

# Static Pages
GET /api/v1/shared/pages/
GET /api/v1/shared/pages/about/?language=fa

# Hero Sliders
GET /api/v1/shared/hero-sliders/
GET /api/v1/shared/hero-sliders/?language=fa

# FAQs
GET /api/v1/shared/faqs/
GET /api/v1/shared/faqs/?language=fa

# Contact Info
GET /api/v1/shared/contact-info/
```

---

## 🚀 نحوه استفاده

### گام 1: فعال‌سازی Virtual Environment

```bash
# ویندوز
venv_new\Scripts\activate
```

### گام 2: رفتن به پوشه Backend

```bash
cd backend
```

### گام 3: اجرای کامند

```bash
# همه چیز (پیشنهادی)
python manage.py setup_all_shared_data

# یا جداگانه
python manage.py create_shared_test_data
python manage.py create_complete_shared_data
```

### گام 4: تست API

```bash
# تست Navigation Menu
curl http://127.0.0.1:8000/api/v1/shared/navigation-menu/?language=fa

# تست Footer
curl http://127.0.0.1:8000/api/v1/shared/footer/?language=fa
```

---

## 🎨 Django Admin

```
http://127.0.0.1:8000/admin/shared/
```

**بخش‌های قابل مشاهده:**
- Static Pages
- Contact Info
- Contact Messages
- FAQ Categories
- FAQs
- Support FAQs
- Hero Sliders
- Banners
- Site Settings
- About Section
- About Statistics
- About Features
- CTA Section
- CTA Buttons
- CTA Features
- Footer
- Footer Links
- Transfer Booking Section
- Navigation Menu Items
- FAQ Settings

---

## 🔄 حذف و ایجاد مجدد

```bash
# حذف دیتابیس
rm db.sqlite3

# اجرای migrations
python manage.py migrate

# ایجاد superuser
python manage.py createsuperuser

# ایجاد تمام داده‌ها
python manage.py setup_all_shared_data
```

---

## ✅ چک‌لیست نهایی

- [ ] Virtual environment فعال است
- [ ] Migrations اجرا شده‌اند
- [ ] Superuser ایجاد شده است
- [ ] دستور setup_all_shared_data اجرا شده است
- [ ] Navigation Menu با 8 آیتم ایجاد شده
- [ ] Footer Links با 12 لینک ایجاد شده
- [ ] تمام داده‌ها در 3 زبان موجود هستند
- [ ] API endpoints کار می‌کنند
- [ ] Django Admin قابل دسترسی است

---

## 📝 نکات مهم

1. **زبان پیش‌فرض:** فارسی (fa)
2. **تغییر زبان:** از query parameter `?language=en` استفاده کنید
3. **ویرایش:** از Django Admin استفاده کنید
4. **Slug یونیک:** هر Footer Link یک slug یونیک دارد
5. **آیکون‌ها:** از Font Awesome استفاده می‌شود

---

**تاریخ:** 16 نوامبر 2025  
**نسخه Django:** 5.2.8  
**محیط:** Development (SQLite)
