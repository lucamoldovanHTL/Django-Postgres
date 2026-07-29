from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from notes.permissions import IsOwnerOrReadOnly
from notes.serializers import NoteSerializer
from notes.services import NoteService


class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return NoteService.queryset_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
