from rest_framework import permissions

class IsAdminOrAgent(permissions.BasePermission):
    """
    Cho phép truy cập nếu người dùng là Admin hoặc Agent.
    """
    def has_permission(self, request, view):
        return request.user and (request.user.is_superuser or request.user.groups.filter(name='Agent').exists())

class IsAdminOrAgentOrReadOnly(permissions.BasePermission):
    """
    Cho phép đọc cho tất cả (đã xác thực), nhưng chỉ Admin hoặc Agent mới được sửa/xóa/thêm.
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS: # GET, HEAD, OPTIONS
            return request.user and request.user.is_authenticated
        return request.user and (request.user.is_superuser or request.user.groups.filter(name='Agent').exists())

class IsCustomer(permissions.BasePermission):
    """
    Cho phép truy cập nếu người dùng là Customer.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and not request.user.is_superuser and not request.user.groups.filter(name='Agent').exists()