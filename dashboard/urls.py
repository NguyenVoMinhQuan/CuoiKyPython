from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('users/', views.dashboard_users, name='users'),
    path('products/', views.dashboard_products, name='products'),
    path('products/import/', views.import_products_from_excel, name='import_products_excel'),
    path('carts/', views.dashboard_cart_management, name='cart_management'),
    path('orders/', views.dashboard_orders_management, name='orders_management'),
]