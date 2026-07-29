from django.db.models import QuerySet

from planner.models import PlannerTask


class PlannerTaskService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[PlannerTask]:
        return PlannerTask.objects.filter(owner=user).order_by('due_date')
