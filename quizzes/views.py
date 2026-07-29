from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from quizzes.permissions import IsOwnerOrReadOnly
from quizzes.serializers import QuizSerializer
from quizzes.services import QuizService


class QuizViewSet(viewsets.ModelViewSet):
    serializer_class = QuizSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return QuizService.queryset_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
