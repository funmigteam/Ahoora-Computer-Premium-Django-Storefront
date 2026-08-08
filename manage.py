#!/usr/bin/env python
"""ابزار خط فرمان مدیریت جنگو."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aria_computer.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "جنگو نصب نیست یا فعال نشده. مطمئن شوید محیط مجازی را فعال کرده‌اید "
            "و دستور pip install -r requirements.txt را اجرا کرده‌اید."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
