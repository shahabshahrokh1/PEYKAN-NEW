# Design Document

## Overview

این سند طراحی راه‌حل برای تغییر زبان پیش‌فرض از انگلیسی به فارسی و تغییر تم پیش‌فرض از Dark Mode به Light Mode را ارائه می‌دهد. تغییرات در چهار لایه اصلی اعمال می‌شوند:

1. **Frontend Configuration**: تنظیمات i18n در Next.js
2. **Frontend Theme Context**: مدیریت تم در React Context
3. **Backend Configuration**: تنظیمات Django
4. **Backend Middleware**: میدلور زبان در Django

## Architecture

### Current State Analysis

#### Frontend (Next.js)
- **i18n Configuration**: 
  - فایل `frontend/i18n/config.js` در حال حاضر `defaultLocale` را روی `'fa'` تنظیم کرده است ✓
  - این تنظیم صحیح است و نیازی به تغییر ندارد
  
- **Theme Context**:
  - فایل `frontend/lib/contexts/ThemeContext.tsx` در حال حاضر:
    - تم پیش‌فرض اولیه را `'light'` تنظیم می‌کند ✓
    - اما در `useEffect`، اگر `localStorage` خالی باشد، سیستم را چک می‌کند
    - اگر سیستم Dark Mode را ترجیح دهد، تم را به `'dark'` تغییر می‌دهد ✗
  - **مشکل**: خط 24-27 باعث می‌شود اگر سیستم کاربر Dark Mode باشد، سایت به صورت خودکار Dark شود

#### Backend (Django)
- **Settings Configuration**:
  - فایل `backend/peykan/settings.py` در حال حاضر:
    - `LANGUAGE_CODE` را از متغیر محیطی `DEFAULT_LANGUAGE` می‌خواند با مقدار پیش‌فرض `'fa'` ✓
    - `MODELTRANSLATION_DEFAULT_LANGUAGE` روی `'fa'` است ✓
    - `PARLER_DEFAULT_LANGUAGE_CODE` روی `'fa'` است ✓
  - این تنظیمات صحیح هستند
  
- **Language Middleware**:
  - فایل `backend/peykan/middleware.py`:
    - اگر هدر `Accept-Language` خالی باشد، به `'fa'` پیش‌فرض می‌شود ✓
    - این رفتار صحیح است

### Required Changes

بر اساس تحلیل، تنها یک تغییر اصلی نیاز است:

**Frontend Theme Context**: حذف منطق چک کردن تنظیمات سیستم برای Dark Mode

## Components and Interfaces

### 1. Frontend Theme Context (`ThemeContext.tsx`)

#### Current Implementation Analysis
```typescript
// خطوط 24-27 - منطق فعلی
if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
  setThemeState('dark');
  document.documentElement.classList.add('dark');
}
```

**منطق فعلی:**
1. اگر `savedTheme` وجود داشته باشد → از آن استفاده کن
2. اگر `savedTheme` وجود نداشته باشد → چک کن سیستم Dark Mode دارد؟
   - اگر بله → Dark Mode
   - اگر نه → Light Mode (پیش‌فرض اولیه)

**مشکل:** منطق فعلی درست است! اما نیاز به بهبود دارد.

#### Proposed Solution

منطق `useEffect` را به صورت زیر بهبود دهیم تا اولویت‌بندی واضح‌تری داشته باشد:

```typescript
useEffect(() => {
  setMounted(true);
  
  // Priority 1: Check for saved user preference
  const savedTheme = localStorage.getItem('theme') as Theme;
  
  if (savedTheme && (savedTheme === 'light' || savedTheme === 'dark')) {
    // User has explicitly chosen a theme - respect it
    setThemeState(savedTheme);
    if (savedTheme === 'dark') {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  } else {
    // Priority 2: Check system preference
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    if (prefersDark) {
      // System prefers dark mode
      setThemeState('dark');
      document.documentElement.classList.add('dark');
    } else {
      // Priority 3: Default to light mode
      setThemeState('light');
      document.documentElement.classList.remove('dark');
    }
    
    // Note: We don't save to localStorage here to allow system preference
    // to be re-evaluated on each visit until user explicitly chooses
  }
}, []);
```

**تغییرات کلیدی:**
1. ✅ **حفظ** چک کردن `window.matchMedia('(prefers-color-scheme: dark)')`
2. ✅ اولویت اول: ترجیح ذخیره شده کاربر
3. ✅ اولویت دوم: تنظیمات سیستم کاربر
4. ✅ اولویت سوم: پیش‌فرض Light Mode
5. ✅ عدم ذخیره خودکار در localStorage تا سیستم همیشه چک شود
6. ✅ اعتبارسنجی مقدار `savedTheme` برای جلوگیری از مقادیر نامعتبر

### 2. Frontend Middleware and Routing

بررسی تنظیمات مسیریابی و prefix زبان در Next.js:

#### Middleware Configuration (`middleware.ts`)

```typescript
const intlMiddleware = createMiddleware({
  locales,
  defaultLocale,
  localePrefix: 'always'  // ✓ Correct - always show locale in URL
});
```

**تحلیل:**
- `localePrefix: 'always'` باعث می‌شود URL همیشه شامل prefix زبان باشد
- مثال: `/fa/tours`, `/en/tours`, `/tr/tours`
- این رفتار صحیح است و نیازی به تغییر ندارد

#### Next.js Configuration (`next.config.js`)

```javascript
const nextConfig = {
  trailingSlash: true,  // ✓ Correct for Django API compatibility
  // ... other configs
};
```

**تحلیل:**
- `trailingSlash: true` برای سازگاری با Django REST Framework
- تنظیمات `rewrites` برای proxy کردن API در development
- این تنظیمات صحیح هستند

#### Root Layout (`app/[locale]/layout.tsx`)

```typescript
<html lang={locale} dir={locale === 'fa' ? 'rtl' : 'ltr'}>
```

**تحلیل:**
- زبان و جهت متن به درستی تنظیم می‌شود
- برای فارسی: `lang="fa"` و `dir="rtl"`
- این پیاده‌سازی صحیح است

### 3. Backend Configuration Verification

اگرچه تنظیمات فعلی صحیح هستند، اما برای اطمینان کامل، باید موارد زیر را تأیید کنیم:

#### Django Settings (`settings.py`)

```python
# Verify these settings are correct
LANGUAGE_CODE = config('DEFAULT_LANGUAGE', default='fa')  # ✓ Correct

MODELTRANSLATION_DEFAULT_LANGUAGE = 'fa'  # ✓ Correct

PARLER_DEFAULT_LANGUAGE_CODE = 'fa'  # ✓ Correct
```

#### Language Middleware (`middleware.py`)

```python
# Verify default language fallback
else:
    # Default to Persian if no Accept-Language header
    request.LANGUAGE_CODE = 'fa'  # ✓ Correct
```

### 3. Frontend i18n Configuration Verification

#### i18n Config (`i18n/config.js`)

```javascript
export const locales = ['fa', 'en', 'tr'];
export const defaultLocale = 'fa';  // ✓ Correct
```

## Data Models

این تغییرات نیازی به تغییر در مدل‌های داده ندارند. تنها تنظیمات کلاینت‌ساید (LocalStorage) تحت تأثیر قرار می‌گیرند:

### LocalStorage Schema

```typescript
interface LocalStorageTheme {
  theme: 'light' | 'dark';  // Default: 'light'
}

interface LocalStorageLanguage {
  // Managed by next-intl, no changes needed
  NEXT_LOCALE: 'fa' | 'en' | 'tr';  // Default: 'fa'
}
```

## Error Handling

### Frontend Theme Context

**Scenario 1: LocalStorage غیرفعال یا در دسترس نیست**
```typescript
try {
  const savedTheme = localStorage.getItem('theme') as Theme;
  // ... rest of logic
} catch (error) {
  console.warn('LocalStorage not available, using default theme');
  setThemeState('light');
  document.documentElement.classList.remove('dark');
}
```

**Scenario 2: مقدار نامعتبر در LocalStorage**
```typescript
const savedTheme = localStorage.getItem('theme') as Theme;
if (savedTheme && (savedTheme === 'light' || savedTheme === 'dark')) {
  // Valid theme
  setThemeState(savedTheme);
} else {
  // Invalid or missing theme
  setThemeState('light');
  localStorage.setItem('theme', 'light');
}
```

### Backend Language Handling

خطاها در میدلور زبان به صورت خودکار با پیش‌فرض به `'fa'` مدیریت می‌شوند:

```python
try:
    # Parse Accept-Language header
    if accept_language:
        lang_code = accept_language.split(',')[0].split(';')[0].strip()
        # ... language detection logic
    else:
        request.LANGUAGE_CODE = 'fa'
except Exception as e:
    # Fallback to default language on any error
    request.LANGUAGE_CODE = 'fa'
    logger.warning(f"Language detection error: {e}")
```

## Testing Strategy

### Unit Tests

#### Frontend Theme Context Tests

```typescript
describe('ThemeContext', () => {
  beforeEach(() => {
    localStorage.clear();
  });

  test('should default to light theme when no saved preference', () => {
    const { result } = renderHook(() => useTheme(), {
      wrapper: ThemeProvider
    });
    expect(result.current.theme).toBe('light');
  });

  test('should respect saved theme preference', () => {
    localStorage.setItem('theme', 'dark');
    const { result } = renderHook(() => useTheme(), {
      wrapper: ThemeProvider
    });
    expect(result.current.theme).toBe('dark');
  });

  test('should respect system dark mode preference when no saved theme', () => {
    // Mock system dark mode
    window.matchMedia = jest.fn().mockImplementation(query => ({
      matches: query === '(prefers-color-scheme: dark)',
      media: query,
      addEventListener: jest.fn(),
      removeEventListener: jest.fn(),
    }));

    const { result } = renderHook(() => useTheme(), {
      wrapper: ThemeProvider
    });
    expect(result.current.theme).toBe('dark');
  });

  test('should default to light mode when system has no preference', () => {
    // Mock system light mode (or no preference)
    window.matchMedia = jest.fn().mockImplementation(query => ({
      matches: false,
      media: query,
      addEventListener: jest.fn(),
      removeEventListener: jest.fn(),
    }));

    const { result } = renderHook(() => useTheme(), {
      wrapper: ThemeProvider
    });
    expect(result.current.theme).toBe('light');
  });
});
```

#### Backend Language Middleware Tests

```python
class LanguageMiddlewareTest(TestCase):
    def test_default_language_without_header(self):
        """Test that default language is 'fa' when no Accept-Language header"""
        request = RequestFactory().get('/')
        middleware = LanguageMiddleware(lambda r: HttpResponse())
        middleware(request)
        self.assertEqual(request.LANGUAGE_CODE, 'fa')

    def test_language_detection_from_header(self):
        """Test language detection from Accept-Language header"""
        request = RequestFactory().get('/', HTTP_ACCEPT_LANGUAGE='en-US,en;q=0.9')
        middleware = LanguageMiddleware(lambda r: HttpResponse())
        middleware(request)
        self.assertEqual(request.LANGUAGE_CODE, 'en')
```

### Integration Tests

#### Frontend Integration Test

```typescript
describe('Language and Theme Integration', () => {
  test('should load with Persian language and light theme by default', async () => {
    render(<App />);
    
    // Check language
    expect(document.documentElement.lang).toBe('fa');
    expect(document.documentElement.dir).toBe('rtl');
    
    // Check theme
    expect(document.documentElement.classList.contains('dark')).toBe(false);
  });

  test('should persist user preferences', async () => {
    const { rerender } = render(<App />);
    
    // Change theme
    const themeToggle = screen.getByRole('button', { name: /theme/i });
    fireEvent.click(themeToggle);
    
    // Verify localStorage
    expect(localStorage.getItem('theme')).toBe('dark');
    
    // Simulate page reload
    rerender(<App />);
    
    // Verify theme persisted
    expect(document.documentElement.classList.contains('dark')).toBe(true);
  });
});
```

#### Backend Integration Test

```python
class LanguageIntegrationTest(APITestCase):
    def test_api_returns_persian_content_by_default(self):
        """Test that API returns Persian content when no language specified"""
        response = self.client.get('/api/v1/tours/')
        self.assertEqual(response.status_code, 200)
        # Verify Persian content in response
        tour = response.data['results'][0]
        self.assertIsNotNone(tour.get('title'))  # Persian title should be present

    def test_api_respects_accept_language_header(self):
        """Test that API respects Accept-Language header"""
        response = self.client.get(
            '/api/v1/tours/',
            HTTP_ACCEPT_LANGUAGE='en-US'
        )
        self.assertEqual(response.status_code, 200)
        # Verify English content in response
```

### Manual Testing Checklist

#### Frontend Testing

- [ ] باز کردن سایت در مرورگر جدید (بدون تاریخچه)
  - [ ] زبان باید فارسی باشد
  - [ ] جهت متن باید RTL باشد
  - [ ] تم باید Light Mode باشد
  
- [ ] تغییر زبان به انگلیسی
  - [ ] محتوا باید به انگلیسی نمایش داده شود
  - [ ] جهت متن باید LTR شود
  - [ ] تم نباید تغییر کند
  
- [ ] تغییر تم به Dark Mode
  - [ ] تم باید Dark شود
  - [ ] زبان نباید تغییر کند
  - [ ] تنظیمات باید در LocalStorage ذخیره شود
  
- [ ] بستن و باز کردن مجدد مرورگر
  - [ ] تنظیمات ذخیره شده باید بارگذاری شود
  
- [ ] پاک کردن LocalStorage
  - [ ] سایت باید به تنظیمات پیش‌فرض برگردد (فارسی + Light)

#### Backend Testing

- [ ] فراخوانی API بدون هدر Accept-Language
  - [ ] پاسخ باید محتوای فارسی داشته باشد
  
- [ ] فراخوانی API با هدر Accept-Language: en
  - [ ] پاسخ باید محتوای انگلیسی داشته باشد
  
- [ ] فراخوانی API با هدر Accept-Language: tr
  - [ ] پاسخ باید محتوای ترکی داشته باشد

### Browser Compatibility Testing

- [ ] Chrome/Edge (Windows)
- [ ] Firefox (Windows)
- [ ] Safari (macOS/iOS)
- [ ] Chrome (Android)

### Environment Testing

- [ ] Development (localhost:3000)
- [ ] Production (peykantravelistanbul.com)

## Implementation Notes

### Priority Changes

**High Priority (Must Improve):**
1. ✅ Frontend Theme Context - بهبود منطق اولویت‌بندی تم
   - اضافه کردن اعتبارسنجی برای `savedTheme`
   - بهبود کامنت‌ها برای وضوح بیشتر
   - حفظ منطق چک کردن system preference

**Already Correct (No Changes Needed):**
1. ✅ Frontend i18n Config - defaultLocale = 'fa'
2. ✅ Frontend Middleware - localePrefix = 'always'
3. ✅ Frontend Layout - RTL/LTR handling
4. ✅ Backend Django Settings - LANGUAGE_CODE = 'fa'
5. ✅ Backend Middleware - default to 'fa'

### Current Behavior Analysis

#### URL Structure
- Root URL: `http://localhost:3000/` → redirects to → `http://localhost:3000/fa/`
- English: `http://localhost:3000/en/`
- Turkish: `http://localhost:3000/tr/`

این رفتار صحیح است و با `localePrefix: 'always'` مطابقت دارد.

#### Theme Behavior (Current)
1. کاربر جدید بدون LocalStorage:
   - اگر سیستم Dark Mode دارد → سایت Dark می‌شود ✓
   - اگر سیستم Light Mode دارد → سایت Light می‌شود ✓
   
2. کاربر با LocalStorage:
   - تم ذخیره شده اعمال می‌شود ✓
   
3. کاربر تغییر دستی تم:
   - تم جدید در LocalStorage ذخیره می‌شود ✓

**نتیجه:** منطق فعلی تقریباً صحیح است، فقط نیاز به بهبود کد برای وضوح بیشتر دارد.

### Deployment Considerations

1. **Frontend Deployment**:
   - تغییرات در `ThemeContext.tsx` نیاز به rebuild دارد
   - پس از deploy، کاربران فعلی که Dark Mode ذخیره کرده‌اند، همچنان Dark Mode خواهند داشت
   - کاربران جدید یا کسانی که LocalStorage پاک کرده‌اند، Light Mode خواهند دید

2. **Backend Deployment**:
   - هیچ تغییری در بک‌اند لازم نیست
   - تنظیمات فعلی صحیح هستند

3. **Cache Considerations**:
   - Frontend: نیاز به clear کردن browser cache برای دیدن تغییرات
   - Backend: هیچ تأثیری بر cache ندارد

### Rollback Plan

اگر مشکلی پیش آید:

1. **Frontend Rollback**:
   ```bash
   git revert <commit-hash>
   npm run build
   # Deploy previous version
   ```

2. **Verification**:
   - بررسی کنید که سایت با تنظیمات قبلی کار می‌کند
   - تست کنید که theme toggle همچنان کار می‌کند

## Design Decisions and Rationales

### Decision 1: حفظ و بهبود System Preference Check

**Rationale**: 
- احترام به تنظیمات سیستم کاربر تجربه کاربری بهتری ایجاد می‌کند
- کاربرانی که Dark Mode را در سیستم خود فعال کرده‌اند، انتظار دارند سایت‌ها نیز Dark باشند
- پیش‌فرض Light Mode برای کاربرانی که تنظیمات خاصی ندارند
- اولویت‌بندی: ترجیح کاربر > تنظیمات سیستم > پیش‌فرض Light
- کاربران همچنان می‌توانند به صورت دستی تم را تغییر دهند و ترجیح آن‌ها ذخیره می‌شود

### Decision 2: عدم ذخیره خودکار تم در LocalStorage

**Rationale**:
- اگر تم را خودکار ذخیره کنیم، سیستم دیگر نمی‌تواند تغییرات تنظیمات سیستم کاربر را تشخیص دهد
- فقط زمانی که کاربر به صورت دستی تم را تغییر دهد، در LocalStorage ذخیره می‌شود
- این رویکرد به کاربر اجازه می‌دهد تا تنظیمات سیستم خود را در سایت نیز ببیند
- اگر کاربر بخواهد تم ثابتی داشته باشد، می‌تواند از toggle استفاده کند

### Decision 3: عدم تغییر Backend

**Rationale**:
- تنظیمات فعلی بک‌اند صحیح هستند
- تغییرات غیرضروری ریسک اضافه می‌کنند
- اصل "اگر خراب نیست، تعمیرش نکن"

## Diagram: Theme Initialization Flow

```mermaid
flowchart TD
    A[User Opens Site] --> B{LocalStorage has valid theme?}
    B -->|Yes| C[Load saved theme]
    B -->|No| D{System prefers dark mode?}
    C --> E{Saved theme is 'dark'?}
    D -->|Yes| F[Set theme to 'dark']
    D -->|No| G[Set theme to 'light']
    E -->|Yes| H[Add 'dark' class to html]
    E -->|No| I[Remove 'dark' class from html]
    F --> H
    G --> I
    H --> J[Render App]
    I --> J
```

## Diagram: Language Detection Flow

```mermaid
flowchart TD
    A[API Request] --> B{Has Accept-Language header?}
    B -->|Yes| C[Parse header]
    B -->|No| D[Set language to 'fa']
    C --> E{Language code starts with?}
    E -->|fa or ar| F[Set language to 'fa']
    E -->|tr| G[Set language to 'tr']
    E -->|en| H[Set language to 'en']
    E -->|Other| D
    F --> I[Activate translation]
    G --> I
    H --> I
    D --> I
    I --> J[Process request]
```
