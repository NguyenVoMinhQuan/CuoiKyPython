from rest_framework import serializers
from products.models import Product
from products.serializers import ProductSerializer
from .models import Cart, CartItem

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source='product',
        write_only=True
    )
    total_price_vnd = serializers.DecimalField(max_digits=15, decimal_places=0, read_only=True) # Thêm trường VND

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity', 'total_price', 'total_price_vnd']
        read_only_fields = ['total_price', 'total_price_vnd']

    def create(self, validated_data):
        product = validated_data['product']
        quantity_to_add = validated_data['quantity']
        user = self.context['request'].user
        cart, created = Cart.objects.get_or_create(user=user)
        cart_item, item_created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': 0}
        )
        new_total_quantity_in_cart = cart_item.quantity + quantity_to_add
        if product.stock < new_total_quantity_in_cart:
            raise serializers.ValidationError(
                {"quantity": f"Not enough {product.name} in stock. Available: {product.stock}, Requested: {new_total_quantity_in_cart}"}
            )
        cart_item.quantity = new_total_quantity_in_cart
        cart_item.save()
        return cart_item

    def update(self, instance, validated_data):
        old_quantity = instance.quantity
        new_quantity = validated_data.get('quantity', old_quantity)
        product = instance.product
        quantity_diff = new_quantity - old_quantity
        if quantity_diff > 0 and product.stock < quantity_diff:
             raise serializers.ValidationError({"quantity": f"Not enough {product.name} in stock to increase by {quantity_diff}. Available: {product.stock}"})
        instance.quantity = new_quantity
        instance.save()
        return instance


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_cart_price = serializers.SerializerMethodField()
    total_cart_price_vnd = serializers.DecimalField(max_digits=15, decimal_places=0, read_only=True) # Thêm trường VND

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'total_cart_price', 'total_cart_price_vnd', 'created_at', 'updated_at']
        read_only_fields = ['user']

    def get_total_cart_price(self, obj):
        return sum(item.total_price for item in obj.items.all())