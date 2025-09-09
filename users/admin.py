from django.contrib import admin

# Register your models here.
# users/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Thêm các trường tùy chỉnh vào danh sách hiển thị trong admin nếu có
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_superuser')
    # Thêm các trường tùy chỉnh vào form chỉnh sửa nếu có
    fieldsets = UserAdmin.fieldsets + (
        # (None, {'fields': ('some_custom_field',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        # (None, {'fields': ('some_custom_field',)}),
    )