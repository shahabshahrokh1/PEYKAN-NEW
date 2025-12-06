# Theme and Language System

## Overview

The Peykan Travel Istanbul platform supports multiple languages (Persian, English, Turkish) and theme modes (Light, Dark) with intelligent defaults and user preference management.

## Default Settings

### Language
- **Default Language**: Persian (فارسی / `fa`)
- **Supported Languages**: Persian (`fa`), English (`en`), Turkish (`tr`)
- **URL Structure**: Language prefix is always included in URLs (e.g., `/fa/tours`, `/en/tours`)

### Theme
- **Default Theme**: Light Mode
- **Priority Order**:
  1. User's saved preference (stored in browser LocalStorage)
  2. System color scheme preference (respects OS dark mode setting)
  3. Default to Light Mode

## Language System

### Frontend Configuration

The frontend uses `next-intl` for internationalization with the following configuration:

**File**: `frontend/i18n/config.js`
```javascript
export const locales = ['fa', 'en', 'tr'];
export const defaultLocale = 'fa';  // Persian is default
```

**File**: `frontend/middleware.ts`
```typescript
const intlMiddleware = createMiddleware({
  locales,
  defaultLocale,
  localePrefix: 'always'  // Always show language in URL
});
```

### Backend Configuration

The backend Django application is configured to default to Persian:

**File**: `backend/peykan/settings.py`
```python
LANGUAGE_CODE = config('DEFAULT_LANGUAGE', default='fa')
MODELTRANSLATION_DEFAULT_LANGUAGE = 'fa'
PARLER_DEFAULT_LANGUAGE_CODE = 'fa'
```

**File**: `backend/peykan/middleware.py`
- Reads `Accept-Language` header from requests
- Falls back to Persian (`fa`) if no language header is provided
- Activates the appropriate Django translation

### How Language Selection Works

1. **First Visit**: User is redirected to `/fa/` (Persian)
2. **Language Switch**: User can switch language using the language selector
3. **Persistence**: Selected language is stored in the URL and browser
4. **API Calls**: Frontend sends `Accept-Language` header matching current locale

### RTL/LTR Support

The platform automatically handles text direction:

**File**: `frontend/app/[locale]/layout.tsx`
```typescript
<html lang={locale} dir={locale === 'fa' ? 'rtl' : 'ltr'}>
```

- **Persian**: Right-to-Left (RTL)
- **English**: Left-to-Right (LTR)
- **Turkish**: Left-to-Right (LTR)

## Theme System

### Theme Context

The theme system is managed by React Context API:

**File**: `frontend/lib/contexts/ThemeContext.tsx`

### Theme Priority Logic

```
┌─────────────────────────────────────┐
│  User Opens Application             │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│  Check LocalStorage for saved theme │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │             │
        ▼             ▼
   Has Saved      No Saved
   Preference     Preference
        │             │
        │             ▼
        │      ┌──────────────────┐
        │      │ Check System     │
        │      │ Color Preference │
        │      └─────┬────────────┘
        │            │
        │     ┌──────┴──────┐
        │     │             │
        │     ▼             ▼
        │  Dark Mode    Light Mode
        │  Preferred    or No Pref
        │     │             │
        │     ▼             ▼
        │  Set Dark     Set Light
        │     │             │
        └─────┴─────────────┘
                │
                ▼
        ┌───────────────┐
        │  Apply Theme  │
        └───────────────┘
```

### Theme Implementation Details

#### 1. Saved User Preference (Highest Priority)

When a user manually toggles the theme, their choice is saved to LocalStorage:

```typescript
const toggleTheme = () => {
  const newTheme = theme === 'light' ? 'dark' : 'light';
  setThemeState(newTheme);
  localStorage.setItem('theme', newTheme);
  // Update DOM
};
```

This preference persists across browser sessions and takes precedence over system settings.

#### 2. System Color Scheme Preference

If no saved preference exists, the system checks the OS/browser dark mode setting:

```typescript
const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
if (prefersDark) {
  setThemeState('dark');
  document.documentElement.classList.add('dark');
}
```

This respects user's system-wide theme preference.

#### 3. Default Light Mode

If no saved preference exists and system has no dark mode preference, defaults to Light Mode:

```typescript
else {
  setThemeState('light');
  document.documentElement.classList.remove('dark');
}
```

### Theme Toggle Component

Users can manually switch themes using the theme toggle button in the navigation:

**Location**: Header/Navigation bar
**Behavior**: 
- Toggles between Light and Dark mode
- Saves preference to LocalStorage
- Updates immediately without page reload

### CSS Implementation

The theme system uses Tailwind CSS dark mode with class strategy:

**File**: `frontend/tailwind.config.ts`
```typescript
module.exports = {
  darkMode: 'class',  // Uses .dark class on html element
  // ...
}
```

Components use Tailwind's dark mode variants:
```tsx
<div className="bg-white dark:bg-gray-900 text-gray-900 dark:text-white">
  Content
</div>
```

## User Preference Persistence

### LocalStorage Schema

```typescript
// Theme preference
localStorage.setItem('theme', 'light' | 'dark');

// Language preference (managed by next-intl)
// Stored in URL and browser history
```

### Clearing Preferences

When users clear browser data or use incognito mode:
1. Language: Defaults to Persian (`fa`)
2. Theme: Checks system preference, then defaults to Light Mode

## Testing the System

### Manual Testing Checklist

#### Language Testing
- [ ] Open site in fresh browser → Should show Persian content
- [ ] URL should be `/fa/`
- [ ] Text direction should be RTL
- [ ] Switch to English → URL changes to `/en/`, direction to LTR
- [ ] Switch to Turkish → URL changes to `/tr/`, direction to LTR
- [ ] Refresh page → Language should persist

#### Theme Testing
- [ ] Open site in fresh browser with Light OS theme → Should show Light Mode
- [ ] Open site in fresh browser with Dark OS theme → Should show Dark Mode
- [ ] Toggle theme manually → Should save preference
- [ ] Refresh page → Theme preference should persist
- [ ] Clear LocalStorage → Should respect OS theme again
- [ ] Clear LocalStorage with no OS preference → Should default to Light

### Browser Compatibility

Tested and working on:
- ✅ Chrome/Edge (Windows, macOS, Android)
- ✅ Firefox (Windows, macOS)
- ✅ Safari (macOS, iOS)

## API Integration

### Language Headers

Frontend automatically sends language headers with API requests:

```typescript
headers: {
  'Accept-Language': locale,  // 'fa', 'en', or 'tr'
}
```

Backend middleware processes these headers and returns translated content.

### API Response Format

API responses include translated fields based on the `Accept-Language` header:

```json
{
  "id": 1,
  "title": "تور استانبول",  // Persian when Accept-Language: fa
  "description": "...",
  // ...
}
```

## Development Guidelines

### Adding New Translations

1. **Frontend**: Add translations to `frontend/messages/{locale}.json`
2. **Backend**: Use Django's translation system with `gettext_lazy`
3. **Models**: Use `django-parler` or `django-modeltranslation` for model translations

### Adding Theme-Aware Components

Use Tailwind's dark mode variants:

```tsx
<div className="bg-white dark:bg-gray-900">
  <h1 className="text-gray-900 dark:text-white">Title</h1>
  <p className="text-gray-600 dark:text-gray-300">Content</p>
</div>
```

### Accessing Theme in Components

```tsx
import { useTheme } from '@/lib/contexts/ThemeContext';

function MyComponent() {
  const { theme, toggleTheme } = useTheme();
  
  return (
    <button onClick={toggleTheme}>
      Current theme: {theme}
    </button>
  );
}
```

### Accessing Locale in Components

```tsx
import { useLocale } from 'next-intl';

function MyComponent() {
  const locale = useLocale();  // 'fa', 'en', or 'tr'
  
  return <div>Current language: {locale}</div>;
}
```

## Troubleshooting

### Theme Not Persisting

**Problem**: Theme resets on page reload

**Solution**: 
1. Check browser LocalStorage is enabled
2. Verify no browser extensions are clearing storage
3. Check console for errors in ThemeContext

### Wrong Language on First Visit

**Problem**: Site shows English instead of Persian

**Solution**:
1. Check `frontend/i18n/config.js` has `defaultLocale: 'fa'`
2. Verify middleware is properly configured
3. Clear browser cache and try again

### Dark Mode Not Working

**Problem**: Dark mode toggle doesn't work

**Solution**:
1. Check Tailwind config has `darkMode: 'class'`
2. Verify `dark` class is being added to `<html>` element
3. Check CSS includes dark mode variants

### API Returns Wrong Language

**Problem**: API returns English content when expecting Persian

**Solution**:
1. Check `Accept-Language` header is being sent
2. Verify backend middleware is processing the header
3. Check Django `LANGUAGE_CODE` setting is `'fa'`

## Related Documentation

- [Smart RTL Detection](./SMART_RTL_DETECTION.md)
- [Quick Start Guide](../setup/QUICK_START.md)
- [Development Commands](../development/COMMANDS_CHEATSHEET.md)

## Change History

### 2024-11 - Theme Priority Improvement
- Improved theme initialization logic for better clarity
- Added validation for LocalStorage theme values
- Enhanced documentation and code comments
- Maintained system preference checking for better UX

### Initial Implementation
- Set Persian as default language
- Implemented theme system with Light Mode default
- Added RTL/LTR support
- Integrated multi-language API support
