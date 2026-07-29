from rest_framework.routers import DefaultRouter

from ai.views import AIViewSet

router = DefaultRouter()
router.register('', AIViewSet, basename='ai')

urlpatterns = router.urls
