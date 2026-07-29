"""Common permission classes used across apps."""

from __future__ import annotations

from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsOwnerOrReadOnly(BasePermission):
    """Allow read access to authenticated users and write access to owners."""

    def has_object_permission(self, request, view, obj) -> bool:
        if request.method in SAFE_METHODS:
            return True
        owner_id = getattr(obj, 'owner_id', None)
        if owner_id is None and hasattr(obj, 'subject'):
            owner_id = getattr(obj.subject, 'owner_id', None)
        if owner_id is None and hasattr(obj, 'quiz'):
            owner_id = getattr(obj.quiz, 'owner_id', None)
        return owner_id == request.user.id


class IsOwner(BasePermission):
    """Allow access only to owners."""

    def has_object_permission(self, request, view, obj) -> bool:
        owner_id = getattr(obj, 'owner_id', None)
        if owner_id is None and hasattr(obj, 'subject'):
            owner_id = getattr(obj.subject, 'owner_id', None)
        if owner_id is None and hasattr(obj, 'quiz'):
            owner_id = getattr(obj.quiz, 'owner_id', None)
        return owner_id == request.user.id
