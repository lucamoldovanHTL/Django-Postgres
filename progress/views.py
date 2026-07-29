from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from progress.permissions import IsOwnerOrReadOnly
from progress.serializers import ProgressSerializer
from progress.services import ProgressService


class ProgressViewSet(viewsets.ModelViewSet):
    serializer_class = ProgressSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return ProgressService.queryset_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
