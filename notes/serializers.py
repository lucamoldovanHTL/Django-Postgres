from rest_framework import serializers

from notes.models import Note
from subjects.serializers import SubjectSerializer


class NoteSerializer(serializers.ModelSerializer):
    subject_detail = SubjectSerializer(source='subject', read_only=True)

    class Meta:
        model = Note
        fields = (
            'id',
            'owner',
            'subject',
            'subject_detail',
            'title',
            'content',
            'uploaded_file',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('id', 'owner', 'created_at', 'updated_at')

    def validate_subject(self, value):
        request = self.context.get('request')
        if request and value.owner_id != request.user.id:
            raise serializers.ValidationError('Invalid subject.')
        return value
