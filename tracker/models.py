from django.db import models
from django.utils import timezone
from datetime import timedelta

CATEGORY_CHOICES = [
    ('Medicine', 'Medicine'),
    ('Grocery', 'Grocery'),
    ('Household', 'Household'),
    ('Others', 'Others'),
]

class Item(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Others')
    barcode = models.CharField(max_length=100, blank=True, null=True, help_text="Barcode or QR code value (optional)")
    added_date = models.DateField(auto_now_add=True)
    expiry_date = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def is_expired(self):
        return timezone.now().date() > self.expiry_date

    def days_until_expiry(self):
        remaining = self.expiry_date - timezone.now().date()
        return remaining.days

    def is_near_expiry(self):
        """Items expiring within 7 days"""
        return 0 <= self.days_until_expiry() <= 7

    def __str__(self):
        return f"{self.name} ({self.category})"
class Product(models.Model):
    id = models.AutoField(primary_key=True)
    barcode = models.CharField(max_length=50)
    product_name = models.CharField(max_length=199)

    class Meta:
        db_table = 'products'  # Exact table name in PostgreSQL
        managed = False        # Django won't try to create or migrate it

    def __str__(self):
        return self.product_name
