from rest_framework import serializers

from progress.models import Progress
from subjects.serializers import SubjectSerializer


class ProgressSerializer(serializers.ModelSerializer):
    subject_detail = SubjectSerializer(source='subject', read_only=True)

    class Meta:
        model = Progress
        fields = ('id', 'owner', 'subject', 'subject_detail', 'completed_percentage', 'xp', 'level')
        read_only_fields = ('id', 'owner')

    def validate_subject(self, value):
        request = self.context.get('request')
        if request and value.owner_id != request.user.id:
            raise serializers.ValidationError('Invalid subject.')
        return value
