from django.contrib import admin

from notes.models import Note


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'subject', 'updated_at')
    search_fields = ('title', 'owner__username', 'subject__name')
