from __future__ import annotations

from django.conf import settings
from django.db import models

from subjects.models import Subject


class FlashcardDifficulty(models.TextChoices):
    EASY = 'easy', 'Easy'
    MEDIUM = 'medium', 'Medium'
    HARD = 'hard', 'Hard'


class Flashcard(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='flashcards')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='flashcards')
    question = models.TextField()
    answer = models.TextField()
    difficulty = models.CharField(max_length=20, choices=FlashcardDifficulty.choices, default=FlashcardDifficulty.MEDIUM)

    def __str__(self) -> str:
        return self.question[:50]
