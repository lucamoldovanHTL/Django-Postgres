from django.db.models import QuerySet

from quizzes.models import Quiz


class QuizService:
    @staticmethod
    def queryset_for_user(user) -> QuerySet[Quiz]:
        return Quiz.objects.select_related('subject').prefetch_related('questions').filter(owner=user)
