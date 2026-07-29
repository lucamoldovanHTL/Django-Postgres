from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from planner.permissions import IsOwnerOrReadOnly
from planner.serializers import PlannerTaskSerializer
from planner.services import PlannerTaskService


class PlannerTaskViewSet(viewsets.ModelViewSet):
    serializer_class = PlannerTaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return PlannerTaskService.queryset_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
