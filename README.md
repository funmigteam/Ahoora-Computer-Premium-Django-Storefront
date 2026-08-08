# Ahoora Computer — Premium Django Storefront

> **Persian-first computer retail and technical-services experience, built for speed, trust, and a cinematic presence.**

[![Django](https://img.shields.io/badge/Django-4.2%2B-0C4B33?style=flat-square&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Database](https://img.shields.io/badge/Database-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-Proprietary-EF4444?style=flat-square)](LICENSE)

<div dir="rtl">

## اهورا کامپیوتر چیست؟

**اهورا کامپیوتر** یک ویترین مدرن، پرانرژی و فارسی‌محور برای فروش تجهیزات کامپیوتری و ارائه خدمات فنی است. این پروژه با Django ساخته شده تا مدیریت محصولات، خدمات و اطلاعات فروشگاه را از پنل ادمین ساده و حرفه‌ای کند—بدون وابستگی نمایشی به CDN یا سرویس‌های خارجی.

از فروش لپ‌تاپ و قطعات تا تعمیرات تخصصی، ارتقای سیستم، شبکه و بازیابی اطلاعات؛ همه‌چیز در یک تجربهٔ یکپارچه و سینمایی کنار هم قرار گرفته است.

</div>

## Why it stands out

- **Cinematic front-end** — animated particle canvas, typewriter hero, scrolling reveals, 3D tilt cards, counters, and a glass-style adaptive header.
- **Offline-ready visual experience** — no Bootstrap, Google Fonts, icon kit, or front-end CDN dependency. Styles, scripts, and SVG icons are served locally.
- **Store catalogue** — categories, product pages, pricing, previous-price discounts, availability, featured products, search, and filters.
- **Technical services** — dedicated service offerings for repairs, upgrades, software, networking, data recovery, and support.
- **Content under your control** — Django Admin manages store information, products, services, categories, uploads, and incoming messages.
- **Persian-native setup** — Persian language configuration, Tehran timezone, and prices structured in Toman.

## Stack

| Layer | Technology |
| --- | --- |
| Backend | Python · Django 4.2–5.0 |
| Database | SQLite |
| Media | Pillow |
| Front-end | Django Templates · Local CSS · Vanilla JavaScript · Inline/local SVG |

## Quick start

```bash
# Clone or enter the project directory
cd aria_computer

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Prepare the database
python manage.py migrate

# Optional but recommended: populate the store with demo content
python manage.py seed_data

# Create an administrator account
python manage.py createsuperuser

# Launch the development server
python manage.py runserver
```

Open the storefront at **http://127.0.0.1:8000/** and the administration panel at **http://127.0.0.1:8000/admin/**.

<div dir="rtl">

## راه‌اندازی سریع

```bash
# وارد پوشهٔ پروژه شوید
cd aria_computer

# محیط مجازی بسازید و فعال کنید
python -m venv venv
source venv/bin/activate       # ویندوز: venv\Scripts\activate

# وابستگی‌ها را نصب کنید
pip install -r requirements.txt

# پایگاه‌داده را آماده کنید
python manage.py migrate

# اختیاری اما پیشنهادی: داده‌های نمونه را وارد کنید
python manage.py seed_data

# حساب مدیر بسازید
python manage.py createsuperuser

# سرور توسعه را اجرا کنید
python manage.py runserver
```

سایت در آدرس **http://127.0.0.1:8000/** و پنل مدیریت در **http://127.0.0.1:8000/admin/** در دسترس است.

## مدیریت محتوا

پس از ورود به پنل مدیریت، می‌توانید این بخش‌ها را بی‌نیاز از تغییر کد ویرایش کنید:

- **اطلاعات فروشگاه:** نام، شعار، معرفی، آدرس، تلفن، ساعت کاری، لوگو و شبکه‌های اجتماعی
- **محصولات:** دسته‌بندی، قیمت، قیمت قبل از تخفیف، موجودی، تصویر و وضعیت نمایش
- **خدمات:** شرح خدمات، قیمت شروع و ترتیب نمایش
- **پیام‌های تماس:** پیام‌های ثبت‌شده از فرم تماس سایت

> مدل «اطلاعات فروشگاه» به‌صورت تک‌رکوردی طراحی شده است؛ یعنی یک هویت واحد و منسجم برای ویترین شما حفظ می‌شود.

## معماری پروژه

```text
aria_computer/
├── aria_computer/              # تنظیمات، URLها و ورودی‌های Django
├── shop/
│   ├── models.py               # محصولات، خدمات، دسته‌ها، اطلاعات فروشگاه و پیام‌ها
│   ├── views.py                # منطق صفحات فروشگاه
│   ├── templates/shop/         # قالب‌های صفحه‌های اصلی، محصول، خدمات و تماس
│   ├── static/shop/            # CSS، JavaScript و SVGهای کاملاً محلی
│   └── management/commands/    # دستور seed_data برای محتوای نمونه
├── requirements.txt
└── manage.py
```

## نکتهٔ مهم: اجرا با اینترنت محدود

رابط کاربری پروژه برای کارکرد مستقل از اینترنت طراحی شده است. هیچ فونت، آیکون، کتابخانهٔ CSS/JS یا CDN خارجی در صفحه‌ها فراخوانی نمی‌شود. تنها اتصال اولیهٔ موردنیاز، نصب پکیج‌های Python با `pip install -r requirements.txt` است.

## آماده‌سازی برای Production

پیش از استقرار روی سرور واقعی، حتماً این موارد را انجام دهید:

1. `SECRET_KEY` را در `aria_computer/settings.py` با مقدار امن و محرمانه جایگزین کنید.
2. مقدار `DEBUG` را روی `False` بگذارید.
3. دامنه‌های مجاز را در `ALLOWED_HOSTS` تعریف کنید.
4. فایل‌های استاتیک را جمع‌آوری کنید:

```bash
python manage.py collectstatic
```

</div>

## License

This project is proprietary and is provided for educational viewing only. See [LICENSE](LICENSE) for the full terms.

<div dir="rtl">

این پروژه اختصاصی است و فقط برای مشاهده و اهداف آموزشی ارائه شده است. متن کامل شرایط در فایل [LICENSE](LICENSE) قرار دارد.

</div>

---

<div align="center">
  Built with precision for <strong>Ahoora Computer</strong> · © 2026 FUNMIG
</div>
