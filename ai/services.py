"""Service layer for AI feature orchestration."""

from __future__ import annotations

from ai.client import AIClient


class AIService:
    def __init__(self, client: AIClient | None = None) -> None:
        self.client = client or AIClient()

    def summarize_text(self, text: str) -> str:
        return self.client.summarize_text(text)

    def generate_flashcards(self, text: str) -> list[dict[str, str]]:
        return self.client.generate_flashcards(text)

    def generate_quiz(self, text: str) -> dict[str, object]:
        return self.client.generate_quiz(text)

    def generate_learning_plan(self, goals: str) -> dict[str, object]:
        return self.client.generate_learning_plan(goals)

    def generate_study_schedule(self, context: str) -> dict[str, object]:
        return self.client.generate_study_schedule(context)
