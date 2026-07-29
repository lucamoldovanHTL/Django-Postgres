from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from flashcards.permissions import IsOwnerOrReadOnly
from flashcards.serializers import FlashcardSerializer
from flashcards.services import FlashcardService


class FlashcardViewSet(viewsets.ModelViewSet):
    serializer_class = FlashcardSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return FlashcardService.queryset_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
