from django.shortcuts import render




from rest_framework import viewsets
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from .permissions import IsAdminOrAgentOrReadOnly, IsAdminOrAgent

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrAgentOrReadOnly] # Chỉ Admin/Agent được CRUD, Customer được xem

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrAgentOrReadOnly] # Chỉ Admin/Agent được CRUD, Customer được xem