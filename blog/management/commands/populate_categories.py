from django.core.management.base import BaseCommand
from blog.models import Category


class Command(BaseCommand):
    help = 'Populate initial blog categories'

    def handle(self, *args, **options):
        categories_data = [
            {
                'name': 'Constitutional Law',
                'slug': 'constitutional-law',
                'description': 'Articles on constitutional provisions, amendments, and judicial interpretations'
            },
            {
                'name': 'Fundamental Rights',
                'slug': 'fundamental-rights',
                'description': 'Analysis of Articles 12-35 and their constitutional significance'
            },
            {
                'name': 'Directive Principles',
                'slug': 'directive-principles',
                'description': 'Exploration of Articles 36-51 and their implementation'
            },
            {
                'name': 'Judiciary & Courts',
                'slug': 'judiciary-courts',
                'description': 'Court systems, jurisdiction, and landmark judgments'
            },
            {
                'name': 'Union & State Relations',
                'slug': 'union-state-relations',
                'description': 'Federalism, division of powers, and inter-state relations'
            },
            {
                'name': 'Amendments & Developments',
                'slug': 'amendments-developments',
                'description': 'Recent constitutional amendments, bills, and legal developments'
            },
            {
                'name': 'Explainers for Students',
                'slug': 'explainers-students',
                'description': 'Simplified explanations of complex legal concepts for learners'
            },
        ]

        created_count = 0
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={
                    'name': cat_data['name'],
                    'description': cat_data['description']
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created category: {category.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'✗ Category already exists: {category.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n✓ Successfully created {created_count} categories!')
        )
