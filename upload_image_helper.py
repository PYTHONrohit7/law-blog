#!/usr/bin/env python
import os
import sys
import django
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lawblog.settings')
django.setup()

from blog.models import Post
from django.core.files.base import ContentFile
from PIL import Image
import io
import requests
from datetime import datetime

# Get the first published post
post = Post.objects.filter(status='published').first()

if not post:
    print("❌ No published post found")
    sys.exit(1)

print(f"✓ Found post: {post.title}")

# The image will be uploaded via admin panel
# This is just a helper to show the process
media_dir = Path('media/featured_images')
media_dir.mkdir(parents=True, exist_ok=True)

print(f"\n📁 Media directory ready: {media_dir}")
print(f"✓ Post ID: {post.id}")
print(f"✓ Post slug: {post.slug}")

print(f"\n✅ Your blog is ready to display the Constitution image!")
print(f"📍 The image will appear at: Featured Articles section on homepage")
print(f"\n📝 Upload Steps:")
print(f"1. Visit: http://localhost:8000/admin/")
print(f"2. Go to: Blog > Posts")
print(f"3. Click: '{post.title}'")
print(f"4. Scroll to: 'Featured image'")
print(f"5. Click: 'Choose File'")
print(f"6. Select: Constitution image")
print(f"7. Click: 'Save'")
print(f"\n✨ Done! Image will display on homepage")
