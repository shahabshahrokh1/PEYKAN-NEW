# 📚 Multilingual Test Data Guide for All Apps

## 🎯 Purpose
This command creates **3-language** test data (English, Persian, Turkish) for all apps in the project.

---

## 📦 Supported Apps

### 1️⃣ **Shared**
- NavigationMenu
- FooterLink
- FAQ
- SupportFAQ
- SiteSettings
- ContactInfo
- SocialMedia
- Testimonial

### 2️⃣ **Tours**
- TourCategory
- Tour
- TourItinerary
- TourReview

### 3️⃣ **Events**
- EventCategory
- Venue
- Event

### 4️⃣ **Car Rentals**
- CarRentalCategory
- CarRentalLocation
- CarRental

### 5️⃣ **Transfers**
- TransferLocation
- TransferVehicleType
- TransferRoute

---

## 🚀 Usage

### Create data for all apps:
```bash
python manage.py create_all_test_data
```

### Create data for specific app:
```bash
# Shared only
python manage.py create_all_test_data --app shared

# Tours only
python manage.py create_all_test_data --app tours

# Events only
python manage.py create_all_test_data --app events

# Car Rentals only
python manage.py create_all_test_data --app car_rentals

# Transfers only
python manage.py create_all_test_data --app transfers
```

---

## 🧪 Testing Created Data

### Run test script:
```bash
python test_all_multilingual_data.py
```

### Sample output:
```
🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 
MULTILINGUAL DATA TEST - ALL APPS
Testing: English (EN), Persian (FA), Turkish (TR)
🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 🌐 

============================================================
TESTING SHARED APP DATA
============================================================

📋 Navigation Menu:
  [EN] Tours
  [FA] تورها
  [TR] Turlar

❓ FAQ:
  [EN] How do I book a tour?
  [FA] چگونه تور رزرو کنم؟
  [TR] Nasıl tur rezervasyonu yapabilirim?
```

---

## 📊 Created Data

### For each app:
- ✅ **1-3 sample records** with real content
- ✅ **3 complete languages**: English, Persian, Turkish
- ✅ **Proper relationships** between models
- ✅ **Valid and usable** data

---

## 🔍 Check in Admin Panel

### 1. Login to Admin:
```
http://localhost:8000/admin/
```

### 2. Select model:
- Go to any app (e.g., Tours → Tour Categories)

### 3. View language tabs:
- In edit page, you'll see **English**, **فارسی**, **Türkçe** tabs
- Click each tab to see content in that language

---

## 🌐 API Testing

### Get data in specific language:

```bash
# English (default)
curl http://localhost:8000/api/tours/categories/

# Persian
curl http://localhost:8000/api/tours/categories/?language=fa

# Turkish
curl http://localhost:8000/api/tours/categories/?language=tr
```

---

## ⚙️ Configuration

### Supported languages in `settings.py`:
```python
PARLER_LANGUAGES = {
    None: (
        {'code': 'en'},  # English
        {'code': 'fa'},  # Persian (Farsi)
        {'code': 'tr'},  # Turkish
    ),
    'default': {
        'fallbacks': ['en'],
        'hide_untranslated': False,
    }
}
```

---

## 🎨 Sample Created Data

### Shared - Navigation Menu:
| Language | Title |
|----------|-------|
| EN | Tours |
| FA | تورها |
| TR | Turlar |

### Tours - Tour:
| Language | Title | Short Description |
|----------|-------|-------------------|
| EN | Istanbul Old City Tour | Visit the historic heart of Istanbul |
| FA | تور شهر قدیمی استانبول | بازدید از قلب تاریخی استانبول |
| TR | İstanbul Eski Şehir Turu | İstanbul'un tarihi kalbini ziyaret edin |

### Events - Venue:
| Language | Name | Address |
|----------|------|---------|
| EN | Istanbul Concert Hall | Taksim Square, Istanbul |
| FA | سالن کنسرت استانبول | میدان تکسیم، استانبول |
| TR | İstanbul Konser Salonu | Taksim Meydanı, İstanbul |

### Car Rentals - Category:
| Language | Name | Description |
|----------|------|-------------|
| EN | Economy | Affordable and fuel-efficient cars |
| FA | اقتصادی | خودروهای مقرون به صرفه و کم مصرف |
| TR | Ekonomi | Uygun fiyatlı ve yakıt tasarruflu arabalar |

### Transfers - Location:
| Language | Name | Description |
|----------|------|-------------|
| EN | Taksim Square | Central Istanbul landmark |
| FA | میدان تکسیم | نقطه مرکزی استانبول |
| TR | Taksim Meydanı | İstanbul merkez noktası |

---

## 🔧 Troubleshooting

### Issue: Data not created
```bash
# Check migrations
python manage.py showmigrations

# Run pending migrations
python manage.py migrate
```

### Issue: Import error
```bash
# Reinstall packages
pip install -r requirements.txt
```

### Issue: Language tabs not showing
- Make sure `django-parler` is installed
- Check `PARLER_LANGUAGES` is configured in settings

---

## 📝 Important Notes

1. ✅ **Before running**: Make sure migrations are applied
2. ✅ **Existing data**: Command doesn't delete existing data
3. ✅ **Local testing**: Use only in development environment
4. ✅ **Production**: Use real data in production

---

## 🎉 Result

After running this command:
- ✅ Test data created for **5 apps**
- ✅ Each data in **3 complete languages**
- ✅ Admin Panel and API fully functional
- ✅ Ready for development and testing

---

## 📋 Command Summary

| Command | Description |
|---------|-------------|
| `create_all_test_data` | Create data for all apps |
| `create_all_test_data --app shared` | Create Shared data only |
| `create_all_test_data --app tours` | Create Tours data only |
| `create_all_test_data --app events` | Create Events data only |
| `create_all_test_data --app car_rentals` | Create Car Rentals data only |
| `create_all_test_data --app transfers` | Create Transfers data only |

---

## 🔗 Related Files

- **Command**: `backend/peykan/management/commands/create_all_test_data.py`
- **Test Script**: `backend/test_all_multilingual_data.py`
- **Persian Guide**: `backend/راهنمای_داده_تستی_همه_اپ_ها.md`

---

**Created**: 2024  
**Version**: 1.0  
**Status**: ✅ Ready to use
