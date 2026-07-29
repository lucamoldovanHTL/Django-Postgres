from rest_framework.routers import DefaultRouter

from flashcards.views import FlashcardViewSet

router = DefaultRouter()
router.register('', FlashcardViewSet, basename='flashcards')

urlpatterns = router.urls
