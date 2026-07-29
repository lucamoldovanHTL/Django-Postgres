from __future__ import annotations

from django.conf import settings
from django.db import models


class PlannerTaskPriority(models.TextChoices):
    LOW = 'low', 'Low'
    MEDIUM = 'medium', 'Medium'
    HIGH = 'high', 'High'


class PlannerTaskStatus(models.TextChoices):
    TODO = 'todo', 'To Do'
    IN_PROGRESS = 'in_progress', 'In Progress'
    DONE = 'done', 'Done'


class PlannerTask(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='planner_tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(blank=True, null=True)
    priority = models.CharField(max_length=20, choices=PlannerTaskPriority.choices, default=PlannerTaskPriority.MEDIUM)
    status = models.CharField(max_length=20, choices=PlannerTaskStatus.choices, default=PlannerTaskStatus.TODO)

    class Meta:
        ordering = ('due_date',)

    def __str__(self) -> str:
        return self.title
