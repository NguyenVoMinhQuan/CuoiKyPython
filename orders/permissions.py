from rest_framework import permissions
from users.permissions import IsAdminOrAgent

class IsOwnerOfOrder(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """
    def has_object_permission(self, request, view, obj):

        if request.method in permissions.SAFE_METHODS:
            return True


        return obj.user == request.user

class IsAdminOrAgentOrOwnerReadOnly(permissions.BasePermission):
    """
    # Admin hoặc Agent có toàn quyền
    # Người dùng thông thường chỉ có thể xem (GET, HEAD, OPTIONS)
    """
    def has_permission(self, request, view):

        if IsAdminOrAgent().has_permission(request, view):
            return True


        return request.method in permissions.SAFE_METHODS

    def has_object_permission(self, request, view, obj):

        if IsAdminOrAgent().has_object_permission(request, view, obj):
            return True


        if request.method in permissions.SAFE_METHODS and obj.user == request.user:
            return True

        return False