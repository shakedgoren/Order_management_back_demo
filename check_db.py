import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jahnon.settings')
django.setup()

from django.db import connection

def check_db():
    print(f"DATABASE HOST: {connection.settings_dict.get('HOST')}")
    print(f"DATABASE NAME: {connection.settings_dict.get('NAME')}")
    
    from django.contrib.auth.models import User
    users = User.objects.all()
    print(f"Total Users: {users.count()}")
    for user in users:
        print(f" - {user.username} (Staff: {user.is_staff}, Superuser: {user.is_superuser})")

if __name__ == '__main__':
    check_db()
