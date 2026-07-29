from django.db.models import QuerySet

from progress.models import Progress


class ProgressService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[Progress]:
        return Progress.objects.select_related('subject').filter(owner=user)
