from rest_framework.routers import DefaultRouter

from quizzes.views import QuizViewSet

router = DefaultRouter()
router.register('', QuizViewSet, basename='quizzes')

urlpatterns = router.urls
