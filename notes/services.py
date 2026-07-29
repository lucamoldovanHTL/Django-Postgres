from django.db.models import QuerySet

from notes.models import Note


class NoteService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[Note]:
        return Note.objects.select_related('subject', 'owner').filter(owner=user).order_by('-updated_at')
