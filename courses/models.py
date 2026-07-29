from __future__ import annotations

from django.db import models

from subjects.models import Subject


class Course(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='courses')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ('title',)

    def __str__(self) -> str:
        return self.title
