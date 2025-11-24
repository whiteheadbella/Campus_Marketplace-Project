from django.core.management.base import BaseCommand
from shop.models import Product
from django.core.files import File
import os
from pathlib import Path

class Command(BaseCommand):
    help = 'Assign sample images to products.'

    def handle(self, *args, **kwargs):
        # Use assign_product_images at the project root (same level as manage.py)
        # Use assign_product_images inside the shop app
        # Use assign_product_images inside the shop app (not management/)
        # Use assign_product_images inside the shop app (no extra shop/)
        # Use assign_product_images inside the shop app (relative to this file)
        # Robust path to campusshop/shop/assign_product_images
        # Use assign_product_images inside the templates/css folder
        shop_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        # Use assign_product_images inside the css folder in the shop app
        # Use pathlib to robustly resolve the path to shop/css/assign_product_images
        image_dir = str((Path(__file__).resolve().parent.parent.parent / 'css' / 'assign_product_images').resolve())
        product_image_map = {
            'Campus Essentials Bundle': 'bundle.jpg',
            'Notebooks': 'notebook.jpeg',
            'Gel pens': 'gel pens.jpg',
            'Highlighters': 'highlighters.jpg',
            'Sticky notes': 'sticky_notes.jpg',
            'Correct pen': 'correct_pen.jpg',
        }
        for product_name, image_file in product_image_map.items():
            try:
                product = Product.objects.get(name=product_name)
                image_path = os.path.join(image_dir, image_file)
                if os.path.exists(image_path):
                    with open(image_path, 'rb') as img:
                        product.image.save(image_file, File(img), save=True)
                    self.stdout.write(self.style.SUCCESS(f"Assigned image to {product_name}"))
                else:
                    self.stdout.write(self.style.WARNING(f"Image not found for {product_name}: {image_path}"))
            except Product.DoesNotExist:
                self.stdout.write(self.style.ERROR(f"Product not found: {product_name}"))
