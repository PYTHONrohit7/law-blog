#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lawblog.settings')
django.setup()

from django.contrib.auth.models import User

# Reset admin password
admin = User.objects.get(username='admin')
admin.set_password('admin123')
admin.save()

print("✅ Admin password reset!")
print("\n🔐 Admin Credentials:")
print("Username: admin")
print("Password: admin123")
print("\n🔗 Login URL: http://localhost:8000/admin/")
