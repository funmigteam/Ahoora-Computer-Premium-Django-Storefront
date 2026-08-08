from django import template
from django.utils.safestring import mark_safe

register = template.Library()

ICONS = {
    'laptop': '<svg viewBox="0 0 24 24"><path d="M4 5h16a1 1 0 011 1v9H3V6a1 1 0 011-1z" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M1 19h22l-1.5-2.5h-19L1 19z" fill="currentColor"/></svg>',
    'cpu': '<svg viewBox="0 0 24 24"><rect x="7" y="7" width="10" height="10" rx="1" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 2v3M12 2v3M15 2v3M9 19v3M12 19v3M15 19v3M2 9h3M2 12h3M2 15h3M19 9h3M19 12h3M19 15h3" stroke="currentColor" stroke-width="1.5"/></svg>',
    'mouse': '<svg viewBox="0 0 24 24"><rect x="7" y="2" width="10" height="20" rx="5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 2v7" stroke="currentColor" stroke-width="1.5"/></svg>',
    'keyboard': '<svg viewBox="0 0 24 24"><rect x="2" y="6" width="20" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M6 14h12" stroke="currentColor" stroke-width="1.5"/></svg>',
    'monitor': '<svg viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="13" rx="1" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 21h8M12 17v4" stroke="currentColor" stroke-width="1.5"/></svg>',
    'printer': '<svg viewBox="0 0 24 24"><path d="M6 9V3h12v6M6 18H4a1 1 0 01-1-1v-6a1 1 0 011-1h16a1 1 0 011 1v6a1 1 0 01-1 1h-2" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="6" y="14" width="12" height="7" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    'network': '<svg viewBox="0 0 24 24"><circle cx="12" cy="4" r="2" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="5" cy="20" r="2" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="19" cy="20" r="2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 6v6M12 12L6 18M12 12l6 6" stroke="currentColor" stroke-width="1.5"/></svg>',
    'repair': '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 00-5.6 5.6L3 18l3 3 6.1-6.1a4 4 0 005.6-5.6l-2.5 2.5-2-2 2.5-2.5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'upgrade': '<svg viewBox="0 0 24 24"><path d="M12 21V7M6 13l6-6 6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M4 3h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    'software': '<svg viewBox="0 0 24 24"><path d="M8 9l-3 3 3 3M16 9l3 3-3 3M13 6l-2 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'data': '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="8" ry="3" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M4 5v14c0 1.66 3.58 3 8 3s8-1.34 8-3V5M4 12c0 1.66 3.58 3 8 3s8-1.34 8-3" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    'support': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="12" r="3.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5 5l3.5 3.5M19 5l-3.5 3.5M5 19l3.5-3.5M19 19l-3.5-3.5" stroke="currentColor" stroke-width="1.5"/></svg>',
    'tools': '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 00-5.6 5.6L3 18l3 3 6.1-6.1a4 4 0 005.6-5.6l-2.5 2.5-2-2 2.5-2.5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'location': '<svg viewBox="0 0 24 24"><path d="M12 22s7-7.2 7-12.5A7 7 0 105 9.5C5 14.8 12 22 12 22z" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="9.5" r="2.3" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    'phone': '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'clock': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 7v5l3.5 2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'mail': '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3 7l9 6 9-6" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    'telegram': '<svg viewBox="0 0 24 24"><path d="M21 4L2.5 11.5 9 13.5m12-9.5L16.5 20 9 13.5m12-9.5L9 13.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'instagram': '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
    'whatsapp': '<svg viewBox="0 0 24 24"><path d="M4 20l1.4-4.2A8 8 0 1112 20a8 8 0 01-4.7-1.5L4 20z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'send': '<svg viewBox="0 0 24 24"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'check': '<svg viewBox="0 0 24 24"><path d="M5 12l5 5L20 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'star': '<svg viewBox="0 0 24 24"><path d="M12 2l3.1 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.8l-6.4 3.6 1.5-7.1L1.7 9.4l7.2-.8L12 2z" fill="currentColor"/></svg>',
    'cart': '<svg viewBox="0 0 24 24"><circle cx="9" cy="21" r="1.5" fill="currentColor"/><circle cx="18" cy="21" r="1.5" fill="currentColor"/><path d="M2 3h2l2.6 12.4a2 2 0 002 1.6h8.8a2 2 0 002-1.6L22 7H6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    'search': '<svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M21 21l-5-5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'menu': '<svg viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    'chip': '<svg viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="1" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 6V3M15 6V3M9 21v-3M15 21v-3M6 9H3M6 15H3M21 9h-3M21 15h-3" stroke="currentColor" stroke-width="1.5"/></svg>',
}


@register.simple_tag
def svg_icon(name, css_class=''):
    """آیکون SVG محلی را برمی‌گرداند - بدون نیاز به فونت‌آیکون آنلاین یا CDN"""
    svg = ICONS.get(name, ICONS['tools'])
    svg = svg.replace('<svg ', f'<svg class="icon {css_class}" ', 1)
    return mark_safe(svg)


@register.filter
def toman(value):
    """قیمت را با جداکننده هزارگان و واحد تومان نمایش می‌دهد"""
    try:
        value = int(value)
    except (TypeError, ValueError):
        return value
    return f'{value:,}'.replace(',', '٬') + ' تومان'
