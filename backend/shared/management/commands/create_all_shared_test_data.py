"""
Management command to create comprehensive multilingual test data for all Shared models.
Creates sample data in 3 languages: English, Persian (Farsi), and Turkish.

Usage:
    python manage.py create_all_shared_test_data
    python manage.py create_all_shared_test_data --clear  # Clear existing data first
"""

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    help = 'Create comprehensive multilingual test data for all Shared models (EN, FA, TR)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before creating new data',
        )

    def handle(self, *args, **options):
        clear_data = options.get('clear', False)
        
        if clear_data:
            self.stdout.write('Clearing existing data...')
            self.clear_existing_data()
        
        self.stdout.write('Creating comprehensive test data for Shared models...')
        
        try:
            self.create_footer()
            self.create_navigation_menus()
            self.create_footer_links()
            self.create_faq_data()
            self.create_support_faq()
            self.create_contact_info()
            self.create_site_settings()
            self.create_static_pages()
            self.create_hero_sliders()
            self.create_banners()
            self.create_about_section()
            self.create_cta_section()
            self.create_transfer_booking_section()
            self.create_faq_settings()
            
            self.stdout.write(self.style.SUCCESS('✅ All Shared test data created successfully!'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Error: {str(e)}'))
            raise

    def clear_existing_data(self):
        """Clear existing test data."""
        from shared.models import (
            Footer, NavigationMenu, FooterLink, FAQCategory, FAQ, SupportFAQ,
            ContactInfo, SiteSettings, StaticPage, HeroSlider, Banner
        )

        
        Footer.objects.all().delete()
        NavigationMenu.objects.all().delete()
        FAQCategory.objects.all().delete()
        FAQ.objects.all().delete()
        SupportFAQ.objects.all().delete()
        ContactInfo.objects.all().delete()
        SiteSettings.objects.all().delete()
        StaticPage.objects.all().delete()
        HeroSlider.objects.all().delete()
        Banner.objects.all().delete()
        
        from shared.models import (
            AboutSection, AboutStatistic, AboutFeature,
            CTASection, CTAButton, CTAFeature,
            TransferBookingSection, FAQSettings
        )
        AboutSection.objects.all().delete()
        AboutStatistic.objects.all().delete()
        AboutFeature.objects.all().delete()
        CTASection.objects.all().delete()
        CTAButton.objects.all().delete()
        CTAFeature.objects.all().delete()
        TransferBookingSection.objects.all().delete()
        FAQSettings.objects.all().delete()
        
        self.stdout.write('  ✓ Existing data cleared')

    @transaction.atomic
    def create_footer(self):
        """Create Footer (singleton)."""
        from shared.models import Footer
        
        self.stdout.write('  Creating Footer...')
        
        footer = Footer.objects.create(
            default_phone='+90 555 123 4567',
            default_email='info@plusistanbul.com',
            whatsapp_number='+90 555 123 4567',
            instagram_url='https://instagram.com/plusistanbul',
            telegram_url='https://t.me/plusistanbul',
            is_active=True
        )
        
        footer.set_current_language('en')
        footer.company_name = 'Plus Istanbul'
        footer.company_description = 'Your trusted travel partner in Istanbul'
        footer.copyright_text = '© 2024 Plus Istanbul. All rights reserved.'
        footer.newsletter_title = 'Subscribe to Newsletter'
        footer.newsletter_description = 'Get exclusive deals and travel tips'
        footer.newsletter_placeholder = 'Enter your email'
        footer.trusted_by_text = 'Trusted by 50K+ travelers'
        footer.save()
        
        footer.set_current_language('fa')
        footer.company_name = 'پلاس استانبول'
        footer.company_description = 'شریک مطمئن سفر شما در استانبول'
        footer.copyright_text = '© 2024 پلاس استانبول. تمامی حقوق محفوظ است.'
        footer.newsletter_title = 'عضویت در خبرنامه'
        footer.newsletter_description = 'دریافت پیشنهادات ویژه و نکات سفر'
        footer.newsletter_placeholder = 'ایمیل خود را وارد کنید'
        footer.trusted_by_text = 'مورد اعتماد بیش از 50 هزار مسافر'
        footer.save()
        
        footer.set_current_language('tr')
        footer.company_name = 'Plus İstanbul'
        footer.company_description = 'İstanbul\'da güvenilir seyahat ortağınız'
        footer.copyright_text = '© 2024 Plus İstanbul. Tüm hakları saklıdır.'
        footer.newsletter_title = 'Bültene Abone Ol'
        footer.newsletter_description = 'Özel fırsatlar ve seyahat ipuçları alın'
        footer.newsletter_placeholder = 'E-postanızı girin'
        footer.trusted_by_text = '50 binden fazla gezgin tarafından güvenilir'
        footer.save()
        
        self.stdout.write('    ✓ Footer created')
        return footer


    @transaction.atomic
    def create_navigation_menus(self):
        """Create Navigation Menus."""
        from shared.models import NavigationMenu
        
        self.stdout.write('  Creating Navigation Menus...')
        
        menus_data = [
            {'url': '/tours/', 'slug': 'tours', 'icon': '✈️', 'order': 1,
             'en': 'Tours', 'fa': 'تورها', 'tr': 'Turlar'},
            {'url': '/events/', 'slug': 'events', 'icon': '🎭', 'order': 2,
             'en': 'Events', 'fa': 'رویدادها', 'tr': 'Etkinlikler'},
            {'url': '/transfers/booking', 'slug': 'transfers', 'icon': '🚗', 'order': 3,
             'en': 'Transfers', 'fa': 'ترانسفر', 'tr': 'Transferler'},
            {'url': '/car-rentals/', 'slug': 'car-rentals', 'icon': '🚙', 'order': 4,
             'en': 'Car Rentals', 'fa': 'اجاره خودرو', 'tr': 'Araç Kiralama'},
            {'url': '/catalog/', 'slug': 'catalog', 'icon': '📄', 'order': 5,
             'en': 'Catalog', 'fa': 'کاتالوگ', 'tr': 'Katalog'},
        ]
        
        for menu_data in menus_data:
            menu = NavigationMenu.objects.create(
                url=menu_data['url'],
                slug=menu_data['slug'],
                icon=menu_data['icon'],
                order=menu_data['order'],
                is_active=True
            )
            
            menu.set_current_language('en')
            menu.label = menu_data['en']
            menu.save()
            
            menu.set_current_language('fa')
            menu.label = menu_data['fa']
            menu.save()
            
            menu.set_current_language('tr')
            menu.label = menu_data['tr']
            menu.save()
        
        self.stdout.write(f'    ✓ {len(menus_data)} Navigation Menus created')

    @transaction.atomic
    def create_footer_links(self):
        """Create Footer Links."""
        from shared.models import Footer, FooterLink
        
        self.stdout.write('  Creating Footer Links...')
        
        footer = Footer.objects.first()
        if not footer:
            self.stdout.write('    ⚠ Footer not found, skipping')
            return
        
        links_data = [
            {'url': '/about/', 'slug': 'about-us', 'order': 1,
             'en': 'About Us', 'fa': 'درباره ما', 'tr': 'Hakkımızda'},
            {'url': '/contact/', 'slug': 'contact', 'order': 2,
             'en': 'Contact', 'fa': 'تماس با ما', 'tr': 'İletişim'},
            {'url': '/faq/', 'slug': 'faq', 'order': 3,
             'en': 'FAQ', 'fa': 'سوالات متداول', 'tr': 'SSS'},
            {'url': '/privacy/', 'slug': 'privacy-policy', 'order': 4,
             'en': 'Privacy Policy', 'fa': 'حریم خصوصی', 'tr': 'Gizlilik Politikası'},
            {'url': '/terms/', 'slug': 'terms-of-service', 'order': 5,
             'en': 'Terms of Service', 'fa': 'شرایط خدمات', 'tr': 'Hizmet Şartları'},
        ]

        
        for link_data in links_data:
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
        
        self.stdout.write(f'    ✓ {len(links_data)} Footer Links created')

    @transaction.atomic
    def create_faq_data(self):
        """Create FAQ Categories and FAQs."""
        from shared.models import FAQCategory, FAQ
        
        self.stdout.write('  Creating FAQ data...')
        
        # Create Categories
        categories_data = [
            {'slug': 'general', 'order': 1,
             'en': {'name': 'General Questions', 'desc': 'Common questions about our services'},
             'fa': {'name': 'سوالات عمومی', 'desc': 'سوالات رایج درباره خدمات ما'},
             'tr': {'name': 'Genel Sorular', 'desc': 'Hizmetlerimiz hakkında sık sorulan sorular'}},
            {'slug': 'booking', 'order': 2,
             'en': {'name': 'Booking & Reservations', 'desc': 'Questions about booking process'},
             'fa': {'name': 'رزرو و پیش‌خرید', 'desc': 'سوالات درباره فرآیند رزرو'},
             'tr': {'name': 'Rezervasyon', 'desc': 'Rezervasyon süreci hakkında sorular'}},
            {'slug': 'payment', 'order': 3,
             'en': {'name': 'Payment & Pricing', 'desc': 'Questions about payment methods'},
             'fa': {'name': 'پرداخت و قیمت', 'desc': 'سوالات درباره روش‌های پرداخت'},
             'tr': {'name': 'Ödeme', 'desc': 'Ödeme yöntemleri hakkında sorular'}},
        ]
        
        categories = {}
        for cat_data in categories_data:
            category = FAQCategory.objects.create(
                slug=cat_data['slug'],
                order=cat_data['order'],
                is_active=True
            )
            
            category.set_current_language('en')
            category.name = cat_data['en']['name']
            category.description = cat_data['en']['desc']
            category.save()
            
            category.set_current_language('fa')
            category.name = cat_data['fa']['name']
            category.description = cat_data['fa']['desc']
            category.save()
            
            category.set_current_language('tr')
            category.name = cat_data['tr']['name']
            category.description = cat_data['tr']['desc']
            category.save()
            
            categories[cat_data['slug']] = category

        
        # Create FAQs
        faqs_data = [
            {'category': 'general', 'order': 1,
             'en': {'q': 'How do I book a tour?', 'a': 'You can book a tour through our website or contact us directly.'},
             'fa': {'q': 'چگونه تور رزرو کنم؟', 'a': 'می‌توانید از طریق وب‌سایت یا تماس مستقیم با ما تور رزرو کنید.'},
             'tr': {'q': 'Nasıl tur rezervasyonu yapabilirim?', 'a': 'Web sitemiz üzerinden veya doğrudan bizimle iletişime geçerek tur rezervasyonu yapabilirsiniz.'}},
            {'category': 'booking', 'order': 1,
             'en': {'q': 'Can I modify my booking?', 'a': 'Yes, you can modify your booking up to 24 hours before the tour.'},
             'fa': {'q': 'آیا می‌توانم رزرو خود را تغییر دهم؟', 'a': 'بله، می‌توانید تا 24 ساعت قبل از تور، رزرو خود را تغییر دهید.'},
             'tr': {'q': 'Rezervasyonumu değiştirebilir miyim?', 'a': 'Evet, turdan 24 saat öncesine kadar rezervasyonunuzu değiştirebilirsiniz.'}},
            {'category': 'payment', 'order': 1,
             'en': {'q': 'What payment methods do you accept?', 'a': 'We accept credit cards, debit cards, and bank transfers.'},
             'fa': {'q': 'چه روش‌های پرداختی را قبول می‌کنید؟', 'a': 'ما کارت‌های اعتباری، کارت‌های نقدی و انتقال بانکی را قبول می‌کنیم.'},
             'tr': {'q': 'Hangi ödeme yöntemlerini kabul ediyorsunuz?', 'a': 'Kredi kartı, banka kartı ve banka havalesi kabul ediyoruz.'}},
        ]
        
        for idx, faq_data in enumerate(faqs_data, 1):
            category = categories.get(faq_data['category'])
            if not category:
                continue
            
            faq = FAQ.objects.create(
                category=category,
                slug=f"faq-{faq_data['category']}-{idx}",
                order=faq_data['order'],
                is_active=True
            )
            
            faq.set_current_language('en')
            faq.question = faq_data['en']['q']
            faq.answer = faq_data['en']['a']
            faq.save()
            
            faq.set_current_language('fa')
            faq.question = faq_data['fa']['q']
            faq.answer = faq_data['fa']['a']
            faq.save()
            
            faq.set_current_language('tr')
            faq.question = faq_data['tr']['q']
            faq.answer = faq_data['tr']['a']
            faq.save()
        
        self.stdout.write(f'    ✓ {len(categories_data)} Categories and {len(faqs_data)} FAQs created')

    @transaction.atomic
    def create_support_faq(self):
        """Create Support FAQs."""
        from shared.models import SupportFAQ
        
        self.stdout.write('  Creating Support FAQs...')
        
        support_faqs_data = [
            {'category': 'booking', 'order': 1,
             'en': {'q': 'How to book?', 'msg': 'I need help with booking'},
             'fa': {'q': 'چگونه رزرو کنم؟', 'msg': 'برای رزرو به کمک نیاز دارم'},
             'tr': {'q': 'Nasıl rezervasyon yapılır?', 'msg': 'Rezervasyon için yardıma ihtiyacım var'}},
            {'category': 'cancellation', 'order': 2,
             'en': {'q': 'Cancellation policy?', 'msg': 'What is your cancellation policy?'},
             'fa': {'q': 'سیاست لغو؟', 'msg': 'سیاست لغو شما چیست؟'},
             'tr': {'q': 'İptal politikası?', 'msg': 'İptal politikanız nedir?'}},
            {'category': 'transfer', 'order': 3,
             'en': {'q': 'Transfer booking', 'msg': 'I want to book a transfer'},
             'fa': {'q': 'رزرو ترانسفر', 'msg': 'می‌خواهم ترانسفر رزرو کنم'},
             'tr': {'q': 'Transfer rezervasyonu', 'msg': 'Transfer rezervasyonu yapmak istiyorum'}},
        ]

        
        for idx, faq_data in enumerate(support_faqs_data, 1):
            faq = SupportFAQ.objects.create(
                category=faq_data['category'],
                slug=f"support-{faq_data['category']}-{idx}",
                order=faq_data['order'],
                is_active=True
            )
            
            faq.set_current_language('en')
            faq.question = faq_data['en']['q']
            faq.whatsapp_message = faq_data['en']['msg']
            faq.save()
            
            faq.set_current_language('fa')
            faq.question = faq_data['fa']['q']
            faq.whatsapp_message = faq_data['fa']['msg']
            faq.save()
            
            faq.set_current_language('tr')
            faq.question = faq_data['tr']['q']
            faq.whatsapp_message = faq_data['tr']['msg']
            faq.save()
        
        self.stdout.write(f'    ✓ {len(support_faqs_data)} Support FAQs created')

    @transaction.atomic
    def create_contact_info(self):
        """Create Contact Info."""
        from shared.models import ContactInfo
        
        self.stdout.write('  Creating Contact Info...')
        
        contact = ContactInfo.objects.create(
            phone_primary='+90 555 123 4567',
            phone_secondary='+90 555 765 4321',
            email_general='info@plusistanbul.com',
            email_support='support@plusistanbul.com',
            whatsapp_number='+90 555 123 4567',
            instagram_url='https://instagram.com/plusistanbul',
            telegram_url='https://t.me/plusistanbul',
            is_active=True
        )
        
        contact.set_current_language('en')
        contact.company_name = 'Plus Istanbul'
        contact.address = 'Taksim Square, Beyoğlu, Istanbul, Turkey'
        contact.working_hours = '9:00 AM - 6:00 PM'
        contact.working_days = 'Monday - Friday'
        contact.save()
        
        contact.set_current_language('fa')
        contact.company_name = 'پلاس استانبول'
        contact.address = 'میدان تکسیم، بیوغلو، استانبول، ترکیه'
        contact.working_hours = '9:00 صبح - 6:00 عصر'
        contact.working_days = 'دوشنبه - جمعه'
        contact.save()
        
        contact.set_current_language('tr')
        contact.company_name = 'Plus İstanbul'
        contact.address = 'Taksim Meydanı, Beyoğlu, İstanbul, Türkiye'
        contact.working_hours = '9:00 - 18:00'
        contact.working_days = 'Pazartesi - Cuma'
        contact.save()
        
        self.stdout.write('    ✓ Contact Info created')

    @transaction.atomic
    def create_site_settings(self):
        """Create Site Settings."""
        from shared.models import SiteSettings
        
        self.stdout.write('  Creating Site Settings...')
        
        settings = SiteSettings.objects.create(
            default_language='en',
            default_phone='+90 555 123 4567',
            default_email='info@plusistanbul.com',
            is_active=True
        )
        
        settings.set_current_language('en')
        settings.site_name = 'Plus Istanbul'
        settings.site_description = 'Your trusted travel partner in Istanbul - Tours, Events, Transfers & More'
        settings.default_hero_title = 'Discover Istanbul'
        settings.default_hero_subtitle = 'Amazing tours and experiences await you'
        settings.default_hero_button_text = 'Explore Tours'
        settings.save()
        
        settings.set_current_language('fa')
        settings.site_name = 'پلاس استانبول'
        settings.site_description = 'شریک مطمئن سفر شما در استانبول - تورها، رویدادها، ترانسفر و بیشتر'
        settings.default_hero_title = 'استانبول را کشف کنید'
        settings.default_hero_subtitle = 'تورها و تجربیات شگفت‌انگیز در انتظار شماست'
        settings.default_hero_button_text = 'کاوش تورها'
        settings.save()
        
        settings.set_current_language('tr')
        settings.site_name = 'Plus İstanbul'
        settings.site_description = 'İstanbul\'da güvenilir seyahat ortağınız - Turlar, Etkinlikler, Transferler ve Daha Fazlası'
        settings.default_hero_title = 'İstanbul\'u Keşfedin'
        settings.default_hero_subtitle = 'Harika turlar ve deneyimler sizi bekliyor'
        settings.default_hero_button_text = 'Turları Keşfet'
        settings.save()
        
        self.stdout.write('    ✓ Site Settings created')


    @transaction.atomic
    def create_static_pages(self):
        """Create Static Pages."""
        from shared.models import StaticPage
        
        self.stdout.write('  Creating Static Pages...')
        
        pages_data = [
            {'type': 'about', 'slug': 'about-us',
             'en': {'title': 'About Us', 'content': 'We are a leading travel company in Istanbul, offering exceptional tours and experiences.'},
             'fa': {'title': 'درباره ما', 'content': 'ما یک شرکت پیشرو گردشگری در استانبول هستیم که تورها و تجربیات استثنایی ارائه می‌دهیم.'},
             'tr': {'title': 'Hakkımızda', 'content': 'İstanbul\'da önde gelen bir seyahat şirketiyiz, olağanüstü turlar ve deneyimler sunuyoruz.'}},
            {'type': 'privacy', 'slug': 'privacy-policy',
             'en': {'title': 'Privacy Policy', 'content': 'We respect your privacy and protect your personal information.'},
             'fa': {'title': 'سیاست حریم خصوصی', 'content': 'ما به حریم خصوصی شما احترام می‌گذاریم و اطلاعات شخصی شما را محافظت می‌کنیم.'},
             'tr': {'title': 'Gizlilik Politikası', 'content': 'Gizliliğinize saygı duyuyor ve kişisel bilgilerinizi koruyoruz.'}},
            {'type': 'terms', 'slug': 'terms-of-service',
             'en': {'title': 'Terms of Service', 'content': 'Please read these terms carefully before using our services.'},
             'fa': {'title': 'شرایط خدمات', 'content': 'لطفاً قبل از استفاده از خدمات ما این شرایط را با دقت بخوانید.'},
             'tr': {'title': 'Hizmet Şartları', 'content': 'Hizmetlerimizi kullanmadan önce lütfen bu şartları dikkatlice okuyun.'}},
        ]
        
        for page_data in pages_data:
            page = StaticPage.objects.create(
                page_type=page_data['type'],
                slug=page_data['slug'],
                is_active=True
            )
            
            page.set_current_language('en')
            page.title = page_data['en']['title']
            page.content = page_data['en']['content']
            page.save()
            
            page.set_current_language('fa')
            page.title = page_data['fa']['title']
            page.content = page_data['fa']['content']
            page.save()
            
            page.set_current_language('tr')
            page.title = page_data['tr']['title']
            page.content = page_data['tr']['content']
            page.save()
        
        self.stdout.write(f'    ✓ {len(pages_data)} Static Pages created')

    @transaction.atomic
    def create_hero_sliders(self):
        """Create Hero Sliders."""
        from shared.models import HeroSlider
        
        self.stdout.write('  Creating Hero Sliders...')
        
        sliders_data = [
            {'order': 1, 'button_url': '/tours/',
             'en': {'title': 'Discover Istanbul', 'subtitle': 'Amazing tours and experiences', 'button': 'Explore Tours'},
             'fa': {'title': 'استانبول را کشف کنید', 'subtitle': 'تورها و تجربیات شگفت‌انگیز', 'button': 'کاوش تورها'},
             'tr': {'title': 'İstanbul\'u Keşfedin', 'subtitle': 'Harika turlar ve deneyimler', 'button': 'Turları Keşfet'}},
            {'order': 2, 'button_url': '/events/',
             'en': {'title': 'Exciting Events', 'subtitle': 'Book tickets for amazing events', 'button': 'View Events'},
             'fa': {'title': 'رویدادهای هیجان‌انگیز', 'subtitle': 'بلیط رویدادهای شگفت‌انگیز را رزرو کنید', 'button': 'مشاهده رویدادها'},
             'tr': {'title': 'Heyecan Verici Etkinlikler', 'subtitle': 'Harika etkinlikler için bilet alın', 'button': 'Etkinlikleri Görüntüle'}},
        ]

        
        for slider_data in sliders_data:
            slider = HeroSlider.objects.create(
                order=slider_data['order'],
                button_url=slider_data['button_url'],
                is_active=True
            )
            
            slider.set_current_language('en')
            slider.title = slider_data['en']['title']
            slider.subtitle = slider_data['en']['subtitle']
            slider.button_text = slider_data['en']['button']
            slider.save()
            
            slider.set_current_language('fa')
            slider.title = slider_data['fa']['title']
            slider.subtitle = slider_data['fa']['subtitle']
            slider.button_text = slider_data['fa']['button']
            slider.save()
            
            slider.set_current_language('tr')
            slider.title = slider_data['tr']['title']
            slider.subtitle = slider_data['tr']['subtitle']
            slider.button_text = slider_data['tr']['button']
            slider.save()
        
        self.stdout.write(f'    ✓ {len(sliders_data)} Hero Sliders created')

    @transaction.atomic
    def create_banners(self):
        """Create Banners."""
        from shared.models import Banner
        
        self.stdout.write('  Creating Banners...')
        
        self.stdout.write('    ✓ Banners skipped (requires images)')


    @transaction.atomic
    def create_about_section(self):
        """Create About Section."""
        from shared.models import AboutSection, AboutStatistic, AboutFeature
        
        self.stdout.write('  Creating About Section...')
        
        about = AboutSection.objects.create(is_active=True)
        
        about.set_current_language('en')
        about.title = 'About Plus Istanbul'
        about.subtitle = 'Your Trusted Travel Partner'
        about.description = 'We are a leading travel company in Istanbul, offering exceptional tours, events, and transfer services.'
        about.save()
        
        about.set_current_language('fa')
        about.title = 'درباره پلاس استانبول'
        about.subtitle = 'شریک مطمئن سفر شما'
        about.description = 'ما یک شرکت پیشرو گردشگری در استانبول هستیم که تورها، رویدادها و خدمات ترانسفر استثنایی ارائه می‌دهیم.'
        about.save()
        
        about.set_current_language('tr')
        about.title = 'Plus İstanbul Hakkında'
        about.subtitle = 'Güvenilir Seyahat Ortağınız'
        about.description = 'İstanbul\'da önde gelen bir seyahat şirketiyiz, olağanüstü turlar, etkinlikler ve transfer hizmetleri sunuyoruz.'
        about.save()
        
        # Statistics
        stats_data = [
            {'value': '50000+', 'en': 'Happy Customers', 'fa': 'مشتری راضی', 'tr': 'Mutlu Müşteri'},
            {'value': '500+', 'en': 'Tours Completed', 'fa': 'تور تکمیل شده', 'tr': 'Tamamlanan Tur'},
            {'value': '15+', 'en': 'Years Experience', 'fa': 'سال تجربه', 'tr': 'Yıl Deneyim'},
        ]
        
        for idx, stat_data in enumerate(stats_data, 1):
            stat = AboutStatistic.objects.create(
                slug=f"stat-{idx}",
                value=stat_data['value'],
                order=idx,
                is_active=True
            )
            stat.set_current_language('en')
            stat.label = stat_data['en']
            stat.save()
            stat.set_current_language('fa')
            stat.label = stat_data['fa']
            stat.save()
            stat.set_current_language('tr')
            stat.label = stat_data['tr']
            stat.save()
        
        self.stdout.write('    ✓ About Section created')

    @transaction.atomic
    def create_cta_section(self):
        """Create CTA Section."""
        from shared.models import CTASection, CTAButton, CTAFeature
        
        self.stdout.write('  Creating CTA Section...')
        
        cta = CTASection.objects.create(is_active=True)
        
        cta.set_current_language('en')
        cta.title = 'Ready to Start Your Adventure?'
        cta.subtitle = 'Book your perfect tour today'
        cta.description = 'Discover amazing places and create unforgettable memories with our expert guides.'
        cta.save()
        
        cta.set_current_language('fa')
        cta.title = 'آماده شروع ماجراجویی خود هستید؟'
        cta.subtitle = 'تور کامل خود را امروز رزرو کنید'
        cta.description = 'مکان‌های شگفت‌انگیز را کشف کنید و خاطرات فراموش‌نشدنی با راهنمایان متخصص ما بسازید.'
        cta.save()
        
        cta.set_current_language('tr')
        cta.title = 'Maceranıza Başlamaya Hazır mısınız?'
        cta.subtitle = 'Bugün mükemmel turunuzu rezerve edin'
        cta.description = 'Uzman rehberlerimizle harika yerleri keşfedin ve unutulmaz anılar yaratın.'
        cta.save()
        
        # Buttons
        buttons_data = [
            {'url': '/tours/', 'order': 1, 'en': 'Browse Tours', 'fa': 'مرور تورها', 'tr': 'Turları İncele'},
            {'url': '/contact/', 'order': 2, 'en': 'Contact Us', 'fa': 'تماس با ما', 'tr': 'Bize Ulaşın'},
        ]
        
        for idx, btn_data in enumerate(buttons_data, 1):
            btn = CTAButton.objects.create(
                cta_section=cta,
                slug=f"cta-btn-{idx}",
                url=btn_data['url'],
                order=btn_data['order'],
                is_active=True
            )
            btn.set_current_language('en')
            btn.text = btn_data['en']
            btn.save()
            btn.set_current_language('fa')
            btn.text = btn_data['fa']
            btn.save()
            btn.set_current_language('tr')
            btn.text = btn_data['tr']
            btn.save()
        
        self.stdout.write('    ✓ CTA Section created')

    @transaction.atomic
    def create_transfer_booking_section(self):
        """Create Transfer Booking Section."""
        from shared.models import TransferBookingSection
        
        self.stdout.write('  Creating Transfer Booking Section...')
        
        transfer = TransferBookingSection.objects.create(is_active=True)
        
        transfer.set_current_language('en')
        transfer.title = 'Book Your Transfer'
        transfer.subtitle = 'Comfortable and reliable transfers'
        transfer.description = 'Book your airport transfer or city transfer with ease. Professional drivers and comfortable vehicles.'
        transfer.save()
        
        transfer.set_current_language('fa')
        transfer.title = 'ترانسفر خود را رزرو کنید'
        transfer.subtitle = 'ترانسفرهای راحت و قابل اعتماد'
        transfer.description = 'ترانسفر فرودگاه یا ترانسفر شهری خود را به راحتی رزرو کنید. رانندگان حرفه‌ای و وسایل نقلیه راحت.'
        transfer.save()
        
        transfer.set_current_language('tr')
        transfer.title = 'Transferinizi Rezerve Edin'
        transfer.subtitle = 'Konforlu ve güvenilir transferler'
        transfer.description = 'Havalimanı transferinizi veya şehir transferinizi kolayca rezerve edin. Profesyonel sürücüler ve konforlu araçlar.'
        transfer.save()
        
        self.stdout.write('    ✓ Transfer Booking Section created')

    @transaction.atomic
    def create_faq_settings(self):
        """Create FAQ Settings."""
        from shared.models import FAQSettings
        
        self.stdout.write('  Creating FAQ Settings...')
        
        faq_settings = FAQSettings.objects.create(
            items_per_page=6,
            show_categories=True,
            show_search=True,
            is_active=True
        )
        
        faq_settings.set_current_language('en')
        faq_settings.title = 'Frequently Asked Questions'
        faq_settings.subtitle = 'Find answers to common questions'
        faq_settings.save()
        
        faq_settings.set_current_language('fa')
        faq_settings.title = 'سوالات متداول'
        faq_settings.subtitle = 'پاسخ سوالات رایج را پیدا کنید'
        faq_settings.save()
        
        faq_settings.set_current_language('tr')
        faq_settings.title = 'Sık Sorulan Sorular'
        faq_settings.subtitle = 'Yaygın soruların cevaplarını bulun'
        faq_settings.save()
        
        self.stdout.write('    ✓ FAQ Settings created')
