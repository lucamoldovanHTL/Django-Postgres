from django.contrib import admin

from flashcards.models import Flashcard


@admin.register(Flashcard)
class FlashcardAdmin(admin.ModelAdmin):
    list_display = ('id', 'subject', 'owner', 'difficulty')
    search_fields = ('question', 'answer')
