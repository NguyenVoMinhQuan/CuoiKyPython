from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets, mixins, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
from .permissions import IsOwnerOfCart, IsCustomerOnly
from products.models import Product

class CartViewSet(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated, IsOwnerOfCart, IsCustomerOnly]

    def get_object(self):
        obj, created = Cart.objects.get_or_create(user=self.request.user)
        self.check_object_permissions(self.request, obj)
        return obj

    @action(detail=False, methods=['get'], url_path='my-cart')
    def my_cart(self, request):
        cart = self.get_object()
        serializer = self.get_serializer(cart)
        return Response(serializer.data)


class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated, IsOwnerOfCart, IsCustomerOnly]  # Sẽ override has_object_permission

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return CartItem.objects.filter(cart__user=self.request.user)
        return CartItem.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        cart, created = Cart.objects.get_or_create(user=user)
        product = serializer.validated_data['product']
        quantity = serializer.validated_data['quantity']

        # Kiểm tra xem sản phẩm đã có trong giỏ hàng chưa
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            # Nếu sản phẩm đã tồn tại, tăng số lượng
            cart_item.quantity += quantity
            cart_item.save()
        else:
            # Nếu là sản phẩm mới, lưu với số lượng ban đầu
            cart_item.quantity = quantity
            cart_item.save()

        serializer.instance = cart_item

    def perform_update(self, serializer):
        # Đảm bảo chỉ người dùng sở hữu mới có thể cập nhật CartItem
        instance = self.get_object()
        if instance.cart.user != self.request.user:
            return Response(status=status.HTTP_403_FORBIDDEN)
        serializer.save()

    def perform_destroy(self, instance):
        # Đảm bảo chỉ người dùng sở hữu mới có thể xóa CartItem
        if instance.cart.user != self.request.user:
            return Response(status=status.HTTP_403_FORBIDDEN)
        instance.delete()