from django.core.management.base import BaseCommand
from shop.models import Product

class Command(BaseCommand):
    help = 'Add Correct pen product.'

    def handle(self, *args, **kwargs):
        obj, created = Product.objects.get_or_create(
            name='Correct pen',
            defaults={
                'description': 'Correction pen for fixing writing mistakes.',
                'price': 35.00,
                'stock': 120,
                'is_bundle': False
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Added: Correct pen'))
        else:
            self.stdout.write(self.style.WARNING('Already exists: Correct pen'))
