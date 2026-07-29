from rest_framework import serializers

from flashcards.models import Flashcard
from subjects.serializers import SubjectSerializer


class FlashcardSerializer(serializers.ModelSerializer):
    subject_detail = SubjectSerializer(source='subject', read_only=True)

    class Meta:
        model = Flashcard
        fields = ('id', 'owner', 'subject', 'subject_detail', 'question', 'answer', 'difficulty')
        read_only_fields = ('id', 'owner')

    def validate_subject(self, value):
        request = self.context.get('request')
        if request and value.owner_id != request.user.id:
            raise serializers.ValidationError('Invalid subject.')
        return value
