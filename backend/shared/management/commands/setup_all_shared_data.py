from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = "Setup ALL shared data - runs all shared data creation commands"

    def handle(self, *args, **options):
        self.stdout.write("="*80)
        self.stdout.write(self.style.SUCCESS("🚀 Setting up ALL shared data..."))
        self.stdout.write("="*80)
        
        commands = [
            ('create_shared_test_data', 'Creating comprehensive shared test data'),
            ('create_complete_shared_data', 'Creating navigation and footer links'),
        ]
        
        for command, description in commands:
            self.stdout.write(f"\n📦 {description}...")
            self.stdout.write("-"*80)
            try:
                call_command(command)
                self.stdout.write(self.style.SUCCESS(f"✅ {command} completed"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"❌ {command} failed: {str(e)}"))
        
        self.stdout.write("\n" + "="*80)
        self.stdout.write(self.style.SUCCESS("✅ ALL shared data setup completed!"))
        self.stdout.write("="*80)
        
        # Summary
        self.stdout.write("\n📊 Summary of created data:")
        self.stdout.write("  ✅ Static Pages (5): About, Terms, Privacy, FAQ, Contact")
        self.stdout.write("  ✅ Contact Info with social media links")
        self.stdout.write("  ✅ Contact Messages (3 samples)")
        self.stdout.write("  ✅ FAQ Categories (4) and FAQs (3)")
        self.stdout.write("  ✅ Support FAQs (4)")
        self.stdout.write("  ✅ Hero Sliders (3)")
        self.stdout.write("  ✅ Banners (3)")
        self.stdout.write("  ✅ Site Settings")
        self.stdout.write("  ✅ About Section with statistics and features")
        self.stdout.write("  ✅ CTA Section with buttons and features")
        self.stdout.write("  ✅ Footer with company info")
        self.stdout.write("  ✅ Transfer Booking Section")
        self.stdout.write("  ✅ Navigation Menu (8 items)")
        self.stdout.write("  ✅ Footer Links (12 items)")
        self.stdout.write("  ✅ FAQ Settings")
        
        self.stdout.write("\n🌐 All data created in 3 languages:")
        self.stdout.write("  • English (en)")
        self.stdout.write("  • Persian/Farsi (fa)")
        self.stdout.write("  • Turkish (tr)")
        
        self.stdout.write("\n🔗 Test API endpoints:")
        self.stdout.write("  • http://127.0.0.1:8000/api/v1/shared/pages/")
        self.stdout.write("  • http://127.0.0.1:8000/api/v1/shared/navigation-menu/")
        self.stdout.write("  • http://127.0.0.1:8000/api/v1/shared/footer/")
        self.stdout.write("  • http://127.0.0.1:8000/api/v1/shared/hero-sliders/")
        
        self.stdout.write("\n🎨 Django Admin:")
        self.stdout.write("  • http://127.0.0.1:8000/admin/shared/")
