"""Service layer for subjects."""

from __future__ import annotations

from django.db.models import QuerySet

from subjects.models import Subject


class SubjectService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[Subject]:
        return Subject.objects.filter(owner=user).order_by('name')

    @staticmethod
    def create_subject(*, owner, **data) -> Subject:
        return Subject.objects.create(owner=owner, **data)
