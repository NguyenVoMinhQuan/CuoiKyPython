# cart/models.py
from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model
from products.models import Product

User = get_user_model()

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart of {self.user.username}"

    @property
    def get_total_cart_price(self):
        return sum(item.total_price for item in self.items.all())

    @property
    def get_total_cart_price_vnd(self):
        return self.get_total_cart_price * settings.USD_TO_VND_RATE

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ('cart', 'product')

    def __str__(self):
        return f"{self.quantity} x {self.product.name} in {self.cart.user.username}'s cart"

    @property
    def total_price(self):
        return self.quantity * self.product.price

    @property
    def total_price_vnd(self):
        # Chuyển đổi tổng giá mặt hàng trong giỏ sang VND
        return self.total_price * settings.USD_TO_VND_RATE