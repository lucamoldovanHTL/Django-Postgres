from rest_framework.routers import DefaultRouter

from progress.views import ProgressViewSet

router = DefaultRouter()
router.register('', ProgressViewSet, basename='progress')

urlpatterns = router.urls
