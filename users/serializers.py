"""Serializers for user resources."""

from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'profile_picture',
            'role',
            'created_at',
            'is_active',
        )
        read_only_fields = ('id', 'created_at', 'is_active', 'role')
