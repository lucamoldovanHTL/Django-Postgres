from django.db.models import QuerySet

from courses.models import Course


class CourseService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[Course]:
        return Course.objects.select_related('subject').filter(subject__owner=user).order_by('title')
