"""Common reusable service utilities."""

from __future__ import annotations

from collections.abc import Iterable


def update_instance(instance, fields: dict[str, object], allowed_fields: Iterable[str]):
    """Safely update model instance fields."""
    for field in allowed_fields:
        if field in fields:
            setattr(instance, field, fields[field])
    instance.save()
    return instance
