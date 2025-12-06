from django.core.management.base import BaseCommand
from shared.models import NavigationMenu, Footer, FooterLink


class Command(BaseCommand):
    help = "Create complete shared data with Navigation and Footer links in 3 languages"

    def handle(self, *args, **options):
        self.stdout.write("🚀 Creating complete shared data in 3 languages...")
        
        self._create_navigation_menu()
        self._create_footer_with_links()
        
        self.stdout.write(self.style.SUCCESS("\n✅ Complete shared data created successfully!"))

    def _create_navigation_menu(self):
        """Create navigation menu items in 3 languages"""
        self.stdout.write("\n🧭 Creating Navigation Menu...")
        
        # Clear existing menu items
        NavigationMenu.objects.all().delete()
        
        menu_items = [
            {
                'url': '/',
                'icon': 'fas fa-home',
                'order': 1,
                'en': 'Home',
                'fa': 'خانه',
                'tr': 'Ana Sayfa'
            },
            {
                'url': '/tours',
                'icon': 'fas fa-map-marked-alt',
                'order': 2,
                'en': 'Tours',
                'fa': 'تورها',
                'tr': 'Turlar'
            },
            {
                'url': '/events',
                'icon': 'fas fa-calendar-alt',
                'order': 3,
                'en': 'Events',
                'fa': 'رویدادها',
                'tr': 'Etkinlikler'
            },
            {
                'url': '/transfers',
                'icon': 'fas fa-car',
                'order': 4,
                'en': 'Transfers',
                'fa': 'ترانسفر',
                'tr': 'Transferler'
            },
            {
                'url': '/car-rentals',
                'icon': 'fas fa-car-side',
                'order': 5,
                'en': 'Car Rentals',
                'fa': 'اجاره خودرو',
                'tr': 'Araç Kiralama'
            },
            {
                'url': '/about',
                'icon': 'fas fa-info-circle',
                'order': 6,
                'en': 'About Us',
                'fa': 'درباره ما',
                'tr': 'Hakkımızda'
            },
            {
                'url': '/contact',
                'icon': 'fas fa-envelope',
                'order': 7,
                'en': 'Contact',
                'fa': 'تماس با ما',
                'tr': 'İletişim'
            },
            {
                'url': '/faq',
                'icon': 'fas fa-question-circle',
                'order': 8,
                'en': 'FAQ',
                'fa': 'سوالات متداول',
                'tr': 'SSS'
            },
        ]
        
        for item_data in menu_items:
            menu = NavigationMenu.objects.create(
                url=item_data['url'],
                icon=item_data['icon'],
                order=item_data['order'],
                is_active=True,
                is_external=False,
                target_blank=False,
            )
            
            # English
            menu.set_current_language('en')
            menu.label = item_data['en']
            menu.save()
            
            # Persian
            menu.set_current_language('fa')
            menu.label = item_data['fa']
            menu.save()
            
            # Turkish
            menu.set_current_language('tr')
            menu.label = item_data['tr']
            menu.save()
            
            self.stdout.write(f"  ✅ Created menu: {item_data['en']}")

    def _create_footer_with_links(self):
        """Create footer with links in 3 languages"""
        self.stdout.write("\n🦶 Creating Footer with Links...")
        
        # Get or create footer
        footer = Footer.get_footer()
        
        # Update footer translations
        footer.set_current_language('en')
        footer.company_name = 'Peykan Tourism'
        footer.company_description = 'Your trusted travel partner in Istanbul'
        footer.copyright_text = '© 2024 Peykan Tourism. All rights reserved.'
        footer.newsletter_title = 'Subscribe to Newsletter'
        footer.newsletter_description = 'Get exclusive deals and travel tips'
        footer.newsletter_placeholder = 'Enter your email'
        footer.trusted_by_text = 'Trusted by 50K+ travelers'
        footer.save()
        
        footer.set_current_language('fa')
        footer.company_name = 'پیکان توریسم'
        footer.company_description = 'شریک مطمئن سفر شما در استانبول'
        footer.copyright_text = '© ۱۴۰۳ پیکان توریسم. تمامی حقوق محفوظ است.'
        footer.newsletter_title = 'عضویت در خبرنامه'
        footer.newsletter_description = 'پیشنهادات ویژه و نکات سفر را دریافت کنید'
        footer.newsletter_placeholder = 'ایمیل خود را وارد کنید'
        footer.trusted_by_text = 'مورد اعتماد بیش از ۵۰ هزار مسافر'
        footer.save()
        
        footer.set_current_language('tr')
        footer.company_name = 'Peykan Turizm'
        footer.company_description = 'İstanbul\'da güvenilir seyahat ortağınız'
        footer.copyright_text = '© 2024 Peykan Turizm. Tüm hakları saklıdır.'
        footer.newsletter_title = 'Bültene Abone Ol'
        footer.newsletter_description = 'Özel fırsatlar ve seyahat ipuçları alın'
        footer.newsletter_placeholder = 'E-postanızı girin'
        footer.trusted_by_text = '50K+ gezgin tarafından güveniliyor'
        footer.save()
        
        self.stdout.write("  ✅ Updated footer")
        
        # Clear existing links
        FooterLink.objects.all().delete()
        
        # Create footer links
        footer_links = [
            {
                'slug': 'footer-home',
                'url': '/',
                'link_type': 'internal',
                'order': 1,
                'en': 'Home',
                'fa': 'خانه',
                'tr': 'Ana Sayfa'
            },
            {
                'slug': 'footer-tours',
                'url': '/tours',
                'link_type': 'internal',
                'order': 2,
                'en': 'Tours',
                'fa': 'تورها',
                'tr': 'Turlar'
            },
            {
                'slug': 'footer-events',
                'url': '/events',
                'link_type': 'internal',
                'order': 3,
                'en': 'Events',
                'fa': 'رویدادها',
                'tr': 'Etkinlikler'
            },
            {
                'slug': 'footer-transfers',
                'url': '/transfers',
                'link_type': 'internal',
                'order': 4,
                'en': 'Transfers',
                'fa': 'ترانسفر',
                'tr': 'Transferler'
            },
            {
                'slug': 'footer-car-rentals',
                'url': '/car-rentals',
                'link_type': 'internal',
                'order': 5,
                'en': 'Car Rentals',
                'fa': 'اجاره خودرو',
                'tr': 'Araç Kiralama'
            },
            {
                'slug': 'footer-about',
                'url': '/about',
                'link_type': 'internal',
                'order': 6,
                'en': 'About Us',
                'fa': 'درباره ما',
                'tr': 'Hakkımızda'
            },
            {
                'slug': 'footer-contact',
                'url': '/contact',
                'link_type': 'internal',
                'order': 7,
                'en': 'Contact',
                'fa': 'تماس با ما',
                'tr': 'İletişim'
            },
            {
                'slug': 'footer-faq',
                'url': '/faq',
                'link_type': 'internal',
                'order': 8,
                'en': 'FAQ',
                'fa': 'سوالات متداول',
                'tr': 'SSS'
            },
            {
                'slug': 'footer-terms',
                'url': '/terms',
                'link_type': 'internal',
                'order': 9,
                'en': 'Terms & Conditions',
                'fa': 'شرایط و قوانین',
                'tr': 'Şartlar ve Koşullar'
            },
            {
                'slug': 'footer-privacy',
                'url': '/privacy',
                'link_type': 'internal',
                'order': 10,
                'en': 'Privacy Policy',
                'fa': 'حریم خصوصی',
                'tr': 'Gizlilik Politikası'
            },
            {
                'slug': 'footer-blog',
                'url': '/blog',
                'link_type': 'internal',
                'order': 11,
                'en': 'Blog',
                'fa': 'بلاگ',
                'tr': 'Blog'
            },
            {
                'slug': 'footer-careers',
                'url': '/careers',
                'link_type': 'internal',
                'order': 12,
                'en': 'Careers',
                'fa': 'فرصت‌های شغلی',
                'tr': 'Kariyer'
            },
        ]
        
        for link_data in footer_links:
            link = FooterLink(
                footer=footer,
                slug=link_data['slug'],
                url=link_data['url'],
                link_type=link_data['link_type'],
                order=link_data['order'],
                is_active=True,
            )
            
            # Save first to get ID
            link.save()
            
            # English
            link.set_current_language('en')
            link.label = link_data['en']
            link.save()
            
            # Persian
            link.set_current_language('fa')
            link.label = link_data['fa']
            link.save()
            
            # Turkish
            link.set_current_language('tr')
            link.label = link_data['tr']
            link.save()
            
            self.stdout.write(f"  ✅ Created footer link: {link_data['en']}")
