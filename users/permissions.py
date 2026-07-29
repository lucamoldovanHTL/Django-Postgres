"""Permissions for user resources."""

from __future__ import annotations

from rest_framework.permissions import BasePermission


class IsSelfOrAdmin(BasePermission):
    """Allow users to access their own records or admins to access all."""

    def has_object_permission(self, request, view, obj) -> bool:
        return bool(request.user and (request.user.is_staff or obj.id == request.user.id))
