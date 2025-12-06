# تحلیل کامل مدل‌های Shared - وضعیت چندزبانگی

## 📊 جدول کامل مدل‌ها

| # | مدل | Base Class | چندزبانه | نیاز به محتوای چندزبانه | وضعیت | اولویت |
|---|-----|-----------|---------|------------------------|-------|--------|
| 1 | StaticPage | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 2 | ContactInfo | BaseModel | ❌ | ⚠️ شاید | 🔍 نیاز به بررسی | متوسط |
| 3 | ContactMessage | BaseModel | ❌ | ❌ خیر (پیام کاربر) | ✅ OK | - |
| 4 | FAQCategory | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 5 | FAQ | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK (تازه تبدیل شد) | - |
| 6 | SupportFAQ | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK (تازه تبدیل شد) | - |
| 7 | HeroSlider | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 8 | Banner | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 9 | SiteSettings | BaseModel | ❌ | ✅ بله | ❌ نیاز به تبدیل | **بالا** |
| 10 | ImageOptimization | BaseModel | ❌ | ❌ خیر (تکنیکال) | ✅ OK | - |
| 11 | AboutSection | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 12 | AboutStatistic | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 13 | AboutFeature | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 14 | CTASection | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 15 | CTAButton | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 16 | CTAFeature | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 17 | Footer | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 18 | FooterLink | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 19 | TransferBookingSection | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 20 | NavigationMenu | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 21 | FAQSettings | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |
| 22 | CatalogFile | BaseTranslatableModel | ✅ | ✅ بله | ✅ OK | - |

---

## 🔍 تحلیل دقیق مدل‌های نیازمند بررسی

### 1. ❌ SiteSettings (اولویت بالا)

**وضعیت فعلی:** BaseModel (غیر قابل ترجمه)

**فیلدهای موجود که نیاز به ترجمه دارند:**


```python
# فیلدهایی که باید translatable شوند:
- site_name (نام سایت)
- site_description (توضیحات سایت)
- default_hero_title (عنوان پیش‌فرض هیرو)
- default_hero_subtitle (زیرعنوان پیش‌فرض هیرو)
- default_hero_description (توضیحات پیش‌فرض هیرو)
- default_hero_button_text (متن دکمه پیش‌فرض هیرو)
- maintenance_message (پیام حالت تعمیر و نگهداری)
- default_meta_title (عنوان متا پیش‌فرض)
- default_meta_description (توضیحات متا پیش‌فرض)

# فیلدهایی که نباید translatable شوند:
- default_language (زبان پیش‌فرض)
- default_phone (تلفن پیش‌فرض)
- default_email (ایمیل پیش‌فرض)
- default_hero_button_url (URL دکمه)
- maintenance_mode (حالت تعمیر)
- تصاویر (images)
```

**توصیه:** ✅ باید تبدیل شود - این فیلدها در UI نمایش داده می‌شوند

---

### 2. ⚠️ ContactInfo (اولویت متوسط)

**وضعیت فعلی:** BaseModel (غیر قابل ترجمه)

**فیلدهایی که ممکن است نیاز به ترجمه داشته باشند:**

```python
# فیلدهایی که شاید باید translatable شوند:
- company_name (نام شرکت) - معمولاً یکسان است
- address (آدرس) - ممکن است در زبان‌های مختلف متفاوت باشد
- working_hours (ساعات کاری) - ممکن است نیاز به ترجمه داشته باشد
- working_days (روزهای کاری) - ممکن است نیاز به ترجمه داشته باشد

# فیلدهایی که نباید translatable شوند:
- phone_primary, phone_secondary (تلفن‌ها)
- email_general, email_support, email_sales (ایمیل‌ها)
- latitude, longitude (مختصات جغرافیایی)
- instagram_url, telegram_url, whatsapp_number, etc. (شبکه‌های اجتماعی)
```

**توصیه:** ⚠️ اختیاری - بستگی به نیاز پروژه دارد
- اگر آدرس در زبان‌های مختلف متفاوت است → تبدیل شود
- اگر فقط یک آدرس دارید → نیازی نیست

---

### 3. ✅ ContactMessage (نیازی نیست)

**وضعیت فعلی:** BaseModel

**دلیل:** این مدل برای ذخیره پیام‌های کاربران است و نباید translatable باشد.

---

### 4. ✅ ImageOptimization (نیازی نیست)

**وضعیت فعلی:** BaseModel

**دلیل:** این مدل تکنیکال است و برای بهینه‌سازی تصاویر استفاده می‌شود.

---

## 📋 خلاصه نتیجه‌گیری

### ✅ مدل‌های OK (18 مدل):
1. StaticPage ✅
2. FAQCategory ✅
3. FAQ ✅ (تازه تبدیل شد)
4. SupportFAQ ✅ (تازه تبدیل شد)
5. HeroSlider ✅
6. Banner ✅
7. AboutSection ✅
8. AboutStatistic ✅
9. AboutFeature ✅
10. CTASection ✅
11. CTAButton ✅
12. CTAFeature ✅
13. Footer ✅
14. FooterLink ✅
15. TransferBookingSection ✅
16. NavigationMenu ✅
17. FAQSettings ✅
18. CatalogFile ✅

### ❌ نیاز به تبدیل (1 مدل):
1. **SiteSettings** - اولویت بالا 🔴

### ⚠️ نیاز به بررسی (1 مدل):
1. **ContactInfo** - اولویت متوسط 🟡

### ✅ نیازی نیست (2 مدل):
1. ContactMessage - پیام کاربر
2. ImageOptimization - تکنیکال

---

## 🎯 توصیه نهایی

### اولویت 1 (بالا): SiteSettings

**چرا مهم است:**
- فیلدهای زیادی دارد که در UI نمایش داده می‌شوند
- عنوان و توضیحات سایت باید به 3 زبان باشد
- پیام‌های پیش‌فرض هیرو باید چندزبانه باشد
- پیام maintenance باید به زبان کاربر نمایش داده شود

**تخمین زمان:** 2-3 ساعت
- تبدیل مدل
- ایجاد migrations
- به‌روزرسانی Admin
- به‌روزرسانی Management Commands
- تست

### اولویت 2 (متوسط): ContactInfo

**چرا اختیاری است:**
- بیشتر فیلدها (تلفن، ایمیل، شبکه‌های اجتماعی) نیاز به ترجمه ندارند
- فقط آدرس و ساعات کاری ممکن است نیاز به ترجمه داشته باشند
- می‌توان بعداً انجام داد

**تخمین زمان:** 1-2 ساعت

---

## 📊 آمار نهایی

- **جمع کل مدل‌ها:** 22
- **چندزبانه (OK):** 18 (82%)
- **نیاز به تبدیل:** 1 (4.5%)
- **نیاز به بررسی:** 1 (4.5%)
- **نیازی نیست:** 2 (9%)

**نتیجه:** 82% مدل‌های shared قبلاً چندزبانه شده‌اند! ✅

---

## 🚀 مراحل پیشنهادی

### مرحله 1: تبدیل SiteSettings (اولویت بالا)

```bash
# 1. تبدیل مدل به BaseTranslatableModel
# 2. ایجاد migrations
# 3. به‌روزرسانی Admin
# 4. به‌روزرسانی Management Commands
# 5. تست
```

### مرحله 2: بررسی ContactInfo (اختیاری)

```bash
# بررسی با تیم:
# - آیا آدرس در زبان‌های مختلف متفاوت است؟
# - آیا ساعات کاری نیاز به ترجمه دارد؟
# اگر بله → تبدیل شود
# اگر خیر → همین‌طور بماند
```

---

**تاریخ تحلیل:** 16 نوامبر 2025  
**وضعیت:** ✅ تحلیل کامل شد
