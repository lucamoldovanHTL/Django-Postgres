from django.contrib import admin

from progress.models import Progress


@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'subject', 'completed_percentage', 'xp', 'level')
