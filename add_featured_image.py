#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lawblog.settings')
django.setup()

from blog.models import Post
from django.core.files.base import ContentFile
from PIL import Image
import io

# Get first published post
post = Post.objects.filter(status='published').first()

if post:
    print(f"✓ Found post: {post.title}")
    print(f"✓ Post ID: {post.id}")
    print(f"✓ Current featured image: {post.featured_image if post.featured_image else 'None'}")
    print(f"\n📝 To add the Constitution image:")
    print(f"1. Go to http://localhost:8000/admin/")
    print(f"2. Click: 'Blog' in left sidebar")
    print(f"3. Click: 'Posts'")
    print(f"4. Click on: '{post.title}'")
    print(f"5. Scroll down to 'Featured image' field")
    print(f"6. Click 'Choose File'")
    print(f"7. Select the Constitution image you provided")
    print(f"8. Click 'Save' button at the bottom right")
    print(f"\n✨ The image will appear on your blog homepage and article page!")
else:
    print("❌ No published post found")
