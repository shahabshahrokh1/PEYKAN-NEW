"""
Management command to create multilingual test data for all apps.
Creates sample data in 3 languages: English, Persian (Farsi), and Turkish.

Usage:
    python manage.py create_all_test_data
    python manage.py create_all_test_data --app tours
    python manage.py create_all_test_data --app events
    python manage.py create_all_test_data --app car_rentals
    python manage.py create_all_test_data --app transfers
    python manage.py create_all_test_data --app shared
"""

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from datetime import timedelta
import random


class Command(BaseCommand):
    help = 'Create multilingual test data for all apps (EN, FA, TR)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--app',
            type=str,
            help='Specific app to create data for (tours, events, car_rentals, transfers, shared)',
        )

    def handle(self, *args, **options):
        app_name = options.get('app')
        
        if app_name:
            self.stdout.write(f'Creating test data for {app_name}...')
            self.create_app_data(app_name)
        else:
            self.stdout.write('Creating test data for all apps...')
            apps = ['shared', 'tours', 'events', 'car_rentals', 'transfers']
            for app in apps:
                self.create_app_data(app)
        
        self.stdout.write(self.style.SUCCESS('✅ All test data created successfully!'))

    def create_app_data(self, app_name):
        """Create test data for specific app."""
        try:
            if app_name == 'shared':
                self.create_shared_data()
            elif app_name == 'tours':
                self.create_tours_data()
            elif app_name == 'events':
                self.create_events_data()
            elif app_name == 'car_rentals':
                self.create_car_rentals_data()
            elif app_name == 'transfers':
                self.create_transfers_data()
            else:
                self.stdout.write(self.style.ERROR(f'Unknown app: {app_name}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error creating {app_name} data: {str(e)}'))

    @transaction.atomic
    def create_shared_data(self):
        """Create shared app test data."""
        from shared.models import (
            NavigationMenu, Footer, FooterLink, FAQ, FAQCategory, SupportFAQ,
            SiteSettings, ContactInfo, StaticPage, HeroSlider, Banner
        )
        
        self.stdout.write('  Creating Shared data...')
        
        # Footer (singleton)
        if not Footer.objects.exists():
            footer = Footer.objects.create(
                default_phone='+90 555 123 4567',
                default_email='info@plusistanbul.com',
                whatsapp_number='+90 555 123 4567',
                is_active=True
            )
            footer.set_current_language('en')
            footer.company_name = 'Plus Istanbul'
            footer.company_description = 'Your trusted travel partner in Istanbul'
            footer.copyright_text = '© 2024 Plus Istanbul. All rights reserved.'
            footer.newsletter_title = 'Subscribe to Newsletter'
            footer.newsletter_description = 'Get exclusive deals and travel tips'
            footer.save()
            footer.set_current_language('fa')
            footer.company_name = 'پلاس استانبول'
            footer.company_description = 'شریک مطمئن سفر شما در استانبول'
            footer.copyright_text = '© 2024 پلاس استانبول. تمامی حقوق محفوظ است.'
            footer.newsletter_title = 'عضویت در خبرنامه'
            footer.newsletter_description = 'دریافت پیشنهادات ویژه و نکات سفر'
            footer.save()
            footer.set_current_language('tr')
            footer.company_name = 'Plus İstanbul'
            footer.company_description = 'İstanbul\'da güvenilir seyahat ortağınız'
            footer.copyright_text = '© 2024 Plus İstanbul. Tüm hakları saklıdır.'
            footer.newsletter_title = 'Bültene Abone Ol'
            footer.newsletter_description = 'Özel fırsatlar ve seyahat ipuçları alın'
            footer.save()
            self.stdout.write('    ✓ Footer created')
        else:
            footer = Footer.objects.first()
        
        # Navigation Menu
        if NavigationMenu.objects.count() < 3:
            menus = [
                {'url': '/tours/', 'order': 1, 'slug': 'tours', 'en': 'Tours', 'fa': 'تورها', 'tr': 'Turlar'},
                {'url': '/events/', 'order': 2, 'slug': 'events', 'en': 'Events', 'fa': 'رویدادها', 'tr': 'Etkinlikler'},
                {'url': '/transfers/', 'order': 3, 'slug': 'transfers', 'en': 'Transfers', 'fa': 'ترانسفر', 'tr': 'Transferler'},
            ]
            for menu_data in menus:
                if not NavigationMenu.objects.filter(slug=menu_data['slug']).exists():
                    nav = NavigationMenu.objects.create(
                        url=menu_data['url'],
                        slug=menu_data['slug'],
                        order=menu_data['order'],
                        is_active=True
                    )
                    nav.set_current_language('en')
                    nav.label = menu_data['en']
                    nav.save()
                    nav.set_current_language('fa')
                    nav.label = menu_data['fa']
                    nav.save()
                    nav.set_current_language('tr')
                    nav.label = menu_data['tr']
                    nav.save()
            self.stdout.write('    ✓ Navigation Menus created (3)')
        
        # Footer Links
        if FooterLink.objects.count() < 3:
            links = [
                {'url': '/about/', 'order': 1, 'slug': 'about-us', 'en': 'About Us', 'fa': 'درباره ما', 'tr': 'Hakkımızda'},
                {'url': '/contact/', 'order': 2, 'slug': 'contact', 'en': 'Contact', 'fa': 'تماس با ما', 'tr': 'İletişim'},
                {'url': '/privacy/', 'order': 3, 'slug': 'privacy-policy', 'en': 'Privacy Policy', 'fa': 'حریم خصوصی', 'tr': 'Gizlilik Politikası'},
            ]
            for link_data in links:
                # Check if already exists
                if not FooterLink.objects.filter(slug=link_data['slug']).exists():
                    link = FooterLink.objects.create(
                        footer=footer,
                        url=link_data['url'],
                        slug=link_data['slug'],
                        order=link_data['order'],
                        link_type='internal',
                        is_active=True
                    )
                    link.set_current_language('en')
                    link.label = link_data['en']
                    link.save()
                    link.set_current_language('fa')
                    link.label = link_data['fa']
                    link.save()
                    link.set_current_language('tr')
                    link.label = link_data['tr']
                    link.save()
            self.stdout.write('    ✓ Footer Links created (3)')
        
        # FAQ Category
        if not FAQCategory.objects.exists():
            category = FAQCategory.objects.create(order=1, is_active=True)
            category.set_current_language('en')
            category.name = 'General Questions'
            category.description = 'Common questions about our services'
            category.save()
            category.set_current_language('fa')
            category.name = 'سوالات عمومی'
            category.description = 'سوالات رایج درباره خدمات ما'
            category.save()
            category.set_current_language('tr')
            category.name = 'Genel Sorular'
            category.description = 'Hizmetlerimiz hakkında sık sorulan sorular'
            category.save()
            self.stdout.write('    ✓ FAQ Category created')
            
            # FAQ
            faq = FAQ.objects.create(category=category, order=1, is_active=True)
            faq.set_current_language('en')
            faq.question = 'How do I book a tour?'
            faq.answer = 'You can book a tour through our website or contact us directly.'
            faq.save()
            faq.set_current_language('fa')
            faq.question = 'چگونه تور رزرو کنم؟'
            faq.answer = 'می‌توانید از طریق وب‌سایت یا تماس مستقیم با ما تور رزرو کنید.'
            faq.save()
            faq.set_current_language('tr')
            faq.question = 'Nasıl tur rezervasyonu yapabilirim?'
            faq.answer = 'Web sitemiz üzerinden veya doğrudan bizimle iletişime geçerek tur rezervasyonu yapabilirsiniz.'
            faq.save()
            self.stdout.write('    ✓ FAQ created')
        
        # Support FAQ
        if not SupportFAQ.objects.exists():
            support = SupportFAQ.objects.create(order=1, is_active=True)
            support.set_current_language('en')
            support.question = 'What is your cancellation policy?'
            support.answer = 'Free cancellation up to 24 hours before the tour.'
            support.save()
            support.set_current_language('fa')
            support.question = 'سیاست لغو شما چیست؟'
            support.answer = 'لغو رایگان تا 24 ساعت قبل از تور.'
            support.save()
            support.set_current_language('tr')
            support.question = 'İptal politikanız nedir?'
            support.answer = 'Turdan 24 saat öncesine kadar ücretsiz iptal.'
            support.save()
            self.stdout.write('    ✓ Support FAQ created')
        
        # Contact Info
        if not ContactInfo.objects.exists():
            contact = ContactInfo.objects.create(
                phone='+90 555 123 4567',
                email='info@plusistanbul.com',
                whatsapp='+90 555 123 4567',
                is_active=True
            )
            contact.set_current_language('en')
            contact.address = 'Taksim Square, Istanbul, Turkey'
            contact.working_hours = 'Monday-Friday: 9:00-18:00'
            contact.save()
            contact.set_current_language('fa')
            contact.address = 'میدان تکسیم، استانبول، ترکیه'
            contact.working_hours = 'دوشنبه-جمعه: 9:00-18:00'
            contact.save()
            contact.set_current_language('tr')
            contact.address = 'Taksim Meydanı, İstanbul, Türkiye'
            contact.working_hours = 'Pazartesi-Cuma: 9:00-18:00'
            contact.save()
            self.stdout.write('    ✓ Contact Info created')
        
        # Site Settings
        if not SiteSettings.objects.exists():
            settings = SiteSettings.objects.create(
                site_email='info@plusistanbul.com',
                site_phone='+90 555 123 4567',
                is_active=True
            )
            settings.set_current_language('en')
            settings.site_name = 'Plus Istanbul'
            settings.site_description = 'Your trusted travel partner in Istanbul'
            settings.save()
            settings.set_current_language('fa')
            settings.site_name = 'پلاس استانبول'
            settings.site_description = 'شریک مطمئن سفر شما در استانبول'
            settings.save()
            settings.set_current_language('tr')
            settings.site_name = 'Plus İstanbul'
            settings.site_description = 'İstanbul\'da güvenilir seyahat ortağınız'
            settings.save()
            self.stdout.write('    ✓ Site Settings created')
        
        # Static Page
        if not StaticPage.objects.filter(page_type='about').exists():
            page = StaticPage.objects.create(page_type='about', is_active=True)
            page.set_current_language('en')
            page.title = 'About Us'
            page.content = 'We are a leading travel company in Istanbul.'
            page.save()
            page.set_current_language('fa')
            page.title = 'درباره ما'
            page.content = 'ما یک شرکت پیشرو گردشگری در استانبول هستیم.'
            page.save()
            page.set_current_language('tr')
            page.title = 'Hakkımızda'
            page.content = 'İstanbul\'da önde gelen bir seyahat şirketiyiz.'
            page.save()
            self.stdout.write('    ✓ Static Page (About) created')

    @transaction.atomic
    def create_tours_data(self):
        """Create tours app test data."""
        from tours.models import Tour, TourCategory
        
        self.stdout.write('  Creating Tours data...')
        
        # Tour Category
        if not TourCategory.objects.exists():
            category = TourCategory.objects.create(
                icon='🏛️',
                is_active=True
            )
            category.set_current_language('en')
            category.name = 'Historical Tours'
            category.description = 'Explore historical sites'
            category.save()
            category.set_current_language('fa')
            category.name = 'تورهای تاریخی'
            category.description = 'کاوش در مکان‌های تاریخی'
            category.save()
            category.set_current_language('tr')
            category.name = 'Tarihi Turlar'
            category.description = 'Tarihi yerleri keşfedin'
            category.save()
            self.stdout.write('    ✓ Tour Category created')
            
            # Tour
            tour = Tour.objects.create(
                category=category,
                base_price=50.00,
                duration_hours=4,
                max_capacity=20,
                is_active=True,
                is_featured=True
            )
            tour.set_current_language('en')
            tour.title = 'Istanbul Old City Tour'
            tour.short_description = 'Visit the historic heart of Istanbul'
            tour.description = 'Explore the magnificent historical sites of Istanbul including Hagia Sophia and Blue Mosque.'
            tour.save()
            tour.set_current_language('fa')
            tour.title = 'تور شهر قدیمی استانبول'
            tour.short_description = 'بازدید از قلب تاریخی استانبول'
            tour.description = 'کاوش در مکان‌های تاریخی شگفت‌انگیز استانبول شامل ایاصوفیه و مسجد آبی.'
            tour.save()
            tour.set_current_language('tr')
            tour.title = 'İstanbul Eski Şehir Turu'
            tour.short_description = 'İstanbul\'un tarihi kalbini ziyaret edin'
            tour.description = 'Ayasofya ve Sultan Ahmet Camii dahil İstanbul\'un muhteşem tarihi yerlerini keşfedin.'
            tour.save()
            self.stdout.write('    ✓ Tour created')

    @transaction.atomic
    def create_events_data(self):
        """Create events app test data."""
        from events.models import Event, EventCategory, Venue
        
        self.stdout.write('  Creating Events data...')
        
        # Venue
        if not Venue.objects.exists():
            venue = Venue.objects.create(
                image='venues/default.jpg',
                city='Istanbul',
                country='Turkey',
                is_active=True
            )
            venue.set_current_language('en')
            venue.name = 'Istanbul Concert Hall'
            venue.description = 'Modern concert venue'
            venue.address = 'Taksim Square, Istanbul'
            venue.save()
            venue.set_current_language('fa')
            venue.name = 'سالن کنسرت استانبول'
            venue.description = 'سالن کنسرت مدرن'
            venue.address = 'میدان تکسیم، استانبول'
            venue.save()
            venue.set_current_language('tr')
            venue.name = 'İstanbul Konser Salonu'
            venue.description = 'Modern konser salonu'
            venue.address = 'Taksim Meydanı, İstanbul'
            venue.save()
            self.stdout.write('    ✓ Venue created')
        
        # Event Category
        if not EventCategory.objects.exists():
            category = EventCategory.objects.create(
                icon='🎵',
                color='#FF5733',
                is_active=True
            )
            category.set_current_language('en')
            category.name = 'Music Concerts'
            category.description = 'Live music events'
            category.save()
            category.set_current_language('fa')
            category.name = 'کنسرت‌های موسیقی'
            category.description = 'رویدادهای موسیقی زنده'
            category.save()
            category.set_current_language('tr')
            category.name = 'Müzik Konserleri'
            category.description = 'Canlı müzik etkinlikleri'
            category.save()
            self.stdout.write('    ✓ Event Category created')

    @transaction.atomic
    def create_car_rentals_data(self):
        """Create car rentals app test data."""
        from car_rentals.models import CarRental, CarRentalCategory, CarRentalLocation
        
        self.stdout.write('  Creating Car Rentals data...')
        
        # Car Rental Category
        if not CarRentalCategory.objects.exists():
            category = CarRentalCategory.objects.create(
                sort_order=1,
                is_active=True
            )
            category.set_current_language('en')
            category.name = 'Economy'
            category.description = 'Affordable and fuel-efficient cars'
            category.save()
            category.set_current_language('fa')
            category.name = 'اقتصادی'
            category.description = 'خودروهای مقرون به صرفه و کم مصرف'
            category.save()
            category.set_current_language('tr')
            category.name = 'Ekonomi'
            category.description = 'Uygun fiyatlı ve yakıt tasarruflu arabalar'
            category.save()
            self.stdout.write('    ✓ Car Rental Category created')
        
        # Car Rental Location
        if not CarRentalLocation.objects.exists():
            location = CarRentalLocation.objects.create(
                city='Istanbul',
                country='Turkey',
                latitude=41.2753,
                longitude=28.7519,
                location_type='airport',
                is_active=True
            )
            location.set_current_language('en')
            location.name = 'Istanbul Airport'
            location.description = 'Main international airport'
            location.address = 'Istanbul Airport, Arnavutköy'
            location.save()
            location.set_current_language('fa')
            location.name = 'فرودگاه استانبول'
            location.description = 'فرودگاه بین‌المللی اصلی'
            location.address = 'فرودگاه استانبول، آرناووتکوی'
            location.save()
            location.set_current_language('tr')
            location.name = 'İstanbul Havalimanı'
            location.description = 'Ana uluslararası havalimanı'
            location.address = 'İstanbul Havalimanı, Arnavutköy'
            location.save()
            self.stdout.write('    ✓ Car Rental Location created')

    @transaction.atomic
    def create_transfers_data(self):
        """Create transfers app test data."""
        from transfers.models import TransferLocation, TransferRoute, TransferRoutePricing
        
        self.stdout.write('  Creating Transfers data...')
        
        # Transfer Location - Origin
        if not TransferLocation.objects.filter(location_type='airport').exists():
            airport = TransferLocation.objects.create(
                address='Istanbul Airport, Arnavutköy',
                city='Istanbul',
                country='Turkey',
                latitude=41.2753,
                longitude=28.7519,
                location_type='airport',
                is_active=True,
                is_popular=True
            )
            airport.set_current_language('en')
            airport.name = 'Istanbul Airport'
            airport.description = 'Main international airport'
            airport.save()
            airport.set_current_language('fa')
            airport.name = 'فرودگاه استانبول'
            airport.description = 'فرودگاه بین‌المللی اصلی'
            airport.save()
            airport.set_current_language('tr')
            airport.name = 'İstanbul Havalimanı'
            airport.description = 'Ana uluslararası havalimanı'
            airport.save()
            self.stdout.write('    ✓ Transfer Location (Airport) created')
        
        # Transfer Location - Destination
        if not TransferLocation.objects.filter(location_type='landmark').exists():
            taksim = TransferLocation.objects.create(
                address='Taksim Square',
                city='Istanbul',
                country='Turkey',
                latitude=41.0369,
                longitude=28.9850,
                location_type='landmark',
                is_active=True,
                is_popular=True
            )
            taksim.set_current_language('en')
            taksim.name = 'Taksim Square'
            taksim.description = 'Central Istanbul landmark'
            taksim.save()
            taksim.set_current_language('fa')
            taksim.name = 'میدان تکسیم'
            taksim.description = 'نقطه مرکزی استانبول'
            taksim.save()
            taksim.set_current_language('tr')
            taksim.name = 'Taksim Meydanı'
            taksim.description = 'İstanbul merkez noktası'
            taksim.save()
            self.stdout.write('    ✓ Transfer Location (Taksim) created')
        
        # Transfer Route
        if not TransferRoute.objects.exists():
            route = TransferRoute.objects.create(
                origin='Istanbul Airport',
                destination='Taksim Square',
                estimated_duration_minutes=45,
                is_active=True,
                is_popular=True
            )
            route.set_current_language('en')
            route.name = 'Airport to Taksim'
            route.description = 'Comfortable transfer from Istanbul Airport to Taksim'
            route.save()
            route.set_current_language('fa')
            route.name = 'فرودگاه به تکسیم'
            route.description = 'ترانسفر راحت از فرودگاه استانبول به تکسیم'
            route.save()
            route.set_current_language('tr')
            route.name = 'Havalimanından Taksim\'e'
            route.description = 'İstanbul Havalimanından Taksim\'e konforlu transfer'
            route.save()
            self.stdout.write('    ✓ Transfer Route created')
            
            # Transfer Route Pricing
            pricing = TransferRoutePricing.objects.create(
                route=route,
                vehicle_type='sedan',
                vehicle_name='Standard Sedan',
                vehicle_description='Comfortable sedan for up to 4 passengers',
                base_price=50.00,
                currency='USD',
                max_passengers=4,
                max_luggage=2,
                pricing_metadata={
                    'pricing_type': 'transfer',
                    'calculation_method': 'base_plus_surcharges'
                },
                is_active=True
            )
            self.stdout.write('    ✓ Transfer Route Pricing created')
