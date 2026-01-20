#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lawblog.settings')
django.setup()

from django.contrib.auth.models import User

# Check if admin exists
admin_exists = User.objects.filter(username='admin').exists()

if admin_exists:
    print("✓ Admin account already exists")
    print("\n📝 Admin Credentials:")
    print("Username: admin")
    print("Note: If you forgot the password, reset it using:")
    print("python manage.py changepassword admin")
else:
    # Create superuser
    admin = User.objects.create_superuser(
        username='admin',
        email='admin@thelawblog.com',
        password='admin123'
    )
    print("✅ Admin account created!")
    print("\n📝 Admin Credentials:")
    print("Username: admin")
    print("Password: admin123")
    print("\n⚠️  IMPORTANT: Change this password after first login!")
    print("Command: python manage.py changepassword admin")

print("\n🔐 Access Admin Panel:")
print("URL: http://localhost:8000/admin/")
