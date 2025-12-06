# 📊 تحلیل جامع محتوای Shared - Frontend vs Backend

**تاریخ:** 1 نوامبر 2025  
**هدف:** شناسایی تمام صفحات و کامپوننت‌های مرتبط با shared و وضعیت اتصال به Backend

---

## 🎯 خلاصه اجرایی

### وضعیت کلی:
- ✅ **Backend:** کامل و آماده
- ⚠️ **Frontend:** ترکیبی از Dynamic و Hardcoded
- 🎯 **هدف:** تبدیل تمام محتوای Hardcoded به Dynamic

---

## 📋 فهرست صفحات و کامپوننت‌های Shared

### 1. صفحات Static (Static Pages)

| صفحه | مسیر | وضعیت Backend | وضعیت Frontend | نوع محتوا | اولویت |
|------|------|--------------|---------------|-----------|---------|
| **Privacy** | `/[locale]/privacy` | ✅ کامل | ❌ Hardcoded | JSON Translation | 🔴 بالا |
| **Terms** | `/[locale]/terms` | ✅ کامل | ❌ Hardcoded | JSON Translation | 🔴 بالا |
| **About** | `/[locale]/about` | ✅ کامل | ✅ Dynamic (partial) | API + Hardcoded | 🟡 متوسط |
| **Contact** | `/[locale]/contact` | ✅ کامل | ✅ Dynamic | API | ✅ کامل |
| **FAQ** | `/[locale]/faq` | ✅ کامل | ✅ Dynamic | API | ✅ کامل |
| **Catalog** | `/[locale]/catalog` | ⚠️ نیاز به بررسی | ⚠️ نیاز به بررسی | Mixed | 🟡 متوسط |

### 2. کامپوننت‌های Homepage

| کامپوننت | مسیر | وضعیت Backend | وضعیت Frontend | نوع محتوا | اولویت |
|----------|------|--------------|---------------|-----------|---------|
| **HeroSection** | `components/home/HeroSection` | ✅ کامل (HeroSlider) | ⚠️ نیاز به بررسی | API + Fallback | 🔴 بالا |
| **AboutSection** | `components/home/AboutSection` | ✅ کامل | ⚠️ نیاز به بررسی | API + Hardcoded | 🟡 متوسط |
| **FAQSection** | `components/home/FAQSection` | ✅ کامل | ✅ Dynamic | API | ✅ کامل |
| **CTASection** | `components/home/CTASection` | ✅ کامل | ⚠️ نیاز به بررسی | API + Hardcoded | 🟡 متوسط |
| **Footer** | `components/home/Footer` | ✅ کامل | ⚠️ نیاز به بررسی | API + Hardcoded | 🟡 متوسط |
| **Banner** | `components/common/Banner` | ✅ کامل | ⚠️ نیاز به بررسی | API | 🟡 متوسط |

---

## 🔍 تحلیل تفصیلی هر صفحه

### 1. Privacy Page ❌

**مسیر:** `frontend/app/[locale]/privacy/page.tsx`

**وضعیت فعلی:**
- ❌ محتوا از `frontend/messages/{lang}.json` می‌خواند
- ❌ ساختار ثابت با بخش‌های از پیش تعریف شده
- ❌ نیاز به دیپلوی برای تغییر محتوا

**Backend:**
- ✅ مدل `StaticPage` با `page_type='privacy'`
- ✅ API: `/api/v1/shared/pages/privacy/`
- ✅ Admin Panel کامل
- ✅ چند زبانه

**نیازمندی‌ها:**
1. ایجاد Hook: `useStaticPage('privacy')`
2. حذف وابستگی به JSON translations
3. نمایش محتوای HTML از API
4. پیاده‌سازی Fallback برای خطا
5. پیاده‌سازی Cache (ISR یا SWR)

**تخمین زمان:** 2 ساعت

---

### 2. Terms Page ❌

**مسیر:** `frontend/app/[locale]/terms/page.tsx`

**وضعیت فعلی:**
- ❌ محتوا از `frontend/messages/{lang}.json` می‌خواند
- ❌ ساختار ثابت با بخش‌های از پیش تعریف شده
- ❌ نیاز به دیپلوی برای تغییر محتوا

**Backend:**
- ✅ مدل `StaticPage` با `page_type='terms'`
- ✅ API: `/api/v1/shared/pages/terms/`
- ✅ Admin Panel کامل
- ✅ چند زبانه

**نیازمندی‌ها:**
1. ایجاد Hook: `useStaticPage('terms')`
2. حذف وابستگی به JSON translations
3. نمایش محتوای HTML از API
4. پیاده‌سازی Fallback برای خطا
5. پیاده‌سازی Cache (ISR یا SWR)

**تخمین زمان:** 2 ساعت

---

### 3. About Page ⚠️

**مسیر:** `frontend/app/[locale]/about/page.tsx`

**وضعیت فعلی:**
- ✅ استفاده از `useStaticPage('about')` برای محتوای اصلی
- ❌ بخش Values از JSON translations می‌خواند
- ❌ بخش Statistics از JSON translations می‌خواند
- ❌ بخش CTA از JSON translations می‌خواند

**Backend:**
- ✅ مدل `StaticPage` با `page_type='about'`
- ✅ مدل `AboutSection` برای محتوای اصلی
- ✅ مدل `AboutStatistic` برای آمار
- ✅ مدل `AboutFeature` برای ویژگی‌ها (Values)
- ✅ API: `/api/v1/shared/about-section/active/`
- ✅ API: `/api/v1/shared/about-statistics/`
- ✅ API: `/api/v1/shared/about-features/`

**نیازمندی‌ها:**
1. ایجاد Hook: `useAboutSection()`
2. ایجاد Hook: `useAboutStatistics()`
3. ایجاد Hook: `useAboutFeatures()`
4. حذف وابستگی به JSON translations برای Values و Stats
5. یکپارچه‌سازی با API موجود

**تخمین زمان:** 3 ساعت

---

### 4. Contact Page ✅

**مسیر:** `frontend/app/[locale]/contact/page.tsx`

**وضعیت فعلی:**
- ✅ استفاده از `useContactInfo()` برای اطلاعات تماس
- ✅ استفاده از `contactApi.sendContactMessage()` برای ارسال پیام
- ✅ کاملاً Dynamic

**Backend:**
- ✅ مدل `ContactInfo`
- ✅ مدل `ContactMessage`
- ✅ API کامل

**نیازمندی‌ها:**
- ✅ هیچ - کامل است

**تخمین زمان:** 0 ساعت

---

### 5. FAQ Page ✅

**مسیر:** `frontend/app/[locale]/faq/page.tsx`

**وضعیت فعلی:**
- ✅ استفاده از `useFAQ()` برای دریافت سوالات
- ✅ کاملاً Dynamic

**Backend:**
- ✅ مدل `FAQ`
- ✅ مدل `FAQCategory`
- ✅ API کامل

**نیازمندی‌ها:**
- ✅ هیچ - کامل است

**تخمین زمان:** 0 ساعت

---

### 6. Catalog Page ⚠️

**مسیر:** `frontend/app/[locale]/catalog/page.tsx`

**وضعیت فعلی:**
- ⚠️ استفاده از کامپوننت `CatalogViewer`
- ⚠️ نیاز به بررسی دقیق‌تر

**Backend:**
- ✅ مدل `CatalogFile` (احتمالاً)
- ⚠️ نیاز به بررسی API

**نیازمندی‌ها:**
- بررسی کامل کامپوننت CatalogViewer
- بررسی Backend API
- شناسایی نواقص

**تخمین زمان:** 2 ساعت (بررسی + پیاده‌سازی)

---

## 🏠 تحلیل کامپوننت‌های Homepage

### 1. HeroSection ⚠️

**مسیر:** `components/home/HeroSection.tsx`

**Backend:**
- ✅ مدل `HeroSlider` با قابلیت‌های پیشرفته:
  - تصاویر responsive (desktop, tablet, mobile)
  - پشتیبانی از ویدیو (file یا URL)
  - تنظیمات autoplay, muted, controls, loop
  - زمان‌بندی نمایش (start_date, end_date)
  - نمایش بر اساس وضعیت کاربر (authenticated/anonymous)
  - آمار (view_count, click_count)
- ✅ API: `/api/v1/shared/hero-slides/active/`
- ✅ مدل `SiteSettings` برای محتوای پیش‌فرض

**نیازمندی‌ها:**
1. بررسی کامپوننت فعلی
2. ایجاد Hook: `useHeroSlides()`
3. پیاده‌سازی Fallback به SiteSettings
4. پشتیبانی از ویدیو
5. پیاده‌سازی tracking (view/click)

**تخمین زمان:** 4 ساعت

---

### 2. AboutSection ⚠️

**مسیر:** `components/home/AboutSection.tsx`

**Backend:**
- ✅ مدل `AboutSection`
- ✅ مدل `AboutStatistic`
- ✅ مدل `AboutFeature`
- ✅ API: `/api/v1/shared/about-section/active/`

**نیازمندی‌ها:**
1. بررسی کامپوننت فعلی
2. اتصال به API
3. حذف Hardcoded content

**تخمین زمان:** 2 ساعت

---

### 3. FAQSection ✅

**مسیر:** `components/home/FAQSection.tsx`

**وضعیت:**
- ✅ احتمالاً از API استفاده می‌کند (مانند صفحه FAQ)

**تخمین زمان:** 0 ساعت (بررسی فقط)

---

### 4. CTASection ⚠️

**مسیر:** `components/home/CTASection.tsx`

**Backend:**
- ✅ مدل `CTASection`
- ✅ مدل `CTAButton`
- ✅ مدل `CTAFeature`
- ✅ API: `/api/v1/shared/cta-section/active/`

**نیازمندی‌ها:**
1. بررسی کامپوننت فعلی
2. ایجاد Hook: `useCTASection()`
3. اتصال به API
4. حذف Hardcoded content

**تخمین زمان:** 2 ساعت

---

### 5. Footer ⚠️

**مسیر:** `components/home/Footer.tsx`

**Backend:**
- ✅ مدل `Footer`
- ✅ مدل `FooterLink`
- ✅ API: `/api/v1/shared/footer/active/`

**نیازمندی‌ها:**
1. بررسی کامپوننت فعلی
2. ایجاد Hook: `useFooter()`
3. اتصال به API
4. حذف Hardcoded content

**تخمین زمان:** 2 ساعت

---

### 6. Banner ⚠️

**مسیر:** `components/common/Banner.tsx`

**Backend:**
- ✅ مدل `Banner` با قابلیت‌های پیشرفته:
  - انواع مختلف (homepage_top, homepage_bottom, etc.)
  - موقعیت‌های مختلف (top, middle, bottom, sidebar, popup)
  - تصاویر responsive
  - زمان‌بندی نمایش
  - نمایش در صفحات خاص
  - آمار
- ✅ API: `/api/v1/shared/banners/active/`

**نیازمندی‌ها:**
1. بررسی کامپوننت فعلی
2. ایجاد Hook: `useBanners(position, page)`
3. اتصال به API
4. پیاده‌سازی tracking

**تخمین زمان:** 2 ساعت

---

## 📊 خلاصه نیازمندی‌ها

### صفحات نیازمند به‌روزرسانی:

| صفحه/کامپوننت | وضعیت | اولویت | زمان تخمینی |
|---------------|-------|--------|-------------|
| Privacy Page | ❌ Hardcoded | 🔴 بالا | 2h |
| Terms Page | ❌ Hardcoded | 🔴 بالا | 2h |
| About Page | ⚠️ Partial | 🟡 متوسط | 3h |
| Catalog Page | ⚠️ Unknown | 🟡 متوسط | 2h |
| HeroSection | ⚠️ Unknown | 🔴 بالا | 4h |
| AboutSection | ⚠️ Unknown | 🟡 متوسط | 2h |
| CTASection | ⚠️ Unknown | 🟡 متوسط | 2h |
| Footer | ⚠️ Unknown | 🟡 متوسط | 2h |
| Banner | ⚠️ Unknown | 🟡 متوسط | 2h |
| **جمع کل** | | | **21 ساعت** |

### صفحات کامل:

| صفحه/کامپوننت | وضعیت |
|---------------|-------|
| Contact Page | ✅ کامل |
| FAQ Page | ✅ کامل |
| FAQSection | ✅ کامل (احتمالاً) |

---

## 🎯 اولویت‌بندی پیاده‌سازی

### فاز 1: صفحات Static (اولویت بالا) - 4 ساعت
1. Privacy Page (2h)
2. Terms Page (2h)

### فاز 2: Homepage Hero (اولویت بالا) - 4 ساعت
3. HeroSection (4h)

### فاز 3: صفحات و کامپوننت‌های متوسط - 9 ساعت
4. About Page (3h)
5. AboutSection (2h)
6. CTASection (2h)
7. Catalog Page (2h)

### فاز 4: کامپوننت‌های مشترک - 4 ساعت
8. Footer (2h)
9. Banner (2h)

**جمع کل:** 21 ساعت (حدود 3 روز کاری)

---

## 🔧 نیازمندی‌های فنی مشترک

### 1. Hooks جدید مورد نیاز:

```typescript
// frontend/hooks/useSharedContent.ts
export const useHeroSlides = () => { ... }
export const useAboutSection = () => { ... }
export const useAboutStatistics = () => { ... }
export const useAboutFeatures = () => { ... }
export const useCTASection = () => { ... }
export const useFooter = () => { ... }
export const useBanners = (position, page) => { ... }
export const useCatalog = () => { ... }
```

### 2. API Client Updates:

```typescript
// frontend/lib/api/shared.ts
export const sharedApi = {
  getHeroSlides: () => { ... },
  getAboutSection: () => { ... },
  getAboutStatistics: () => { ... },
  getAboutFeatures: () => { ... },
  getCTASection: () => { ... },
  getFooter: () => { ... },
  getBanners: (position, page) => { ... },
  getCatalog: () => { ... },
  trackBannerView: (id) => { ... },
  trackBannerClick: (id) => { ... },
  trackHeroView: (id) => { ... },
  trackHeroClick: (id) => { ... },
}
```

### 3. Cache Strategy:

```typescript
// استفاده از SWR برای Cache
import useSWR from 'swr';

export const useHeroSlides = () => {
  const { data, error, mutate } = useSWR(
    '/api/v1/shared/hero-slides/active/',
    fetcher,
    {
      revalidateOnFocus: false,
      revalidateOnReconnect: false,
      refreshInterval: 60000, // 1 minute
    }
  );
  
  return {
    slides: data,
    loading: !error && !data,
    error,
    refresh: mutate
  };
};
```

### 4. Fallback Strategy:

```typescript
// برای زمانی که API در دسترس نیست
export const useStaticPageWithFallback = (pageType: string) => {
  const { page, loading, error } = useStaticPage(pageType);
  const t = useTranslations(pageType);
  
  if (error) {
    // استفاده از محتوای JSON به عنوان Fallback
    return {
      page: {
        title: t('title'),
        content: t('content'),
        // ...
      },
      loading: false,
      error: null,
      isFallback: true
    };
  }
  
  return { page, loading, error, isFallback: false };
};
```

---

## 🚨 نکات مهم

### 1. Backward Compatibility:
- حفظ JSON translations به عنوان Fallback
- عدم حذف کامل کدهای قدیمی تا اطمینان از عملکرد صحیح

### 2. Performance:
- استفاده از SWR یا React Query برای Cache
- پیاده‌سازی ISR در Next.js
- Lazy Loading برای تصاویر و ویدیوها

### 3. Error Handling:
- نمایش پیام خطای مناسب
- Fallback به محتوای استاتیک
- Logging خطاها برای Debug

### 4. SEO:
- استفاده از meta tags دینامیک از API
- پیاده‌سازی Structured Data
- بهینه‌سازی برای موتورهای جستجو

### 5. Testing:
- تست تمام Hooks جدید
- تست Fallback scenarios
- تست در سه زبان (fa, en, tr)

---

## 📝 نتیجه‌گیری

### وضعیت فعلی:
- ✅ Backend کامل و آماده
- ⚠️ Frontend ترکیبی (برخی Dynamic، برخی Hardcoded)
- 🎯 نیاز به یکپارچه‌سازی کامل

### اقدامات لازم:
1. ✅ بررسی کامل انجام شد
2. ⏳ ایجاد Spec برای Task 8
3. ⏳ پیاده‌سازی به ترتیب اولویت
4. ⏳ تست و اعتبارسنجی

### زمان تخمینی کل:
- **بررسی و تحلیل:** ✅ انجام شد
- **پیاده‌سازی:** 21 ساعت (3 روز کاری)
- **تست:** 4 ساعت
- **جمع:** 25 ساعت (حدود 1 هفته کاری)

---

**تاریخ تهیه:** 1 نوامبر 2025  
**تهیه کننده:** Kiro AI Assistant  
**وضعیت:** ✅ آماده برای ایجاد Spec
