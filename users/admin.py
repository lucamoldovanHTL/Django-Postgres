from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import User


@admin.register(User)
class LearnITUserAdmin(UserAdmin):
    model = User
    list_display = ('id', 'username', 'email', 'role', 'is_staff', 'is_active', 'created_at')
    fieldsets = UserAdmin.fieldsets + (
        ('LearnIT profile', {'fields': ('profile_picture', 'role', 'created_at')}),
    )
    readonly_fields = ('created_at',)
