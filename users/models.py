from django.db import models
# users/models.py

from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

class User(AbstractUser):
    # Thêm các trường tùy chỉnh nếu cần, ví dụ: phone_number, address
    # Ví dụ: roles = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    # Ở đây chúng ta sẽ dùng Django's built-in groups để quản lý vai trò

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.username

    # Override groups và user_permissions để tránh xung đột
    groups = models.ManyToManyField(
        Group,
        verbose_name=('groups'),
        blank=True,
        help_text=(
            'The groups this user belongs to. A user will get all permissions '
            'granted to each of their groups.'
        ),
        related_name="user_set",
        related_query_name="user",
    )
    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name=('user permissions'),
        blank=True,
        help_text=('Specific permissions for this user.'),
        related_name="user_set",
        related_query_name="user",
    )