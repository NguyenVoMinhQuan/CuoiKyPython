from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import OrderViewSet

router = DefaultRouter()
router.register(r'', OrderViewSet, basename='order') # Đặt r'' để order id là root của orders/

urlpatterns = [
    path('create-from-cart/', OrderViewSet.as_view({'post': 'create_order_from_cart'}), name='create-order-from-cart'),
    path('<int:pk>/update-status/', OrderViewSet.as_view({'patch': 'update_status'}), name='order-update-status'),
    path('', OrderViewSet.as_view({'get': 'list'}), name='order-list'), # Lấy danh sách order (my-orders hoặc all-orders tùy quyền)
    path('<int:pk>/', OrderViewSet.as_view({'get': 'retrieve'}), name='order-detail'), # Lấy chi tiết order
]