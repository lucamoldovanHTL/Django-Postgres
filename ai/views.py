from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from ai.serializers import ContextInputSerializer, GoalInputSerializer, TextInputSerializer
from ai.services import AIService


class AIViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    service = AIService()

    @action(detail=False, methods=['post'])
    def summarize(self, request):
        serializer = TextInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response({'summary': self.service.summarize_text(serializer.validated_data['text'])}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def flashcards(self, request):
        serializer = TextInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response({'flashcards': self.service.generate_flashcards(serializer.validated_data['text'])}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def quiz(self, request):
        serializer = TextInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response({'quiz': self.service.generate_quiz(serializer.validated_data['text'])}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], url_path='learning-plan')
    def learning_plan(self, request):
        serializer = GoalInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response({'plan': self.service.generate_learning_plan(serializer.validated_data['goals'])}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], url_path='study-schedule')
    def study_schedule(self, request):
        serializer = ContextInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response({'schedule': self.service.generate_study_schedule(serializer.validated_data['context'])}, status=status.HTTP_200_OK)
