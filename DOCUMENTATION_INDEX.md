# 📚 Peykan Tourism - Documentation Index

> راهنمای دسترسی سریع به تمام مستندات پروژه

---

## 🎯 شروع سریع

### برای توسعه‌دهندگان جدید
1. 📖 [Quick Start Guide](./docs/setup/QUICK_START.md)
2. 🔧 [Commands Cheatsheet](./docs/development/COMMANDS_CHEATSHEET.md)
3. 📝 [راهنمای راه‌اندازی لوکال](./docs/setup/راهنمای_راه_اندازی_لوکال.md)

### برای کار با قابلیت‌های خاص
- 🌍 **زبان و تم:** [Theme & Language System](./docs/features/THEME_AND_LANGUAGE_SYSTEM.md)
- 🖼️ **تصاویر:** [Image Optimization](./docs/features/image-optimization/)
- 🎨 **Hero Slider:** [Hero Slider Guide](./docs/features/hero-slider/)
- 🎭 **رویدادها:** [Events System](./docs/features/events/)
- 🗺️ **تورها:** [Tours System](./docs/features/tours/)
- 🧾 **فاکتور:** [Invoice System](./docs/features/invoices/)

---

## 📂 ساختار مستندات

```
docs/
├── README.md                    # 📚 INDEX اصلی
│
├── features/                    # 🎯 قابلیت‌ها
│   ├── image-optimization/     # 🖼️ سیستم تصاویر
│   │   ├── README.md
│   │   ├── IMAGE_OPTIMIZATION_README.md
│   │   ├── IMAGE_OPTIMIZATION_ANALYSIS.md
│   │   ├── خلاصه_تحلیل_تصاویر.md
│   │   ├── IMAGE_SYSTEM_DIAGRAM.md
│   │   └── DECISION_GUIDE.md
│   │
│   ├── hero-slider/            # 🎨 اسلایدر صفحه اصلی
│   │   ├── README.md
│   │   ├── HERO_SLIDER_GUIDE_FA.md
│   │   ├── HERO_SLIDER_ANALYSIS.md
│   │   └── ...
│   │
│   ├── events/                 # 🎭 سیستم رویدادها
│   │   ├── README.md
│   │   ├── README_EVENT_SYSTEM.md
│   │   ├── QUICK_EVENT_SETUP.md
│   │   └── EVENT_CREATION_GUIDE.md
│   │
│   ├── tours/                  # 🗺️ سیستم تورها
│   │   ├── README.md
│   │   └── COMPLETE_TOUR_SUMMARY.md
│   │
│   ├── invoices/               # 🧾 سیستم فاکتور
│   │   ├── README.md
│   │   ├── INVOICE_SYSTEM_ANALYSIS.md
│   │   └── ...
│   │
│   ├── THEME_AND_LANGUAGE_SYSTEM.md  # 🌍 سیستم زبان و تم
│   ├── BANNER_SETUP_GUIDE.md   # 🎯 بنرها
│   └── SMART_RTL_DETECTION.md  # 🔄 RTL Detection
│
├── setup/                       # 🚀 نصب و راه‌اندازی
│   ├── QUICK_START.md
│   ├── راهنمای_راه_اندازی_لوکال.md
│   ├── GIT_SETUP_INSTRUCTIONS.md
│   └── GIT_PUSH_INSTRUCTIONS.md
│
├── development/                 # 🔧 توسعه
│   ├── COMMANDS_CHEATSHEET.md
│   ├── دستورات_مهم.md
│   ├── BACKEND_UPDATES.md
│   ├── DEVELOPMENT_ENVIRONMENT_VARIABLES.md
│   ├── IMPLEMENTATION_SUMMARY.md
│   └── SHARED_TEST_DATA_SUMMARY.md
│
└── deployment/                  # 🌐 استقرار
    ├── DEPLOYMENT_CHECKLIST.md
    ├── PRODUCTION_DEPLOYMENT_CHECKLIST.md
    ├── PRODUCTION_READY_CHECKLIST.md
    ├── PRODUCTION_DEV_SETUP.md
    └── PRODUCTION_PREPARATION_SUMMARY.md
```

---

## 🔍 دسترسی سریع به موضوعات

### 🌍 Theme & Language System
**مسیر:** `docs/features/THEME_AND_LANGUAGE_SYSTEM.md`

**موضوعات:**
- تنظیمات پیش‌فرض زبان (فارسی)
- تنظیمات پیش‌فرض تم (Light Mode)
- منطق اولویت‌بندی تم
- پشتیبانی RTL/LTR
- مدیریت ترجیحات کاربر
- راهنمای توسعه و عیب‌یابی

**خلاصه:** سیستم جامع مدیریت زبان (فارسی، انگلیسی، ترکی) و تم (Light/Dark) با احترام به تنظیمات سیستم کاربر.

---

### 🖼️ Image Optimization
**مسیر:** `docs/features/image-optimization/`

**فایل‌های کلیدی:**
- [README](./docs/features/image-optimization/IMAGE_OPTIMIZATION_README.md) - شروع از اینجا
- [تحلیل کامل](./docs/features/image-optimization/IMAGE_OPTIMIZATION_ANALYSIS.md)
- [خلاصه فارسی](./docs/features/image-optimization/خلاصه_تحلیل_تصاویر.md)
- [راهنمای تصمیم](./docs/features/image-optimization/DECISION_GUIDE.md)

**خلاصه:** سیستم مدیریت و بهینه‌سازی تصاویر که فعلاً استفاده نمیشود. توصیه: استفاده از Next.js Image.

---

### 🎨 Hero Slider
**مسیر:** `docs/features/hero-slider/`

**فایل‌های کلیدی:**
- [README](./docs/features/hero-slider/README.md)
- [راهنمای فارسی](./docs/features/hero-slider/HERO_SLIDER_GUIDE_FA.md)
- [تنظیمات پیش‌فرض](./docs/features/hero-slider/HERO_SLIDER_DEFAULT_SETTINGS_GUIDE.md)

**خلاصه:** سیستم اسلایدر صفحه اصلی با پشتیبانی ویدیو و تصاویر responsive.

---

### 🎭 Events System
**مسیر:** `docs/features/events/`

**فایل‌های کلیدی:**
- [README](./docs/features/events/README.md)
- [راهنمای سیستم](./docs/features/events/README_EVENT_SYSTEM.md)
- [راه‌اندازی سریع](./docs/features/events/QUICK_EVENT_SETUP.md)

**خلاصه:** سیستم جامع مدیریت رویدادها و بلیط‌فروشی.

---

### 🗺️ Tours System
**مسیر:** `docs/features/tours/`

**فایل‌های کلیدی:**
- [README](./docs/features/tours/README.md)
- [خلاصه کامل](./docs/features/tours/COMPLETE_TOUR_SUMMARY.md)

**خلاصه:** سیستم جامع مدیریت تورها و رزرو.

---

### 🧾 Invoice System
**مسیر:** `docs/features/invoices/`

**فایل‌های کلیدی:**
- [README](./docs/features/invoices/README.md)
- [تحلیل سیستم](./docs/features/invoices/INVOICE_SYSTEM_ANALYSIS.md)
- [سیستم چندزبانه](./docs/features/invoices/MULTILINGUAL_INVOICE_SYSTEM.md)

**خلاصه:** سیستم جامع فاکتور و پرداخت با پشتیبانی چندزبانه.

---

## 🚀 Setup & Installation

### Quick Start
📄 [docs/setup/QUICK_START.md](./docs/setup/QUICK_START.md)
- نصب Dependencies
- راه‌اندازی Backend
- راه‌اندازی Frontend
- تست اولیه

### راهنمای راه‌اندازی لوکال (فارسی)
📄 [docs/setup/راهنمای_راه_اندازی_لوکال.md](./docs/setup/راهنمای_راه_اندازی_لوکال.md)
- پیش‌نیازها
- نصب گام به گام
- رفع مشکلات رایج

### Git Setup
📄 [docs/setup/GIT_SETUP_INSTRUCTIONS.md](./docs/setup/GIT_SETUP_INSTRUCTIONS.md)
- تنظیمات Git
- Clone کردن پروژه
- Branch Strategy

---

## 🔧 Development

### Commands Cheatsheet
📄 [docs/development/COMMANDS_CHEATSHEET.md](./docs/development/COMMANDS_CHEATSHEET.md)
- دستورات Backend
- دستورات Frontend
- دستورات Docker
- دستورات Git

### دستورات مهم (فارسی)
📄 [docs/development/دستورات_مهم.md](./docs/development/دستورات_مهم.md)
- دستورات روزمره
- دستورات دیباگ
- دستورات تست

### Environment Variables
📄 [docs/development/DEVELOPMENT_ENVIRONMENT_VARIABLES.md](./docs/development/DEVELOPMENT_ENVIRONMENT_VARIABLES.md)
- متغیرهای محیطی Backend
- متغیرهای محیطی Frontend
- تنظیمات Database

---

## 🌐 Deployment

### Production Checklist
📄 [docs/deployment/PRODUCTION_READY_CHECKLIST.md](./docs/deployment/PRODUCTION_READY_CHECKLIST.md)
- چک‌لیست قبل از استقرار
- تنظیمات امنیتی
- بهینه‌سازی Performance

### Deployment Guide
📄 [docs/deployment/DEPLOYMENT_CHECKLIST.md](./docs/deployment/DEPLOYMENT_CHECKLIST.md)
- مراحل استقرار
- تنظیمات Server
- SSL و Domain

### Production Dev Setup
📄 [docs/deployment/PRODUCTION_DEV_SETUP.md](./docs/deployment/PRODUCTION_DEV_SETUP.md)
- محیط Production-like
- تست قبل از استقرار

---

## 📊 ساختار پروژه

```
peykan-tourism/
├── backend/              # Django Backend
│   ├── agents/          # سیستم نمایندگی
│   ├── cart/            # سبد خرید
│   ├── car_rentals/     # اجاره خودرو
│   ├── core/            # هسته اصلی
│   ├── events/          # رویدادها
│   ├── orders/          # سفارشات
│   ├── payments/        # پرداخت
│   ├── shared/          # مشترک
│   ├── tours/           # تورها
│   ├── transfers/       # ترانسفر
│   └── users/           # کاربران
│
├── frontend/            # Next.js 15 Frontend
│   ├── app/            # App Router
│   ├── components/     # کامپوننت‌ها
│   ├── lib/            # Utilities
│   └── public/         # Static files
│
├── docs/               # 📚 مستندات
│   ├── features/       # قابلیت‌ها
│   ├── setup/          # نصب
│   ├── development/    # توسعه
│   └── deployment/     # استقرار
│
└── scripts/            # اسکریپت‌ها
```

---

## 🔗 لینک‌های مفید

### مستندات اصلی
- 📚 [Docs Main Index](./docs/README.md)
- 📖 [README اصلی پروژه](./README.md)

### مستندات خارجی
- [Django Documentation](https://docs.djangoproject.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [React Documentation](https://react.dev/)

---

## 🆘 نیاز به کمک؟

### مشکلات رایج
- **زبان یا تم اشتباه:** [Theme & Language Guide](./docs/features/THEME_AND_LANGUAGE_SYSTEM.md)
- **تصاویر لود نمیشوند:** [Image Guide](./docs/features/image-optimization/)
- **Hero Slider کار نمیکند:** [Hero Slider Fixes](./docs/features/hero-slider/)
- **خطای CSRF:** استفاده از `fix-csrf-issue.sh`
- **مشکل Git:** [Git Setup](./docs/setup/GIT_SETUP_INSTRUCTIONS.md)

### پشتیبانی
- **GitHub Issues:** برای گزارش باگ
- **Documentation:** این فایل!
- **Email:** support@peykan-tourism.com

---

## 📝 یادداشت‌ها

- ✅ همه مستندات سازماندهی شده‌اند
- ✅ هر بخش README خودش را دارد
- ✅ فایل‌های فارسی مشخص شده‌اند
- ✅ لینک‌های داخلی کار میکنند

---

**آخرین بروزرسانی:** 18 اکتبر 2025  
**نسخه:** 1.0  
**وضعیت:** ✅ Organized & Complete

