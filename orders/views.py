from django.shortcuts import render


from rest_framework import viewsets, status, generics
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderUpdateStatusSerializer
from .permissions import IsOwnerOfOrder, IsAdminOrAgentOrOwnerReadOnly
from cart.models import Cart, CartItem
from products.models import Product

from django.db import transaction


class OrderViewSet(viewsets.GenericViewSet,
                   generics.RetrieveAPIView,
                   generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsAdminOrAgentOrOwnerReadOnly]

    def get_queryset(self):
        # Admin/Agent xem tất cả, Customer chỉ xem đơn hàng của mình
        if self.request.user.is_superuser or self.request.user.groups.filter(name='Agent').exists():
            return Order.objects.all()
        return Order.objects.filter(user=self.request.user)

    def get_object(self):
        # Lấy order dựa trên PK và kiểm tra quyền
        obj = super().get_object()
        self.check_object_permissions(self.request, obj)
        return obj

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated, IsOwnerOfOrder])
    def create_order_from_cart(self, request):
        """
        Tạo đơn hàng từ giỏ hàng của người dùng hiện tại.
        """
        user = request.user
        try:
            cart = Cart.objects.get(user=user)
        except Cart.DoesNotExist:
            return Response({"detail": "Cart not found for this user."}, status=status.HTTP_404_NOT_FOUND)

        cart_items = cart.items.all()
        if not cart_items:
            return Response({"detail": "Cart is empty."}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            # Tạo đơn hàng mới
            order = Order.objects.create(user=user, status='pending', total_amount=0)
            total_amount = 0

            # Di chuyển các mặt hàng từ giỏ hàng sang đơn hàng
            for item in cart_items:
                # Kiểm tra số lượng tồn kho
                if item.product.stock < item.quantity:
                    transaction.set_rollback(True)
                    return Response(
                        {
                            "detail": f"Not enough stock for product {item.product.name}. Available: {item.product.stock}, Requested: {item.quantity}"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price_at_purchase=item.product.price
                )
                total_amount += item.quantity * item.product.price

                # Cập nhật số lượng tồn kho sản phẩm
                item.product.stock -= item.quantity
                item.product.save()

            order.total_amount = total_amount
            order.save()

            # Xóa các mặt hàng trong giỏ hàng sau khi đã đặt hàng
            cart_items.delete()

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['patch'], serializer_class=OrderUpdateStatusSerializer,
            permission_classes=[IsAuthenticated, IsAdminUser])
    def update_status(self, request, pk=None):
        """
        Cập nhật trạng thái của đơn hàng (chỉ Admin).
        """
        order = self.get_object()
        serializer = self.get_serializer(order, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)