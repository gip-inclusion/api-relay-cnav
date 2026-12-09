from django.contrib import admin
from django.contrib.auth.models import Group
from django.urls import reverse

from api_relay_cnav.users.models import User
from tests.users.factories import UserFactory


class TestUserAdmin:
    def test_changelist(self, admin_client):
        UserFactory()
        response = admin_client.get(reverse("admin:users_user_changelist"))
        assert response.status_code == 200

    def test_change_view_is_read_only(self, admin_client):
        user = UserFactory()
        url = reverse("admin:users_user_change", args=[user.pk])
        assert admin_client.get(url).status_code == 200
        assert admin_client.post(url, {"is_superuser": ""}).status_code == 403

    def test_add_view_is_forbidden(self, admin_client):
        response = admin_client.get(reverse("admin:users_user_add"))
        assert response.status_code == 403

    def test_password_change_view_is_forbidden(self, admin_client):
        user = UserFactory()
        response = admin_client.get(reverse("admin:auth_user_password_change", args=[user.pk]))
        assert response.status_code == 403

    def test_delete_view(self, admin_client):
        user = UserFactory()
        response = admin_client.post(reverse("admin:users_user_delete", args=[user.pk]), {"post": "yes"})
        assert response.status_code == 302
        assert not User.objects.filter(pk=user.pk).exists()


def test_groups_are_not_in_the_admin():
    assert not admin.site.is_registered(Group)
