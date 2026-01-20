#!/bin/bash

# The Law Blog - Setup Script
# This script sets up the project for initial development

echo "🚀 Setting up The Law Blog..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py migrate

# Create superuser
echo "👤 Creating superuser account..."
python manage.py createsuperuser

# Create initial categories
echo "📂 Creating initial categories..."
python manage.py shell << END
from blog.models import Category

categories = [
    ('Constitutional Law', 'constitutional-law', 'Constitution and fundamental rights'),
    ('Criminal Law', 'criminal-law', 'Criminal justice and offenses'),
    ('Contract Law', 'contract-law', 'Contract formation and enforcement'),
    ('Family Law', 'family-law', 'Marriage, divorce, and family matters'),
    ('Corporate Law', 'corporate-law', 'Business and corporate matters'),
    ('Human Rights', 'human-rights', 'Human rights and civil liberties'),
]

for name, slug, desc in categories:
    Category.objects.get_or_create(
        name=name,
        slug=slug,
        description=desc
    )
    print(f"✅ Created category: {name}")

print("✅ Categories created successfully!")
END

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "✨ Setup complete!"
echo ""
echo "🎯 Next steps:"
echo "1. Start the development server: python manage.py runserver"
echo "2. Visit admin panel: http://localhost:8000/admin"
echo "3. Login with superuser credentials"
echo "4. Create some test articles and enjoy!"
echo ""
echo "Happy blogging! 🎉"
