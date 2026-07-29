"""Subject domain models."""

from __future__ import annotations

from django.conf import settings
from django.db import models


class Subject(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subjects')
    name = models.CharField(max_length=120)
    color = models.CharField(max_length=7, default='#2563EB')
    icon = models.CharField(max_length=64, blank=True)

    class Meta:
        unique_together = ('owner', 'name')
        ordering = ('name',)

    def __str__(self) -> str:
        return self.name
