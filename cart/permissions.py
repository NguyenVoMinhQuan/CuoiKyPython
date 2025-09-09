from rest_framework import permissions


class IsOwnerOfCart(permissions.BasePermission):
    """
    Chỉ người sở hữu giỏ hàng mở được giỏ hàng của mình
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return obj.user == request.user
        return obj.user == request.user


class IsCustomerOnly(permissions.BasePermission):
    """
    Cho phép truy cập nếu người dùng là Customer (không phải Admin hay Agent).
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and not request.user.is_superuser and not request.user.groups.filter(
            name='Agent').exists()