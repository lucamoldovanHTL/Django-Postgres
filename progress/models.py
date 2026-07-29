from __future__ import annotations

from django.conf import settings
from django.db import models

from subjects.models import Subject


class Progress(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='progress_items')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='progress_items')
    completed_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    xp = models.PositiveIntegerField(default=0)
    level = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ('owner', 'subject')

    def __str__(self) -> str:
        return f'{self.owner} - {self.subject}'
