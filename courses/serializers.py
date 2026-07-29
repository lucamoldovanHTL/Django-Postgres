from rest_framework import serializers

from courses.models import Course
from subjects.serializers import SubjectSerializer


class CourseSerializer(serializers.ModelSerializer):
    subject_detail = SubjectSerializer(source='subject', read_only=True)

    class Meta:
        model = Course
        fields = ('id', 'subject', 'subject_detail', 'title', 'description')
        read_only_fields = ('id',)

    def validate_subject(self, value):
        request = self.context.get('request')
        if request and value.owner_id != request.user.id:
            raise serializers.ValidationError('Invalid subject.')
        return value
