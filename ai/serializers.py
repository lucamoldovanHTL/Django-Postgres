from rest_framework import serializers


class TextInputSerializer(serializers.Serializer):
    text = serializers.CharField()


class GoalInputSerializer(serializers.Serializer):
    goals = serializers.CharField()


class ContextInputSerializer(serializers.Serializer):
    context = serializers.CharField()
