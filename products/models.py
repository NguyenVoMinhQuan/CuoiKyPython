from django.db import models
from django.conf import settings
from decimal import Decimal

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal('0.0'),
                                              help_text="Discount percentage (e.g., 10.0 for 10%)")

    def __str__(self):
        return self.name

    @property
    def discounted_price(self):
        if self.discount_percentage > Decimal('0'):
            return self.price * (Decimal('1') - self.discount_percentage / Decimal('100'))
        return self.price

    @property
    def price_vnd(self):
        if hasattr(settings, 'USD_TO_VND_RATE'):
            return self.price * settings.USD_TO_VND_RATE
        return self.price

    @property
    def discounted_price_vnd(self):
        if hasattr(settings, 'USD_TO_VND_RATE'):
            return self.discounted_price * settings.USD_TO_VND_RATE
        return self.discounted_price