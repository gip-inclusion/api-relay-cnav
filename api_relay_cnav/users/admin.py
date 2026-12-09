from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group
from django.http import HttpRequest
from django.utils.translation import gettext_lazy as _

from api_relay_cnav.users import models


# Groups are not used: every user Authentik lets through is an administrator
admin.site.unregister(Group)


@admin.register(models.User)
class UserAdmin(BaseUserAdmin):
    fieldsets = (
        (_("Personal info"), {"fields": ("id", "sub", "email", "first_name", "last_name")}),
        (_("Permissions"), {"fields": ("is_active", "is_staff", "is_superuser")}),
        (_("Important dates"), {"fields": ("last_login", "created_at", "updated_at")}),
    )
    list_display = (
        "email",
        "first_name",
        "last_name",
        "last_login",
    )
    list_display_links = ("email",)
    list_filter = ()
    search_fields = ("=email", "first_name", "last_name")
    ordering = ("-pk",)

    # Users are provisioned from Authentik at each request: an edit made here would be overwritten.
    # Deletion stays allowed, to remove the users who no longer have access.

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False

    def has_change_permission(self, request: HttpRequest, obj: models.User | None = None) -> bool:
        return False
