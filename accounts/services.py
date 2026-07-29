"""Business logic for authentication and account actions."""

from __future__ import annotations

from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.utils.translation import gettext_lazy as _
from rest_framework.exceptions import AuthenticationFailed, ValidationError
from rest_framework_simplejwt.tokens import RefreshToken

from users.models import User


class AuthService:
    """Authentication service layer."""

    @staticmethod
    def register_user(*, username: str, email: str, password: str, first_name: str = '', last_name: str = '') -> User:
        user = User(username=username, email=email, first_name=first_name, last_name=last_name)
        validate_password(password, user)
        user.set_password(password)
        user.save()
        return user

    @staticmethod
    def login_user(*, username: str, password: str) -> tuple[User, dict[str, str]]:
        credentials = {'username': username}
        credentials['password'] = password
        user = authenticate(**credentials)
        if not user:
            raise AuthenticationFailed(_('Invalid credentials.'))
        refresh = RefreshToken.for_user(user)
        return user, {'access': str(refresh.access_token), 'refresh': str(refresh)}

    @staticmethod
    def refresh_token(*, refresh_token: str) -> dict[str, str]:
        refresh = RefreshToken(refresh_token)
        return {'access': str(refresh.access_token), 'refresh': str(refresh)}

    @staticmethod
    def logout_user(*, refresh_token: str) -> None:
        token = RefreshToken(refresh_token)
        token.blacklist()

    @staticmethod
    def change_password(*, user: User, old_password: str, new_password: str) -> None:
        if not user.check_password(old_password):
            raise ValidationError({'old_password': _('Old password is invalid.')})
        validate_password(new_password, user)
        user.set_password(new_password)
        user.save(update_fields=['password'])
