from rest_framework.routers import DefaultRouter

from planner.views import PlannerTaskViewSet

router = DefaultRouter()
router.register('', PlannerTaskViewSet, basename='planner')

urlpatterns = router.urls
