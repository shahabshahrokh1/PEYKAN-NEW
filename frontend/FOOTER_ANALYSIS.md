# 📊 تحلیل Footer در صفحات فرانت‌اند

## ✅ صفحاتی که Footer دارند

### 1. **صفحه اصلی (Home)**
📁 `frontend/app/[locale]/page.tsx`
- ✅ Footer موجود است
- استفاده: `<Footer />`

### 2. **صفحه FAQ**
📁 `frontend/app/[locale]/faq/page.tsx`
- ✅ Footer موجود است
- استفاده: `<Footer />`

### 3. **صفحه تماس (Contact)**
📁 `frontend/app/[locale]/contact/page.tsx`
- ✅ Footer موجود است
- استفاده: `<Footer />`

### 4. **صفحه کاتالوگ (Catalog)**
📁 `frontend/app/[locale]/catalog/page.tsx`
- ✅ Footer موجود است
- استفاده: `<Footer />`

### 5. **صفحه درباره ما (About)**
📁 `frontend/app/[locale]/about/page.tsx`
- ✅ Footer موجود است
- استفاده: `<Footer />`

---

## ❌ صفحاتی که Footer ندارند

### 1. **صفحه لیست تورها (Tours List)**
📁 `frontend/app/[locale]/tours/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه لیست محصولات

### 2. **صفحه جزئیات تور (Tour Detail)**
📁 `frontend/app/[locale]/tours/[slug]/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه جزئیات محصول

### 3. **صفحه لیست رویدادها (Events List)**
📁 `frontend/app/[locale]/events/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه لیست محصولات

### 4. **صفحه جزئیات رویداد (Event Detail)**
📁 `frontend/app/[locale]/events/[slug]/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه جزئیات محصول

### 5. **صفحه لیست اجاره خودرو (Car Rentals List)**
📁 `frontend/app/[locale]/car-rentals/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه لیست محصولات

### 6. **صفحه جزئیات اجاره خودرو (Car Rental Detail)**
📁 `frontend/app/[locale]/car-rentals/[slug]/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه جزئیات محصول

### 7. **صفحه رزرو ترانسفر (Transfer Booking)**
📁 `frontend/app/[locale]/transfers/booking/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه فرآیند رزرو

### 8. **صفحه سبد خرید (Cart)**
📁 `frontend/app/[locale]/cart/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه سبد خرید

### 9. **صفحه پرداخت (Checkout)**
📁 `frontend/app/[locale]/checkout/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه پرداخت

### 10. **صفحه پروفایل (Profile)**
📁 `frontend/app/[locale]/profile/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه کاربری

### 11. **صفحه سفارشات (Orders)**
📁 `frontend/app/[locale]/orders/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه کاربری

### 12. **صفحه جزئیات سفارش (Order Detail)**
📁 `frontend/app/[locale]/orders/[orderNumber]/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه کاربری

### 13. **صفحه ورود (Login)**
📁 `frontend/app/[locale]/login/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه احراز هویت

### 14. **صفحه ثبت‌نام (Register)**
📁 `frontend/app/[locale]/register/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه احراز هویت

### 15. **صفحه فراموشی رمز عبور (Forgot Password)**
📁 `frontend/app/[locale]/forgot-password/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه احراز هویت

### 16. **صفحه بازیابی رمز عبور (Reset Password)**
📁 `frontend/app/[locale]/reset-password/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه احراز هویت

### 17. **صفحه تأیید ایمیل (Verify Email)**
📁 `frontend/app/[locale]/verify-email/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه احراز هویت

### 18. **صفحه حریم خصوصی (Privacy)**
📁 `frontend/app/[locale]/privacy/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه قانونی

### 19. **صفحه شرایط و قوانین (Terms)**
📁 `frontend/app/[locale]/terms/page.tsx`
- ❌ Footer موجود نیست
- نوع: صفحه قانونی

### 20. **پنل نماینده (Agent Panel)**
📁 `frontend/app/[locale]/agent/**`
- ❌ Footer موجود نیست
- نوع: پنل مدیریتی
- توضیح: این صفحات از layout جداگانه استفاده می‌کنند

---

## 📊 آمار کلی

| وضعیت | تعداد صفحات | درصد |
|-------|-------------|------|
| ✅ دارای Footer | 5 | 20% |
| ❌ بدون Footer | 20+ | 80% |

---

## 🎯 دسته‌بندی صفحات بدون Footer

### 1. **صفحات محصولات** (6 صفحه)
- Tours List & Detail
- Events List & Detail
- Car Rentals List & Detail

### 2. **صفحات فرآیند خرید** (3 صفحه)
- Transfer Booking
- Cart
- Checkout

### 3. **صفحات کاربری** (3 صفحه)
- Profile
- Orders List & Detail

### 4. **صفحات احراز هویت** (5 صفحه)
- Login
- Register
- Forgot Password
- Reset Password
- Verify Email

### 5. **صفحات قانونی** (2 صفحه)
- Privacy
- Terms

### 6. **پنل مدیریتی** (1+ صفحه)
- Agent Panel (تمام صفحات)

---

## 💡 توصیه‌ها

### ✅ صفحاتی که باید Footer داشته باشند:

1. **صفحات محصولات** (اولویت بالا)
   - Tours List & Detail
   - Events List & Detail
   - Car Rentals List & Detail
   - دلیل: کاربران بعد از مشاهده محصولات نیاز به دسترسی به لینک‌های Footer دارند

2. **صفحات قانونی** (اولویت بالا)
   - Privacy
   - Terms
   - دلیل: این صفحات معمولاً از Footer قابل دسترسی هستند

3. **صفحات کاربری** (اولویت متوسط)
   - Profile
   - Orders
   - دلیل: بهبود تجربه کاربری

### ❌ صفحاتی که نباید Footer داشته باشند:

1. **صفحات احراز هویت**
   - Login, Register, Forgot Password, etc.
   - دلیل: تمرکز کاربر روی فرآیند احراز هویت

2. **صفحات فرآیند خرید**
   - Cart, Checkout
   - دلیل: جلوگیری از حواس‌پرتی در فرآیند خرید

3. **پنل مدیریتی**
   - Agent Panel
   - دلیل: UI متفاوت و مستقل

---

## 🔧 راه‌حل پیشنهادی

### گزینه 1: اضافه کردن Footer به AppWrapper
```tsx
// frontend/components/layout/AppWrapper.tsx
export default function AppWrapper({ children }: AppWrapperProps) {
  const pathname = usePathname();
  const isAgentPage = pathname?.includes('/agent');
  
  // صفحاتی که نباید Footer داشته باشند
  const noFooterPages = [
    '/login',
    '/register',
    '/forgot-password',
    '/reset-password',
    '/verify-email',
    '/cart',
    '/checkout'
  ];
  
  const shouldShowFooter = !isAgentPage && 
    !noFooterPages.some(page => pathname?.includes(page));

  if (isAgentPage) {
    return <>{children}</>;
  }

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      <main className="flex-1">{children}</main>
      {shouldShowFooter && <Footer />}
      <SupportButton />
    </div>
  );
}
```

### گزینه 2: اضافه کردن Footer به هر صفحه به صورت جداگانه
- مزیت: کنترل دقیق‌تر
- معایب: تکرار کد، نگهداری سخت‌تر

---

## 📝 نتیجه‌گیری

**وضعیت فعلی:**
- تنها 5 صفحه از 25+ صفحه Footer دارند
- اکثر صفحات محصولات و قانونی Footer ندارند

**اقدام پیشنهادی:**
1. اضافه کردن Footer به AppWrapper با لیست استثناها
2. اضافه کردن Footer به صفحات محصولات (Tours, Events, Car Rentals)
3. اضافه کردن Footer به صفحات قانونی (Privacy, Terms)
4. حفظ عدم نمایش Footer در صفحات احراز هویت و فرآیند خرید

---

**تاریخ تحلیل**: نوامبر 2024  
**نسخه**: 1.0
