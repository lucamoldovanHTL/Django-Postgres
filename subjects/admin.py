from django.contrib import admin

from subjects.models import Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'color')
    search_fields = ('name', 'owner__username', 'owner__email')
