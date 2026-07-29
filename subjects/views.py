from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from subjects.models import Subject
from subjects.permissions import IsOwnerOrReadOnly
from subjects.serializers import SubjectSerializer
from subjects.services import SubjectService


class SubjectViewSet(viewsets.ModelViewSet):
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return SubjectService.queryset_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
