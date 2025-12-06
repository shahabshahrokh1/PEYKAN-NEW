# SPEC: تبدیل FAQ به مدل 3 زبانه

## 📋 خلاصه

تبدیل مدل `FAQ` از `BaseModel` به `BaseTranslatableModel` برای پشتیبانی از 3 زبان (انگلیسی، فارسی، ترکی) مانند سایر مدل‌های shared.

---

## 🔍 تحلیل وضعیت فعلی

### مدل‌های Shared و وضعیت چندزبانگی

| مدل | Base Class | چندزبانه | وضعیت |
|-----|-----------|---------|-------|
| StaticPage | BaseTranslatableModel | ✅ | OK |
| ContactInfo | BaseModel | ❌ | نیاز به بررسی |
| ContactMessage | BaseModel | ❌ | نیازی نیست (پیام کاربر) |
| **FAQCategory** | **BaseTranslatableModel** | **✅** | **OK** |
| **FAQ** | **BaseModel** | **❌** | **نیاز به تبدیل** |
| **SupportFAQ** | **BaseModel** | **❌** | **نیاز به تبدیل** |
| HeroSlider | BaseTranslatableModel | ✅ | OK |
| Banner | BaseTranslatableModel | ✅ | OK |
| SiteSettings | BaseModel | ❌ | نیاز به بررسی |
| AboutSection | BaseTranslatableModel | ✅ | OK |
| AboutStatistic | BaseTranslatableModel | ✅ | OK |
| AboutFeature | BaseTranslatableModel | ✅ | OK |
| CTASection | BaseTranslatableModel | ✅ | OK |
| CTAButton | BaseTranslatableModel | ✅ | OK |
| CTAFeature | BaseTranslatableModel | ✅ | OK |
| Footer | BaseTranslatableModel | ✅ | OK |
| FooterLink | BaseTranslatableModel | ✅ | OK |
| TransferBookingSection | BaseTranslatableModel | ✅ | OK |
| NavigationMenu | BaseTranslatableModel | ✅ | OK |
| FAQSettings | BaseTranslatableModel | ✅ | OK |
| CatalogFile | BaseTranslatableModel | ✅ | OK |

### مدل FAQ فعلی

```python
class FAQ(BaseModel):
    """Enhanced FAQ model with better organization and features."""
    
    # فیلدهای فعلی که باید قابل ترجمه شوند:
    question = models.CharField(max_length=500)  # ❌ باید translatable باشد
    answer = models.TextField()                   # ❌ باید translatable باشد
    keywords = models.CharField(max_length=255)   # ❌ باید translatable باشد
    tags = models.CharField(max_length=255)       # ❌ باید translatable باشد
    
    # فیلدهای غیرقابل ترجمه (مشترک):
    category = models.ForeignKey(FAQCategory)
    order = models.PositiveIntegerField(default=0)
    view_count = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
```

### مدل SupportFAQ فعلی

```python
class SupportFAQ(BaseModel):
    """Model for predefined support questions."""
    
    # فیلدهای فعلی که باید قابل ترجمه شوند:
    question = models.CharField(max_length=500)        # ❌ باید translatable باشد
    whatsapp_message = models.TextField()              # ❌ باید translatable باشد
    category_display = models.CharField(max_length=100) # ❌ باید translatable باشد
    
    # فیلدهای غیرقابل ترجمه:
    category = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
```

---

## 🎯 اهداف

1. ✅ تبدیل مدل `FAQ` به `BaseTranslatableModel`
2. ✅ تبدیل مدل `SupportFAQ` به `BaseTranslatableModel`
3. ✅ ایجاد migrations برای تبدیل داده‌های موجود
4. ✅ به‌روزرسانی Admin Panel برای نمایش تب‌های زبان
5. ✅ به‌روزرسانی Serializers برای پشتیبانی از ترجمه‌ها
6. ✅ به‌روزرسانی Views/ViewSets
7. ✅ تست API endpoints با زبان‌های مختلف
8. ✅ به‌روزرسانی کامندهای management
9. ✅ به‌روزرسانی مستندات

---

## 📐 طراحی

### 1. مدل FAQ جدید

```python
class FAQ(BaseTranslatableModel):
    """Enhanced FAQ model with multilingual support."""
    
    # Translatable fields
    translations = TranslatedFields(
        question=models.CharField(
            max_length=500, 
            verbose_name=_('Question')
        ),
        answer=models.TextField(
            verbose_name=_('Answer')
        ),
        keywords=models.CharField(
            max_length=255, 
            blank=True, 
            verbose_name=_('Search Keywords'),
            help_text=_('Keywords to help users find this FAQ')
        ),
        tags=models.CharField(
            max_length=255, 
            blank=True, 
            verbose_name=_('Tags'),
            help_text=_('Comma-separated tags for categorization')
        ),
    )
    
    # Non-translatable fields (shared across languages)
    category = models.ForeignKey(
        FAQCategory,
        on_delete=models.CASCADE,
        related_name='faqs',
        null=True,
        blank=True,
        verbose_name=_('Category')
    )
    order = models.PositiveIntegerField(
        default=0, 
        verbose_name=_('Display Order')
    )
    view_count = models.PositiveIntegerField(
        default=0, 
        verbose_name=_('View Count')
    )
    is_featured = models.BooleanField(
        default=False, 
        verbose_name=_('Is Featured')
    )
    is_published = models.BooleanField(
        default=True, 
        verbose_name=_('Is Published')
    )
    
    class Meta:
        ordering = ['category__order', 'order', '-is_featured', 'created_at']
        verbose_name = _('FAQ')
        verbose_name_plural = _('FAQs')
        db_table = 'shared_faq'
```

### 2. مدل SupportFAQ جدید

```python
class SupportFAQ(BaseTranslatableModel):
    """Model for predefined support questions with multilingual support."""
    
    # Translatable fields
    translations = TranslatedFields(
        question=models.CharField(
            max_length=500, 
            verbose_name=_('Question')
        ),
        whatsapp_message=models.TextField(
            verbose_name=_('WhatsApp Message'),
            help_text=_('Pre-filled message for WhatsApp')
        ),
        category_display=models.CharField(
            max_length=100, 
            verbose_name=_('Category Display Name')
        ),
    )
    
    # Non-translatable fields
    category = models.CharField(
        max_length=50,
        choices=[
            ('booking', _('Booking')),
            ('cancellation', _('Cancellation')),
            ('transfer', _('Transfer')),
            ('general', _('General')),
        ],
        verbose_name=_('Category')
    )
    order = models.PositiveIntegerField(
        default=0, 
        verbose_name=_('Display Order')
    )
    is_active = models.BooleanField(
        default=True, 
        verbose_name=_('Is Active')
    )
    
    class Meta:
        ordering = ['order', 'created_at']
        verbose_name = _('Support FAQ')
        verbose_name_plural = _('Support FAQs')
        db_table = 'shared_support_faq'
```

---

## 🔧 تغییرات مورد نیاز

### 1. Models (`backend/shared/models.py`)

**تغییرات:**
- تبدیل `FAQ(BaseModel)` به `FAQ(BaseTranslatableModel)`
- تبدیل `SupportFAQ(BaseModel)` به `SupportFAQ(BaseTranslatableModel)`
- انتقال فیلدهای قابل ترجمه به `TranslatedFields`

### 2. Migrations

**مراحل:**
1. ایجاد migration برای تبدیل مدل‌ها
2. Data migration برای انتقال داده‌های موجود به جداول ترجمه
3. حذف فیلدهای قدیمی

**فایل‌ها:**
- `backend/shared/migrations/XXXX_convert_faq_to_translatable.py`
- `backend/shared/migrations/XXXX_migrate_faq_data.py`
- `backend/shared/migrations/XXXX_convert_supportfaq_to_translatable.py`
- `backend/shared/migrations/XXXX_migrate_supportfaq_data.py`

### 3. Admin (`backend/shared/admin.py`)

**تغییرات:**
```python
from parler.admin import TranslatableAdmin

@admin.register(FAQ)
class FAQAdmin(TranslatableAdmin):
    list_display = ['question', 'category', 'is_featured', 'is_published', 'order']
    list_filter = ['category', 'is_featured', 'is_published']
    search_fields = ['translations__question', 'translations__answer']
    ordering = ['category__order', 'order']
    
    fieldsets = (
        (_('Content'), {
            'fields': ('question', 'answer', 'keywords', 'tags')
        }),
        (_('Organization'), {
            'fields': ('category', 'order', 'is_featured', 'is_published')
        }),
        (_('Statistics'), {
            'fields': ('view_count',),
            'classes': ('collapse',)
        }),
    )

@admin.register(SupportFAQ)
class SupportFAQAdmin(TranslatableAdmin):
    list_display = ['question', 'category', 'is_active', 'order']
    list_filter = ['category', 'is_active']
    search_fields = ['translations__question']
    ordering = ['order']
```

### 4. Serializers (`backend/shared/serializers.py`)

**تغییرات:**
```python
from parler_rest.serializers import TranslatableModelSerializer
from parler_rest.fields import TranslatedFieldsField

class FAQSerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=FAQ)
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = FAQ
        fields = [
            'id', 'slug', 'translations',
            'question', 'answer', 'keywords', 'tags',
            'category', 'category_name',
            'order', 'view_count', 'is_featured', 'is_published',
            'created_at', 'updated_at'
        ]

class SupportFAQSerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=SupportFAQ)
    
    class Meta:
        model = SupportFAQ
        fields = [
            'id', 'slug', 'translations',
            'question', 'whatsapp_message', 'category_display',
            'category', 'order', 'is_active',
            'created_at', 'updated_at'
        ]
```

### 5. Views (`backend/shared/views.py`)

**بدون تغییر** - ViewSets فعلی با مدل‌های translatable کار می‌کنند.

### 6. Management Commands

**به‌روزرسانی:**
- `create_shared_test_data.py` - استفاده از `set_current_language()` برای FAQ و SupportFAQ
- `create_sample_support_faqs.py` - به‌روزرسانی برای ترجمه‌ها

### 7. Tests

**ایجاد تست‌های جدید:**
- تست ایجاد FAQ در 3 زبان
- تست API با زبان‌های مختلف
- تست migration داده‌ها

---

## 📝 مراحل پیاده‌سازی

### مرحله 1: به‌روزرسانی Models ✅

1. باز کردن `backend/shared/models.py`
2. تبدیل `FAQ(BaseModel)` به `FAQ(BaseTranslatableModel)`
3. انتقال فیلدها به `TranslatedFields`
4. تبدیل `SupportFAQ(BaseModel)` به `SupportFAQ(BaseTranslatableModel)`

### مرحله 2: ایجاد Migrations ✅

```bash
python manage.py makemigrations shared
```

### مرحله 3: Data Migration ✅

ایجاد migration سفارشی برای انتقال داده‌های موجود:

```python
def migrate_faq_data(apps, schema_editor):
    FAQ = apps.get_model('shared', 'FAQ')
    FAQTranslation = apps.get_model('shared', 'FAQTranslation')
    
    for faq in FAQ.objects.all():
        # ایجاد ترجمه انگلیسی از داده‌های موجود
        FAQTranslation.objects.create(
            master=faq,
            language_code='en',
            question=faq.question,
            answer=faq.answer,
            keywords=faq.keywords or '',
            tags=faq.tags or ''
        )
```

### مرحله 4: اجرای Migrations ✅

```bash
python manage.py migrate shared
```

### مرحله 5: به‌روزرسانی Admin ✅

1. باز کردن `backend/shared/admin.py`
2. تبدیل به `TranslatableAdmin`
3. به‌روزرسانی `search_fields` برای استفاده از `translations__`

### مرحله 6: به‌روزرسانی Serializers ✅

1. باز کردن `backend/shared/serializers.py`
2. تبدیل به `TranslatableModelSerializer`
3. اضافه کردن `TranslatedFieldsField`

### مرحله 7: به‌روزرسانی Management Commands ✅

1. به‌روزرسانی `create_shared_test_data.py`
2. اضافه کردن ترجمه‌های فارسی و ترکی

### مرحله 8: تست ✅

```bash
# تست API
curl http://127.0.0.1:8000/api/v1/shared/faqs/?language=en
curl http://127.0.0.1:8000/api/v1/shared/faqs/?language=fa
curl http://127.0.0.1:8000/api/v1/shared/faqs/?language=tr

# تست Admin
# ورود به http://127.0.0.1:8000/admin/shared/faq/
# بررسی تب‌های زبان
```

### مرحله 9: ایجاد داده‌های تستی ✅

```bash
python manage.py create_shared_test_data
```

### مرحله 10: مستندسازی ✅

به‌روزرسانی مستندات:
- `COMMANDS_SUMMARY.md`
- `راهنمای_داده_های_تستی.md`
- `NAVIGATION_FOOTER_DATA.md`

---

## 🧪 تست‌ها

### تست 1: ایجاد FAQ در 3 زبان

```python
faq = FAQ.objects.create(
    category=category,
    order=1,
    is_featured=True,
    is_published=True
)

# English
faq.set_current_language('en')
faq.question = "How do I book a tour?"
faq.answer = "You can book through our website."
faq.save()

# Persian
faq.set_current_language('fa')
faq.question = "چگونه تور رزرو کنم؟"
faq.answer = "از طریق وبسایت ما رزرو کنید."
faq.save()

# Turkish
faq.set_current_language('tr')
faq.question = "Nasıl tur rezerve edebilirim?"
faq.answer = "Web sitemizden rezerve edebilirsiniz."
faq.save()
```

### تست 2: API با زبان‌های مختلف

```bash
# انگلیسی
GET /api/v1/shared/faqs/?language=en

# فارسی
GET /api/v1/shared/faqs/?language=fa

# ترکی
GET /api/v1/shared/faqs/?language=tr
```

### تست 3: Admin Panel

1. ورود به Admin: `http://127.0.0.1:8000/admin/shared/faq/`
2. کلیک روی یک FAQ
3. بررسی تب‌های زبان (English, فارسی, Türkçe)
4. ویرایش هر زبان
5. ذخیره و بررسی

---

## 📊 نتایج مورد انتظار

### قبل از تغییرات:
- ❌ FAQ فقط یک زبان دارد
- ❌ در Admin تب‌های زبان وجود ندارد
- ❌ API فقط یک زبان برمی‌گرداند

### بعد از تغییرات:
- ✅ FAQ در 3 زبان قابل ایجاد است
- ✅ در Admin تب‌های زبان نمایش داده می‌شود
- ✅ API با query parameter `?language=` زبان مورد نظر را برمی‌گرداند
- ✅ داده‌های موجود به زبان انگلیسی منتقل می‌شوند

---

## ⚠️ نکات مهم

1. **Backward Compatibility:** داده‌های موجود به زبان انگلیسی منتقل می‌شوند
2. **Default Language:** زبان پیش‌فرض فارسی است
3. **Fallback:** اگر ترجمه‌ای وجود نداشت، به زبان پیش‌فرض fallback می‌شود
4. **Search:** جستجو در Admin باید از `translations__question` استفاده کند
5. **Performance:** استفاده از `prefetch_related('translations')` برای بهبود performance

---

## 📚 منابع

- Django Parler Documentation: https://django-parler.readthedocs.io/
- Django Parler REST: https://github.com/django-parler/django-parler-rest
- BaseTranslatableModel: `backend/core/models.py`

---

## ✅ چک‌لیست

- [ ] به‌روزرسانی مدل FAQ
- [ ] به‌روزرسانی مدل SupportFAQ
- [ ] ایجاد migrations
- [ ] ایجاد data migrations
- [ ] اجرای migrations
- [ ] به‌روزرسانی Admin
- [ ] به‌روزرسانی Serializers
- [ ] به‌روزرسانی Management Commands
- [ ] تست API با 3 زبان
- [ ] تست Admin Panel
- [ ] ایجاد داده‌های تستی
- [ ] به‌روزرسانی مستندات

---

**تاریخ ایجاد:** 16 نوامبر 2025  
**وضعیت:** آماده پیاده‌سازی  
**اولویت:** بالا


---

## 🚨 مشکلات و راه‌حل‌ها

### مشکل 1: Slug برای رکوردهای موجود

**خطا:**
```
It is impossible to add a non-nullable field 'slug' to faq without specifying a default.
```

**راه‌حل:**

باید migrations را به صورت مرحله‌ای انجام دهیم:

#### گام 1: اضافه کردن slug به صورت nullable

```python
# migration 1
operations = [
    migrations.AddField(
        model_name='faq',
        name='slug',
        field=models.SlugField(max_length=255, null=True, blank=True),
    ),
]
```

#### گام 2: پر کردن slug برای رکوردهای موجود

```python
# migration 2 - data migration
def generate_slugs(apps, schema_editor):
    FAQ = apps.get_model('shared', 'FAQ')
    from django.utils.text import slugify
    import uuid
    
    for faq in FAQ.objects.all():
        if not faq.slug:
            # Generate slug from question or use UUID
            base_slug = slugify(faq.question[:50]) if hasattr(faq, 'question') else str(uuid.uuid4())
            faq.slug = base_slug
            faq.save()

operations = [
    migrations.RunPython(generate_slugs, reverse_code=migrations.RunPython.noop),
]
```

#### گام 3: تبدیل slug به non-nullable و unique

```python
# migration 3
operations = [
    migrations.AlterField(
        model_name='faq',
        name='slug',
        field=models.SlugField(max_length=255, unique=True),
    ),
]
```

#### گام 4: تبدیل به TranslatableModel

```python
# migration 4
operations = [
    # Create translation table
    parler.models.TranslatableModel.create_translations_model(
        FAQ,
        'question',
        'answer',
        'keywords',
        'tags',
    ),
]
```

#### گام 5: انتقال داده‌ها به جدول ترجمه

```python
# migration 5 - data migration
def migrate_to_translations(apps, schema_editor):
    FAQ = apps.get_model('shared', 'FAQ')
    FAQTranslation = apps.get_model('shared', 'FAQTranslation')
    
    for faq in FAQ.objects.all():
        # Create English translation from existing data
        FAQTranslation.objects.create(
            master_id=faq.id,
            language_code='en',
            question=faq.question if hasattr(faq, 'question') else '',
            answer=faq.answer if hasattr(faq, 'answer') else '',
            keywords=faq.keywords if hasattr(faq, 'keywords') else '',
            tags=faq.tags if hasattr(faq, 'tags') else '',
        )

operations = [
    migrations.RunPython(migrate_to_translations, reverse_code=migrations.RunPython.noop),
]
```

#### گام 6: حذف فیلدهای قدیمی

```python
# migration 6
operations = [
    migrations.RemoveField(model_name='faq', name='question'),
    migrations.RemoveField(model_name='faq', name='answer'),
    migrations.RemoveField(model_name='faq', name='keywords'),
    migrations.RemoveField(model_name='faq', name='tags'),
]
```

---

## 🔄 راه‌حل جایگزین (ساده‌تر)

### روش 1: حذف و ایجاد مجدد (فقط برای development)

```bash
# حذف دیتابیس
rm backend/db.sqlite3

# حذف migrations
rm backend/shared/migrations/0*.py

# ایجاد migrations جدید
python manage.py makemigrations shared

# اجرای migrations
python manage.py migrate

# ایجاد داده‌های تستی
python manage.py setup_all_shared_data
```

### روش 2: استفاده از migration سفارشی

ایجاد یک migration سفارشی که همه مراحل را انجام می‌دهد:

```bash
python manage.py makemigrations shared --empty --name convert_faq_to_translatable
```

سپس ویرایش فایل migration:

```python
from django.db import migrations
import parler.models

def forward(apps, schema_editor):
    # Step 1: Add slug field
    # Step 2: Generate slugs
    # Step 3: Create translation tables
    # Step 4: Migrate data
    # Step 5: Remove old fields
    pass

def backward(apps, schema_editor):
    # Reverse operations
    pass

class Migration(migrations.Migration):
    dependencies = [
        ('shared', 'XXXX_previous_migration'),
    ]
    
    operations = [
        migrations.RunPython(forward, backward),
    ]
```

---

## 📋 دستورالعمل نهایی برای پیاده‌سازی

### برای محیط Development (با داده‌های تستی):

```bash
# 1. Backup (اختیاری)
cp backend/db.sqlite3 backend/db.sqlite3.backup

# 2. حذف دیتابیس
rm backend/db.sqlite3

# 3. حذف migrations قدیمی shared
rm backend/shared/migrations/0*.py

# 4. ایجاد __init__.py
echo "" > backend/shared/migrations/__init__.py

# 5. ایجاد migrations جدید
python manage.py makemigrations shared

# 6. اجرای migrations
python manage.py migrate

# 7. ایجاد superuser
python manage.py createsuperuser

# 8. ایجاد داده‌های تستی
python manage.py setup_all_shared_data
```

### برای محیط Production (با حفظ داده‌ها):

**⚠️ توجه:** این کار نیاز به دقت بالا دارد و باید در محیط staging ابتدا تست شود.

```bash
# 1. Backup کامل
pg_dump database_name > backup.sql

# 2. ایجاد migrations به صورت مرحله‌ای (6 migration)
# 3. تست در staging
# 4. اجرا در production
```

---

## ✅ وضعیت فعلی

- ✅ Spec کامل شده است
- ✅ مدل‌ها به‌روزرسانی شده‌اند (FAQ و SupportFAQ)
- ⏳ Migrations نیاز به ایجاد دستی دارند
- ⏳ Admin نیاز به به‌روزرسانی دارد
- ⏳ Serializers نیاز به به‌روزرسانی دارند
- ⏳ Management Commands نیاز به به‌روزرسانی دارند

---

## 🎯 مرحله بعدی

با توجه به اینکه در محیط development هستیم و داده‌های تستی داریم، بهترین راه:

1. حذف دیتابیس SQLite
2. حذف migrations قدیمی
3. ایجاد migrations جدید
4. اجرای migrations
5. ایجاد داده‌های تستی جدید

این کار ساده‌تر و سریع‌تر از migration مرحله‌ای است.

**آیا ادامه دهیم؟**
