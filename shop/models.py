from django.db import models
from django.urls import reverse


class Category(models.Model):
    """دسته‌بندی محصولات (مثل: لپ‌تاپ، قطعات، لوازم جانبی)"""
    name = models.CharField('نام دسته‌بندی', max_length=100)
    slug = models.SlugField('اسلاگ', max_length=120, unique=True)
    icon_class = models.CharField(
        'کلاس آیکون', max_length=50, blank=True,
        help_text='مثال: laptop, cpu, mouse, network (برای نمایش آیکون SVG داخلی)'
    )

    class Meta:
        verbose_name = 'دسته‌بندی'
        verbose_name_plural = 'دسته‌بندی‌ها'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    """محصول قابل نمایش در فروشگاه"""
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='products', verbose_name='دسته‌بندی'
    )
    name = models.CharField('نام محصول', max_length=200)
    slug = models.SlugField('اسلاگ', max_length=220, unique=True)
    short_description = models.CharField('توضیح کوتاه', max_length=250, blank=True)
    description = models.TextField('توضیحات کامل', blank=True)
    price = models.DecimalField('قیمت (تومان)', max_digits=12, decimal_places=0)
    old_price = models.DecimalField(
        'قیمت قبل از تخفیف', max_digits=12, decimal_places=0, null=True, blank=True
    )
    image = models.ImageField('تصویر محصول', upload_to='products/', blank=True, null=True)
    stock = models.PositiveIntegerField('موجودی', default=0)
    is_featured = models.BooleanField('محصول ویژه', default=False)
    is_active = models.BooleanField('فعال / نمایش داده شود', default=True)
    created_at = models.DateTimeField('تاریخ ثبت', auto_now_add=True)

    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_detail', kwargs={'slug': self.slug})

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return int(100 - (self.price * 100 / self.old_price))
        return 0

    @property
    def in_stock(self):
        return self.stock > 0


class Service(models.Model):
    """خدمات کامپیوتری (تعمیر، نصب، پشتیبانی و ...)"""
    title = models.CharField('عنوان خدمت', max_length=150)
    slug = models.SlugField('اسلاگ', max_length=170, unique=True)
    description = models.TextField('توضیحات')
    icon_class = models.CharField(
        'کلاس آیکون', max_length=50, default='tools',
        help_text='یکی از: repair, upgrade, software, network, data, support'
    )
    price_from = models.DecimalField(
        'شروع قیمت از (تومان)', max_digits=12, decimal_places=0, null=True, blank=True
    )
    order = models.PositiveIntegerField('ترتیب نمایش', default=0)
    is_active = models.BooleanField('فعال', default=True)

    class Meta:
        verbose_name = 'خدمت'
        verbose_name_plural = 'خدمات'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class ShopInfo(models.Model):
    """
    اطلاعات فروشگاه - این مدل به‌صورت تکی (Singleton) استفاده می‌شود.
    فقط یک رکورد از این مدل باید در دیتابیس وجود داشته باشد.
    """
    shop_name = models.CharField('نام فروشگاه', max_length=150, default='فروشگاه و خدمات کامپیوتری اهورا')
    tagline = models.CharField(
        'شعار / تگ‌لاین', max_length=200,
        default='قدرت، سرعت و اعتماد؛ همه‌جا با اهورا کامپیوتر'
    )
    about_text = models.TextField(
        'درباره ما', blank=True,
        default='بیش از ۱۰ سال تجربه در فروش و تعمیر تخصصی سیستم‌های کامپیوتری، لپ‌تاپ و شبکه.'
    )
    address = models.CharField(
        'آدرس فروشگاه', max_length=300,
        default='تهران، خیابان انقلاب، نرسیده به میدان فردوسی، پلاک ۱۲، فروشگاه اهورا کامپیوتر'
    )
    phone = models.CharField('شماره تماس ثابت', max_length=30, default='021-66123456')
    mobile = models.CharField('شماره موبایل', max_length=30, blank=True, default='0912-1234567')
    email = models.EmailField('ایمیل', blank=True, default='info@ahooracomputer.example')
    working_hours = models.CharField(
        'ساعت کاری', max_length=150, default='شنبه تا پنجشنبه ساعت ۹ تا ۲۱'
    )
    telegram = models.CharField('آیدی تلگرام', max_length=100, blank=True)
    instagram = models.CharField('آیدی اینستاگرام', max_length=100, blank=True)
    whatsapp = models.CharField('شماره واتس‌اپ', max_length=30, blank=True)
    logo = models.ImageField('لوگو', upload_to='shop/', blank=True, null=True)

    class Meta:
        verbose_name = 'اطلاعات فروشگاه'
        verbose_name_plural = 'اطلاعات فروشگاه (فقط یک رکورد)'

    def __str__(self):
        return self.shop_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class ContactMessage(models.Model):
    """پیام‌های ارسالی از فرم تماس با ما"""
    name = models.CharField('نام و نام خانوادگی', max_length=150)
    phone = models.CharField('شماره تماس', max_length=30, blank=True)
    email = models.EmailField('ایمیل', blank=True)
    subject = models.CharField('موضوع', max_length=200, blank=True)
    message = models.TextField('متن پیام')
    created_at = models.DateTimeField('تاریخ ارسال', auto_now_add=True)
    is_read = models.BooleanField('خوانده شده', default=False)

    class Meta:
        verbose_name = 'پیام تماس'
        verbose_name_plural = 'پیام‌های تماس'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject or "بدون موضوع"}'
