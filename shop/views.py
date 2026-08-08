from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Product, Category, Service, ContactMessage
from .forms import ContactForm


def home(request):
    """صفحه اصلی سینمایی و انیمیشنی فروشگاه"""
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
    latest_products = Product.objects.filter(is_active=True)[:8]
    services = Service.objects.filter(is_active=True)[:6]
    categories = Category.objects.all()[:6]
    context = {
        'featured_products': featured_products,
        'latest_products': latest_products,
        'services': services,
        'categories': categories,
    }
    return render(request, 'shop/home.html', context)


def product_list(request):
    """لیست محصولات با امکان فیلتر بر اساس دسته‌بندی و جستجو"""
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()

    category_slug = request.GET.get('category')
    if category_slug:
        products = products.filter(category__slug=category_slug)

    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    paginator = Paginator(products, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'selected_category': category_slug,
        'query': query or '',
    }
    return render(request, 'shop/products.html', context)


def product_detail(request, slug):
    """جزئیات یک محصول"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category, is_active=True
    ).exclude(pk=product.pk)[:4]
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'shop/product_detail.html', context)


def services(request):
    """صفحه خدمات کامپیوتری"""
    service_list = Service.objects.filter(is_active=True)
    context = {'services': service_list}
    return render(request, 'shop/services.html', context)


def contact(request):
    """صفحه تماس با ما شامل آدرس، شماره تلفن و فرم ارسال پیام"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'پیام شما با موفقیت ارسال شد. به‌زودی با شما تماس می‌گیریم.')
            return redirect('shop:contact')
    else:
        form = ContactForm()
    return render(request, 'shop/contact.html', {'form': form})
