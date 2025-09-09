from rest_framework import serializers
from .models import Category, Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        write_only=True,
        label="Category ID"
    )
    price_vnd = serializers.DecimalField(max_digits=15, decimal_places=0, read_only=True) # Giá gốc VND
    discounted_price_vnd = serializers.DecimalField(max_digits=15, decimal_places=0, read_only=True) # Giá giảm VND

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'stock', 'category_name', 'category',
            'discount_percentage',
            'discounted_price',    # Giá đã giảm (USD)
            'price_vnd',           # Giá gốc VND
            'discounted_price_vnd' # Giá giảm VND
        ]
        read_only_fields = ['created_at', 'updated_at', 'discounted_price', 'price_vnd', 'discounted_price_vnd']