"""Business logic for users app."""

from __future__ import annotations

from django.contrib.auth import get_user_model
from django.db.models import QuerySet

User = get_user_model()


class UserService:
    """User-related service helpers."""

    @staticmethod
    def queryset_for_user(user) -> QuerySet:
        if user.is_staff:
            return User.objects.all().order_by('-created_at')
        return User.objects.filter(id=user.id)
