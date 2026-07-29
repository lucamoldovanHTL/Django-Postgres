from rest_framework import serializers

from subjects.models import Subject


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ('id', 'owner', 'name', 'color', 'icon')
        read_only_fields = ('id', 'owner')
