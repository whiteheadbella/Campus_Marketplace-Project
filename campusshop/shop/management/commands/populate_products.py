from django.core.management.base import BaseCommand
from shop.models import Product

class Command(BaseCommand):
    help = 'Populate the database with campus essentials and bundles.'

    def handle(self, *args, **kwargs):
        products = [
            {
                'name': 'Campus Essentials Bundle',
                'description': 'A bundle of must-have items for students: Notebooks, Gel pens, Highlighters, Sticky notes.',
                'price': 299.00,
                'stock': 50,
                'is_bundle': True
            },
            {
                'name': 'Notebooks',
                'description': 'Pack of 5 ruled notebooks for all your classes.',
                'price': 120.00,
                'stock': 100,
                'is_bundle': False
            },
            {
                'name': 'Gel pens',
                'description': 'Set of 10 smooth-writing gel pens in assorted colors.',
                'price': 80.00,
                'stock': 200,
                'is_bundle': False
            },
            {
                'name': 'Highlighters',
                'description': 'Pack of 5 vibrant highlighters for note-taking.',
                'price': 60.00,
                'stock': 150,
                'is_bundle': False
            },
            {
                'name': 'Sticky notes',
                'description': 'Colorful sticky notes for reminders and bookmarks.',
                'price': 40.00,
                'stock': 180,
                'is_bundle': False
            },
        ]
        for prod in products:
            obj, created = Product.objects.get_or_create(name=prod['name'], defaults=prod)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Added: {prod['name']}"))
            else:
                self.stdout.write(self.style.WARNING(f"Already exists: {prod['name']}"))
