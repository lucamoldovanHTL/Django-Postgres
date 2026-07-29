from rest_framework import serializers

from planner.models import PlannerTask


class PlannerTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlannerTask
        fields = ('id', 'owner', 'title', 'description', 'due_date', 'priority', 'status')
        read_only_fields = ('id', 'owner')
