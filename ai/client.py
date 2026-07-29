"""OpenAI client placeholders for future integration."""

from __future__ import annotations


class AIClient:
    def summarize_text(self, text: str) -> str:
        return 'Not implemented.'

    def generate_flashcards(self, text: str) -> list[dict[str, str]]:
        return []

    def generate_quiz(self, text: str) -> dict[str, object]:
        return {}

    def generate_learning_plan(self, goals: str) -> dict[str, object]:
        return {}

    def generate_study_schedule(self, context: str) -> dict[str, object]:
        return {}
