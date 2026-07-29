from django.contrib import admin

from planner.models import PlannerTask


@admin.register(PlannerTask)
class PlannerTaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'priority', 'status', 'due_date')
    list_filter = ('priority', 'status')
