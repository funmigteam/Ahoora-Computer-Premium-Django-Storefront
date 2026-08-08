from .models import ShopInfo


def shop_info(request):
    """این context processor باعث می‌شود اطلاعات فروشگاه (آدرس، تلفن و ...) در تمام تمپلیت‌ها بدون نیاز به پاس دادن دستی در دسترس باشد."""
    return {'shop_info': ShopInfo.load()}
