from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from courses.permissions import IsOwnerOrReadOnly
from courses.serializers import CourseSerializer
from courses.services import CourseService


class CourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return CourseService.queryset_for_user(self.request.user)
