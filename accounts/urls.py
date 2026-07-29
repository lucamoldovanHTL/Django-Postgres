"""URL routing for accounts app."""

from rest_framework.routers import DefaultRouter

from accounts.views import AuthViewSet

router = DefaultRouter()
router.register('', AuthViewSet, basename='auth')

urlpatterns = router.urls
