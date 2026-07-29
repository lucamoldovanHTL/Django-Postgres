from django.db.models import QuerySet

from flashcards.models import Flashcard


class FlashcardService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[Flashcard]:
        return Flashcard.objects.select_related('subject').filter(owner=user)
