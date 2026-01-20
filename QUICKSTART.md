# Quick Start Guide - The Law Blog

## 🎯 5-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
python manage.py migrate
```

### 3. Create Admin User
```bash
python manage.py createsuperuser
# Enter username, email, password when prompted
```

### 4. Run Development Server
```bash
python manage.py runserver
```

### 5. Access the Application
- **Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

---

## 📝 First Steps

### 1. Login to Admin
1. Go to http://localhost:8000/admin
2. Login with your superuser credentials
3. You're now in the Django admin panel

### 2. Create Legal Categories
In Admin → Blog → Categories, create:
- Constitutional Law
- Criminal Law
- Contract Law
- Family Law
- Corporate Law
- Human Rights

### 3. Create an Author (Optional)
1. Go to Admin → Users → Users
2. Create a new user with author role
3. Go to Users → User Profiles
4. Change role to "Author"

### 4. Create Your First Article
1. **As Admin**: Create article directly in Admin → Blog → Posts
2. **As Author**: 
   - Login to website
   - Click "Write Article" in dashboard
   - Fill in article details
   - Submit for review
   - Admin approves/publishes

### 5. Publish and Test
1. Submit or create an article
2. Visit homepage to see featured posts
3. Click on an article to view full content
4. Test like button, comments, sharing

---

## 🔑 Key Features to Try

### For Readers
- ✅ Browse articles by category or tag
- ✅ Search for specific topics
- ✅ Like and comment on articles
- ✅ Subscribe to newsletter
- ✅ View author profiles

### For Authors
- ✅ Create and edit articles
- ✅ Save drafts
- ✅ Submit for review
- ✅ View article statistics
- ✅ Manage profile

### For Admins
- ✅ Review and approve articles
- ✅ Manage users and roles
- ✅ Moderate comments
- ✅ Feature articles
- ✅ View analytics

---

## 🧪 Test Data

### Create Test Articles (via Admin)
```bash
python manage.py shell

# Run these commands in the shell:
from django.contrib.auth.models import User
from blog.models import Category, Post, Tag

# Get or create user
user = User.objects.first()

# Get category
category = Category.objects.first()

# Create tags
tag1, _ = Tag.objects.get_or_create(name="Court Decision")
tag2, _ = Tag.objects.get_or_create(name="Legal Analysis")

# Create article
post = Post.objects.create(
    title="Understanding Constitutional Rights",
    author=user,
    category=category,
    excerpt="An in-depth look at constitutional rights...",
    content="<p>This is a detailed article about constitutional rights...</p>",
    status="published"
)
post.tags.add(tag1, tag2)

print("✅ Test article created!")
exit()
```

---

## 🛠️ Useful Commands

### Database
```bash
# Run migrations
python manage.py migrate

# Create backup
python manage.py dumpdata > backup.json

# Load backup
python manage.py loaddata backup.json
```

### Admin Interface
```bash
# Create superuser
python manage.py createsuperuser

# Change user password
python manage.py changepassword username
```

### Development
```bash
# Run dev server on different port
python manage.py runserver 8080

# Open Django shell
python manage.py shell

# Run tests
python manage.py test
```

### Static Files
```bash
# Collect static files
python manage.py collectstatic

# Clear and collect
python manage.py collectstatic --clear --noinput
```

---

## 🐛 Common Issues

### Issue: "Module not found"
**Solution**:
```bash
pip install -r requirements.txt
```

### Issue: Database locked
**Solution**:
```bash
rm db.sqlite3
python manage.py migrate
```

### Issue: Static files not loading
**Solution**:
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Port 8000 already in use
**Solution**:
```bash
python manage.py runserver 8001
```

---

## 📊 Admin Panel Structure

```
Dashboard
├── Authentication and Authorization
│   └── Users, Groups, Permissions
├── Blog Management
│   ├── Posts (Create, Edit, Delete, Approve)
│   ├── Categories
│   ├── Tags
│   ├── Comments
│   └── Post Likes
├── User Management
│   ├── User Profiles
│   └── Author Upgrade Requests
└── Newsletter
    ├── Subscribers
    └── Newsletters
```

---

## 🚀 Next Steps

After setup, explore:

1. **Admin Panel Features**
   - Managing categories and tags
   - Reviewing and publishing articles
   - Moderating comments
   - Managing users and roles

2. **Frontend Features**
   - Browse articles
   - Search functionality
   - Category filtering
   - Author profiles
   - Comments and ratings

3. **Customization**
   - Update CSS for branding
   - Customize templates
   - Add your content
   - Configure email notifications

4. **Deployment**
   - Setup production environment
   - Configure database
   - Setup email backend
   - Deploy to hosting

---

## 📚 Learn More

- [Full Documentation](README.md)
- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [CKEditor Documentation](https://ckeditor.com/docs/)

---

## 💡 Tips

- Use `python manage.py createsuperuser` to create multiple admin accounts
- Test the site thoroughly before going live
- Regular backups are important
- Monitor logs for errors
- Update dependencies regularly for security

Happy blogging! 🎉
