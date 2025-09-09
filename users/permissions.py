# users/permissions.py
from rest_framework import permissions

class IsAdminOrAgent(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.user.is_superuser:
            return True
        if request.user.groups.filter(name='Agent').exists():
            return True
        return False
    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)