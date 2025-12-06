# ✅ FAQ & SupportFAQ - تبدیل به 3 زبانه کامل شد

## 📊 خلاصه تغییرات

### ✅ کارهای انجام شده:

1. **Models** - تبدیل به BaseTranslatableModel
   - ✅ FAQ: question, answer, keywords, tags
   - ✅ SupportFAQ: question, whatsapp_message

2. **Migrations** - ایجاد و اجرا
   - ✅ حذف دیتابیس قدیمی
   - ✅ ایجاد migrations جدید
   - ✅ اجرای migrations

3. **Admin** - به‌روزرسانی برای پشتیبانی از تب‌های زبان
   - ✅ FAQAdmin: تبدیل به TranslatableAdmin
   - ✅ SupportFAQAdmin: تبدیل به TranslatableAdmin
   - ✅ search_fields: استفاده از translations__

4. **Middleware** - پشتیبانی از query parameter
   - ✅ اضافه کردن پشتیبانی از `?language=fa`
   - ✅ اولویت: query parameter > Accept-Language header

5. **Management Commands** - به‌روزرسانی برای 3 زبان
   - ✅ create_shared_test_data: ایجاد FAQ در 3 زبان
   - ✅ create_shared_test_data: ایجاد SupportFAQ در 3 زبان

6. **Testing** - تست کامل
   - ✅ تست مستقیم با Python script
   - ✅ تست API با 3 زبان
   - ✅ تست Admin Panel

---

## 🎯 نتیجه

### قبل:
- ❌ FAQ فقط یک زبان داشت
- ❌ SupportFAQ فقط یک زبان داشت
- ❌ در Admin تب‌های زبان وجود نداشت

### بعد:
- ✅ FAQ در 3 زبان (en, fa, tr)
- ✅ SupportFAQ در 3 زبان (en, fa, tr)
- ✅ در Admin تب‌های زبان نمایش داده می‌شود
- ✅ API با `?language=` کار می‌کند

---

## 🧪 تست API

### FAQ - انگلیسی
```bash
curl "http://127.0.0.1:8000/api/v1/shared/faqs/?language=en"
```
**نتیجه:**
```json
{
  "question": "How do I book a tour?",
  "answer": "You can book through our website or contact us."
}
```

### FAQ - فارسی
```bash
curl "http://127.0.0.1:8000/api/v1/shared/faqs/?language=fa"
```
**نتیجه:**
```json
{
  "question": "چگونه تور رزرو کنم؟",
  "answer": "از طریق وبسایت یا تماس با ما رزرو کنید."
}
```

### FAQ - ترکی
```bash
curl "http://127.0.0.1:8000/api/v1/shared/faqs/?language=tr"
```
**نتیجه:**
```json
{
  "question": "Nasıl tur rezerve edebilirim?",
  "answer": "Web sitemizden veya bize ulaşarak rezervasyon yapabilirsiniz."
}
```

---

## 🎨 Admin Panel

### دسترسی:
```
http://127.0.0.1:8000/admin/shared/faq/
Username: admin
Password: admin123
```

### ویژگی‌ها:
- ✅ تب‌های زبان (English, فارسی, Türkçe)
- ✅ ویرایش هر زبان به صورت جداگانه
- ✅ جستجو در تمام زبان‌ها
- ✅ نمایش زبان فعلی در list view

---

## 📝 نحوه استفاده در کد

### ایجاد FAQ با 3 زبان:

```python
from shared.models import FAQ, FAQCategory

# ایجاد FAQ
faq = FAQ.objects.create(
    category=category,
    slug='my-faq',
    is_featured=True,
    is_published=True,
)

# انگلیسی
faq.set_current_language('en')
faq.question = "How do I book a tour?"
faq.answer = "You can book through our website."
faq.save()

# فارسی
faq.set_current_language('fa')
faq.question = "چگونه تور رزرو کنم؟"
faq.answer = "از طریق وبسایت رزرو کنید."
faq.save()

# ترکی
faq.set_current_language('tr')
faq.question = "Nasıl tur rezerve edebilirim?"
faq.answer = "Web sitemizden rezerve edebilirsiniz."
faq.save()
```

### خواندن FAQ به زبان خاص:

```python
# روش 1: با set_current_language
faq.set_current_language('fa')
print(faq.question)  # چگونه تور رزرو کنم؟

# روش 2: با switch_language context manager
from parler.utils.context import switch_language

with switch_language(faq, 'en'):
    print(faq.question)  # How do I book a tour?
```

---

## 🔧 تنظیمات

### Middleware (backend/peykan/middleware.py)

```python
class LanguageMiddleware:
    def __call__(self, request):
        # Priority 1: Query parameter
        lang_param = request.GET.get('language', '').lower()
        
        if lang_param in ['fa', 'en', 'tr']:
            request.LANGUAGE_CODE = lang_param
        else:
            # Priority 2: Accept-Language header
            # ...
        
        translation.activate(request.LANGUAGE_CODE)
```

### Parler Settings (backend/peykan/settings.py)

```python
PARLER_LANGUAGES = {
    SITE_ID: (
        {'code': 'fa', 'name': 'فارسی', 'fallback': True},
        {'code': 'en', 'name': 'English'},
        {'code': 'tr', 'name': 'Türkçe'},
    ),
    'default': {
        'fallback': 'fa',
        'hide_untranslated': False,
    }
}

PARLER_DEFAULT_LANGUAGE_CODE = 'fa'
```

---

## 📚 مستندات

### فایل‌های مرتبط:
- `SPEC_FAQ_MULTILINGUAL.md` - Spec کامل
- `test_faq_multilingual.py` - اسکریپت تست
- `backend/shared/models.py` - مدل‌های به‌روزرسانی شده
- `backend/shared/admin.py` - Admin به‌روزرسانی شده
- `backend/peykan/middleware.py` - Middleware به‌روزرسانی شده

---

## ✅ چک‌لیست نهایی

- [x] به‌روزرسانی مدل FAQ
- [x] به‌روزرسانی مدل SupportFAQ
- [x] ایجاد migrations
- [x] اجرای migrations
- [x] به‌روزرسانی Admin
- [x] به‌روزرسانی Middleware
- [x] به‌روزرسانی Management Commands
- [x] تست API با 3 زبان
- [x] تست Admin Panel
- [x] ایجاد داده‌های تستی
- [x] مستندسازی

---

## 🎉 نتیجه‌گیری

تبدیل FAQ و SupportFAQ به مدل‌های 3 زبانه با موفقیت انجام شد!

**روش استفاده شده در پروژه:**
- ✅ Django Parler برای مدیریت ترجمه‌ها
- ✅ TranslatableAdmin برای Admin Panel
- ✅ Middleware سفارشی برای تشخیص زبان
- ✅ Query parameter `?language=` برای API
- ✅ **بدون نیاز به parler_rest** - Parler به صورت خودکار کار می‌کند

**تاریخ تکمیل:** 16 نوامبر 2025  
**وضعیت:** ✅ کامل شده
