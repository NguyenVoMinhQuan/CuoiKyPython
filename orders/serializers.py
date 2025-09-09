from rest_framework import serializers
from .models import Order, OrderItem
from products.serializers import ProductSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    total_item_price_vnd = serializers.DecimalField(max_digits=15, decimal_places=0, read_only=True) # Thêm trường VND

    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'quantity', 'price_at_purchase', 'total_item_price', 'total_item_price_vnd')
        read_only_fields = ('product', 'price_at_purchase', 'total_item_price', 'total_item_price_vnd')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user = serializers.StringRelatedField()
    total_amount_vnd = serializers.DecimalField(max_digits=15, decimal_places=0, read_only=True) # Thêm trường VND

    class Meta:
        model = Order
        fields = ('id', 'user', 'items', 'status', 'total_amount', 'total_amount_vnd', 'created_at', 'updated_at')
        read_only_fields = ('user', 'status', 'total_amount', 'total_amount_vnd', 'created_at', 'updated_at')

class OrderUpdateStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ('status',)