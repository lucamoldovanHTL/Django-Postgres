"""Permissions for accounts app."""

from rest_framework.permissions import AllowAny


class AllowAnyPermission(AllowAny):
    """Permission alias for consistent app-level permissions."""
