import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='نام دسته\u200cبندی')),
                ('slug', models.SlugField(max_length=120, unique=True, verbose_name='اسلاگ')),
                ('icon_class', models.CharField(blank=True, help_text='مثال: laptop, cpu, mouse, network (برای نمایش آیکون SVG داخلی)', max_length=50, verbose_name='کلاس آیکون')),
            ],
            options={
                'verbose_name': 'دسته\u200cبندی',
                'verbose_name_plural': 'دسته\u200cبندی\u200cها',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='ContactMessage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=150, verbose_name='نام و نام خانوادگی')),
                ('phone', models.CharField(blank=True, max_length=30, verbose_name='شماره تماس')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='ایمیل')),
                ('subject', models.CharField(blank=True, max_length=200, verbose_name='موضوع')),
                ('message', models.TextField(verbose_name='متن پیام')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ارسال')),
                ('is_read', models.BooleanField(default=False, verbose_name='خوانده شده')),
            ],
            options={
                'verbose_name': 'پیام تماس',
                'verbose_name_plural': 'پیام\u200cهای تماس',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Service',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=150, verbose_name='عنوان خدمت')),
                ('slug', models.SlugField(max_length=170, unique=True, verbose_name='اسلاگ')),
                ('description', models.TextField(verbose_name='توضیحات')),
                ('icon_class', models.CharField(default='tools', help_text='یکی از: repair, upgrade, software, network, data, support', max_length=50, verbose_name='کلاس آیکون')),
                ('price_from', models.DecimalField(blank=True, decimal_places=0, max_digits=12, null=True, verbose_name='شروع قیمت از (تومان)')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='ترتیب نمایش')),
                ('is_active', models.BooleanField(default=True, verbose_name='فعال')),
            ],
            options={
                'verbose_name': 'خدمت',
                'verbose_name_plural': 'خدمات',
                'ordering': ['order', 'title'],
            },
        ),
        migrations.CreateModel(
            name='ShopInfo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('shop_name', models.CharField(default='فروشگاه و خدمات کامپیوتری اهورا', max_length=150, verbose_name='نام فروشگاه')),
                ('tagline', models.CharField(default='قدرت، سرعت و اعتماد؛ همه\u200cجا با اهورا کامپیوتر', max_length=200, verbose_name='شعار / تگ\u200cلاین')),
                ('about_text', models.TextField(blank=True, default='بیش از ۱۰ سال تجربه در فروش و تعمیر تخصصی سیستم\u200cهای کامپیوتری، لپ\u200cتاپ و شبکه.', verbose_name='درباره ما')),
                ('address', models.CharField(default='تهران، خیابان انقلاب، نرسیده به میدان فردوسی، پلاک ۱۲، فروشگاه اهورا کامپیوتر', max_length=300, verbose_name='آدرس فروشگاه')),
                ('phone', models.CharField(default='021-66123456', max_length=30, verbose_name='شماره تماس ثابت')),
                ('mobile', models.CharField(blank=True, default='0912-1234567', max_length=30, verbose_name='شماره موبایل')),
                ('email', models.EmailField(blank=True, default='info@ahooracomputer.example', max_length=254, verbose_name='ایمیل')),
                ('working_hours', models.CharField(default='شنبه تا پنجشنبه ساعت ۹ تا ۲۱', max_length=150, verbose_name='ساعت کاری')),
                ('telegram', models.CharField(blank=True, max_length=100, verbose_name='آیدی تلگرام')),
                ('instagram', models.CharField(blank=True, max_length=100, verbose_name='آیدی اینستاگرام')),
                ('whatsapp', models.CharField(blank=True, max_length=30, verbose_name='شماره واتس\u200cاپ')),
                ('logo', models.ImageField(blank=True, null=True, upload_to='shop/', verbose_name='لوگو')),
            ],
            options={
                'verbose_name': 'اطلاعات فروشگاه',
                'verbose_name_plural': 'اطلاعات فروشگاه (فقط یک رکورد)',
            },
        ),
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='نام محصول')),
                ('slug', models.SlugField(max_length=220, unique=True, verbose_name='اسلاگ')),
                ('short_description', models.CharField(blank=True, max_length=250, verbose_name='توضیح کوتاه')),
                ('description', models.TextField(blank=True, verbose_name='توضیحات کامل')),
                ('price', models.DecimalField(decimal_places=0, max_digits=12, verbose_name='قیمت (تومان)')),
                ('old_price', models.DecimalField(blank=True, decimal_places=0, max_digits=12, null=True, verbose_name='قیمت قبل از تخفیف')),
                ('image', models.ImageField(blank=True, null=True, upload_to='products/', verbose_name='تصویر محصول')),
                ('stock', models.PositiveIntegerField(default=0, verbose_name='موجودی')),
                ('is_featured', models.BooleanField(default=False, verbose_name='محصول ویژه')),
                ('is_active', models.BooleanField(default=True, verbose_name='فعال / نمایش داده شود')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت')),
                ('category', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='products', to='shop.category', verbose_name='دسته\u200cبندی')),
            ],
            options={
                'verbose_name': 'محصول',
                'verbose_name_plural': 'محصولات',
                'ordering': ['-created_at'],
            },
        ),
    ]
