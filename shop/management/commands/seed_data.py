from django.core.management.base import BaseCommand
from django.utils.text import slugify

from shop.models import Category, Product, Service, ShopInfo


class Command(BaseCommand):
    help = 'پر کردن دیتابیس با اطلاعات فروشگاه، دسته‌بندی، محصولات و خدمات نمونه'

    def handle(self, *args, **options):
        shop = ShopInfo.load()
        shop.shop_name = 'فروشگاه و خدمات کامپیوتری اهورا'
        shop.tagline = 'قدرت، سرعت و اعتماد؛ همه‌جا با اهورا کامپیوتر'
        shop.about_text = (
            'بیش از ۱۲ سال تجربه در فروش قطعات، لپ‌تاپ و تعمیرات تخصصی کامپیوتر. '
            'ما با تیمی مجرب، بهترین خدمات را با ضمانت ارائه می‌دهیم.'
        )
        shop.address = 'تهران، خیابان انقلاب، بین خیابان ۱۲ فروردین و فخر رازی، پلاک ۴۲، فروشگاه اهورا کامپیوتر'
        shop.phone = '021-66123456'
        shop.mobile = '0912-1234567'
        shop.email = 'info@ahooracomputer.example'
        shop.working_hours = 'شنبه تا پنجشنبه، ساعت ۹ صبح تا ۹ شب'
        shop.telegram = '@ahooracomputer'
        shop.instagram = 'ahoora.computer'
        shop.whatsapp = '0912-1234567'
        shop.save()

        categories_data = [
            ('لپ‌تاپ', 'laptop'),
            ('قطعات کامپیوتر', 'cpu'),
            ('لوازم جانبی', 'mouse'),
            ('صفحه‌کلید و ماوس', 'keyboard'),
            ('مانیتور', 'monitor'),
            ('شبکه', 'network'),
        ]
        categories = {}
        for name, icon in categories_data:
            cat, _ = Category.objects.get_or_create(
                slug=slugify(name, allow_unicode=True),
                defaults={'name': name, 'icon_class': icon}
            )
            categories[name] = cat

        products_data = [
            ('لپ‌تاپ گیمینگ آریا مدل X15', 'لپ‌تاپ', 45500000, 52000000,
             'پردازنده نسل جدید، کارت گرافیک اختصاصی، مناسب گیمینگ و طراحی', True, 6),
            ('لپ‌تاپ اداری آریا لایت', 'لپ‌تاپ', 22500000, None,
             'سبک و کم‌مصرف، مناسب کارهای اداری و دانشجویی', True, 14),
            ('پردازنده هشت‌هسته‌ای پرو', 'قطعات کامپیوتر', 12800000, 14500000,
             'مناسب پردازش سنگین و رندرینگ', True, 9),
            ('کارت گرافیک RTX سری حرفه‌ای', 'قطعات کامپیوتر', 38900000, None,
             'کارایی بالا برای گیمینگ و طراحی سه‌بعدی', True, 4),
            ('هارد اس‌اس‌دی ۱ ترابایت', 'قطعات کامپیوتر', 2350000, 2800000,
             'سرعت خواندن و نوشتن فوق‌العاده بالا', False, 25),
            ('ماوس گیمینگ RGB', 'لوازم جانبی', 950000, 1200000,
             'دقت بالا با نورپردازی قابل تنظیم', True, 40),
            ('کیبورد مکانیکی نویز کم', 'صفحه‌کلید و ماوس', 1850000, None,
             'کلیدهای مکانیکی بی‌صدا، مناسب محیط اداری', False, 18),
            ('مانیتور ۲۷ اینچ ۲کی', 'مانیتور', 9800000, 11200000,
             'رنگ‌های واقعی و فرکانس بالا برای گیمرها', True, 7),
            ('روتر وای‌فای ۶ دوباند', 'شبکه', 3200000, None,
             'پوشش وسیع و سرعت بالا برای منازل و دفاتر', False, 12),
            ('هدست گیمینگ ۷.۱', 'لوازم جانبی', 1650000, 1900000,
             'صدای فراگیر و میکروفون حذف نویز', False, 20),
        ]
        for name, cat_name, price, old_price, desc, featured, stock in products_data:
            Product.objects.get_or_create(
                slug=slugify(name, allow_unicode=True),
                defaults={
                    'category': categories.get(cat_name),
                    'name': name,
                    'short_description': desc,
                    'description': desc + '\n\nبا گارانتی معتبر و امکان مشاوره رایگان پیش از خرید.',
                    'price': price,
                    'old_price': old_price,
                    'is_featured': featured,
                    'stock': stock,
                }
            )

        services_data = [
            ('تعمیر تخصصی لپ‌تاپ و کامپیوتر', 'repair',
             'عیب‌یابی و تعمیر انواع لپ‌تاپ و کامپیوتر رومیزی توسط تکنسین‌های مجرب با گارانتی خدمات.', 250000, 1),
            ('ارتقای سخت‌افزاری (رم، هارد، گرافیک)', 'upgrade',
             'افزایش سرعت سیستم شما با ارتقای قطعات سخت‌افزاری متناسب با نیاز و بودجه.', 150000, 2),
            ('نصب و پشتیبانی نرم‌افزار', 'software',
             'نصب ویندوز، نرم‌افزارهای تخصصی، آنتی‌ویروس و رفع مشکلات نرم‌افزاری.', 100000, 3),
            ('راه‌اندازی و پیکربندی شبکه', 'network',
             'نصب و راه‌اندازی شبکه‌های خانگی و اداری، وای‌فای و اشتراک‌گذاری اینترنت.', 350000, 4),
            ('بازیابی اطلاعات', 'data',
             'بازیابی داده‌های حذف‌شده از هارد، فلش‌مموری و کارت حافظه با بالاترین نرخ موفقیت.', 400000, 5),
            ('پشتیبانی فنی و مشاوره خرید', 'support',
             'مشاوره تخصصی رایگان برای انتخاب بهترین قطعات و پشتیبانی پس از خرید.', None, 6),
        ]
        for title, icon, desc, price_from, order in services_data:
            Service.objects.get_or_create(
                slug=slugify(title, allow_unicode=True),
                defaults={
                    'description': desc,
                    'icon_class': icon,
                    'price_from': price_from,
                    'order': order,
                }
            )

        self.stdout.write(self.style.SUCCESS(
            'داده‌های نمونه با موفقیت ثبت شدند. حالا با دستور runserver سایت را اجرا کنید.'
        ))
