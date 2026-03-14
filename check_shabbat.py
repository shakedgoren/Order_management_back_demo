import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jahnon.settings')
django.setup()

from api.models import Shabbat

def check_shabbat():
    shabbats = Shabbat.objects.all()[:5]
    print(f"Total Shabbats: {Shabbat.objects.count()}")
    for s in shabbats:
        print(f" - ID: {s.id}, Date: {s.date}, Open: {s.is_open}")

if __name__ == '__main__':
    check_shabbat()
