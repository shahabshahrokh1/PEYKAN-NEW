# Navigation Menu & Footer Links - 3 زبانه

## 🚀 دستور اجرا

```bash
python manage.py create_complete_shared_data
```

یا برای ایجاد تمام داده‌های shared:

```bash
python manage.py setup_all_shared_data
```

---

## 🧭 Navigation Menu (منوی ناوبری)

### 8 آیتم منو در 3 زبان:

| # | URL | Icon | English | فارسی | Türkçe |
|---|-----|------|---------|-------|--------|
| 1 | / | fas fa-home | Home | خانه | Ana Sayfa |
| 2 | /tours | fas fa-map-marked-alt | Tours | تورها | Turlar |
| 3 | /events | fas fa-calendar-alt | Events | رویدادها | Etkinlikler |
| 4 | /transfers | fas fa-car | Transfers | ترانسفر | Transferler |
| 5 | /car-rentals | fas fa-car-side | Car Rentals | اجاره خودرو | Araç Kiralama |
| 6 | /about | fas fa-info-circle | About Us | درباره ما | Hakkımızda |
| 7 | /contact | fas fa-envelope | Contact | تماس با ما | İletişim |
| 8 | /faq | fas fa-question-circle | FAQ | سوالات متداول | SSS |

### ویژگی‌ها:
- ✅ همه آیتم‌ها فعال هستند (is_active=True)
- ✅ لینک‌های داخلی (is_external=False)
- ✅ باز شدن در همان تب (target_blank=False)
- ✅ آیکون Font Awesome برای هر آیتم
- ✅ ترتیب نمایش قابل تنظیم (order)

---

## 🦶 Footer Links (لینک‌های فوتر)

### 12 لینک فوتر در 3 زبان:

| # | Slug | URL | Type | English | فارسی | Türkçe |
|---|------|-----|------|---------|-------|--------|
| 1 | footer-home | / | internal | Home | خانه | Ana Sayfa |
| 2 | footer-tours | /tours | internal | Tours | تورها | Turlar |
| 3 | footer-events | /events | internal | Events | رویدادها | Etkinlikler |
| 4 | footer-transfers | /transfers | internal | Transfers | ترانسفر | Transferler |
| 5 | footer-car-rentals | /car-rentals | internal | Car Rentals | اجاره خودرو | Araç Kiralama |
| 6 | footer-about | /about | internal | About Us | درباره ما | Hakkımızda |
| 7 | footer-contact | /contact | internal | Contact | تماس با ما | İletişim |
| 8 | footer-faq | /faq | internal | FAQ | سوالات متداول | SSS |
| 9 | footer-terms | /terms | internal | Terms & Conditions | شرایط و قوانین | Şartlar ve Koşullar |
| 10 | footer-privacy | /privacy | internal | Privacy Policy | حریم خصوصی | Gizlilik Politikası |
| 11 | footer-blog | /blog | internal | Blog | بلاگ | Blog |
| 12 | footer-careers | /careers | internal | Careers | فرصت‌های شغلی | Kariyer |

### ویژگی‌ها:
- ✅ همه لینک‌ها فعال هستند (is_active=True)
- ✅ لینک‌های داخلی (link_type='internal')
- ✅ Slug یونیک برای هر لینک
- ✅ ترتیب نمایش قابل تنظیم (order)

---

## 🦶 Footer Information (اطلاعات فوتر)

### اطلاعات شرکت در 3 زبان:

#### English:
- **Company Name:** Peykan Tourism
- **Description:** Your trusted travel partner in Istanbul
- **Copyright:** © 2024 Peykan Tourism. All rights reserved.
- **Newsletter Title:** Subscribe to Newsletter
- **Newsletter Description:** Get exclusive deals and travel tips
- **Newsletter Placeholder:** Enter your email
- **Trusted By:** Trusted by 50K+ travelers

#### فارسی:
- **نام شرکت:** پیکان توریسم
- **توضیحات:** شریک مطمئن سفر شما در استانبول
- **کپی‌رایت:** © ۱۴۰۳ پیکان توریسم. تمامی حقوق محفوظ است.
- **عنوان خبرنامه:** عضویت در خبرنامه
- **توضیحات خبرنامه:** پیشنهادات ویژه و نکات سفر را دریافت کنید
- **Placeholder خبرنامه:** ایمیل خود را وارد کنید
- **مورد اعتماد:** مورد اعتماد بیش از ۵۰ هزار مسافر

#### Türkçe:
- **Şirket Adı:** Peykan Turizm
- **Açıklama:** İstanbul'da güvenilir seyahat ortağınız
- **Telif Hakkı:** © 2024 Peykan Turizm. Tüm hakları saklıdır.
- **Bülten Başlığı:** Bültene Abone Ol
- **Bülten Açıklaması:** Özel fırsatlar ve seyahat ipuçları alın
- **Bülten Placeholder:** E-postanızı girin
- **Güvenilir:** 50K+ gezgin tarafından güveniliyor

### اطلاعات تماس:
- **Phone:** +90 212 555 0123
- **Email:** info@peykantravelistanbul.com
- **Instagram:** https://instagram.com/peykantravel
- **Telegram:** https://t.me/peykansupport
- **WhatsApp:** +90 555 123 4567
- **Facebook:** https://facebook.com/peykantravel

---

## 🌐 API Endpoints

### Navigation Menu

```bash
# لیست تمام آیتم‌های منو
GET /api/v1/shared/navigation-menu/

# منوی انگلیسی
GET /api/v1/shared/navigation-menu/?language=en

# منوی فارسی
GET /api/v1/shared/navigation-menu/?language=fa

# منوی ترکی
GET /api/v1/shared/navigation-menu/?language=tr
```

### Footer

```bash
# اطلاعات فوتر
GET /api/v1/shared/footer/

# فوتر انگلیسی
GET /api/v1/shared/footer/?language=en

# فوتر فارسی
GET /api/v1/shared/footer/?language=fa

# فوتر ترکی
GET /api/v1/shared/footer/?language=tr
```

### Footer Links

```bash
# لیست تمام لینک‌های فوتر
GET /api/v1/shared/footer-links/

# لینک‌های فارسی
GET /api/v1/shared/footer-links/?language=fa
```

---

## 🎨 مشاهده در Django Admin

1. به آدرس زیر بروید:
   ```
   http://127.0.0.1:8000/admin/
   ```

2. بخش‌های زیر را مشاهده کنید:
   - **Shared > Navigation Menu Items** - منوی ناوبری
   - **Shared > Footer** - اطلاعات فوتر
   - **Shared > Footer Links** - لینک‌های فوتر

3. برای ویرایش ترجمه‌ها:
   - روی هر آیتم کلیک کنید
   - تب‌های زبان (English, فارسی, Türkçe) را مشاهده کنید
   - ترجمه‌ها را ویرایش کنید

---

## 🔄 به‌روزرسانی داده‌ها

### حذف و ایجاد مجدد Navigation Menu:

```bash
# از Django shell
python manage.py shell

>>> from shared.models import NavigationMenu
>>> NavigationMenu.objects.all().delete()
>>> exit()

# اجرای دستور
python manage.py create_complete_shared_data
```

### حذف و ایجاد مجدد Footer Links:

```bash
# از Django shell
python manage.py shell

>>> from shared.models import FooterLink
>>> FooterLink.objects.all().delete()
>>> exit()

# اجرای دستور
python manage.py create_complete_shared_data
```

---

## 📝 نکات مهم

1. **Slug یونیک:** هر لینک فوتر یک slug یونیک دارد (مثلاً footer-home, footer-tours)
2. **ترتیب نمایش:** از فیلد `order` برای تعیین ترتیب نمایش استفاده می‌شود
3. **فعال/غیرفعال:** از فیلد `is_active` برای فعال/غیرفعال کردن آیتم‌ها استفاده کنید
4. **لینک‌های خارجی:** می‌توانید `is_external=True` برای لینک‌های خارجی تنظیم کنید
5. **آیکون‌ها:** از Font Awesome icons استفاده می‌شود

---

## 🧪 تست

### تست Navigation Menu:

```bash
curl http://127.0.0.1:8000/api/v1/shared/navigation-menu/?language=fa
```

**خروجی مورد انتظار:**
```json
[
  {
    "id": 1,
    "label": "خانه",
    "url": "/",
    "icon": "fas fa-home",
    "order": 1,
    "is_active": true,
    "is_external": false,
    "target_blank": false
  },
  ...
]
```

### تست Footer:

```bash
curl http://127.0.0.1:8000/api/v1/shared/footer/?language=fa
```

**خروجی مورد انتظار:**
```json
{
  "company_name": "پیکان توریسم",
  "company_description": "شریک مطمئن سفر شما در استانبول",
  "copyright_text": "© ۱۴۰۳ پیکان توریسم. تمامی حقوق محفوظ است.",
  "newsletter_title": "عضویت در خبرنامه",
  ...
}
```

---

## ✅ چک‌لیست

- [ ] Navigation Menu با 8 آیتم ایجاد شده است
- [ ] Footer Links با 12 لینک ایجاد شده است
- [ ] Footer Information به‌روزرسانی شده است
- [ ] همه داده‌ها در 3 زبان موجود هستند
- [ ] API endpoints کار می‌کنند
- [ ] Django Admin قابل دسترسی است

---

**تاریخ ایجاد:** 16 نوامبر 2025  
**نسخه Django:** 5.2.8  
**محیط:** Development
