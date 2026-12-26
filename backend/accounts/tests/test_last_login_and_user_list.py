"""
Step 6b-1: logins record last_login, and the staff user list carries what the panel's
Korisnici list shows (roles, last login, whether an invite was accepted).
"""
from datetime import timedelta

import pytest
from django.contrib.auth.tokens import default_token_generator
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.utils import timezone
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.models import OAuthAccount, User
from accounts.services import invite_staff
from conftest import PASSWORD

pytestmark = pytest.mark.django_db

VERIFY_PATH = "accounts.serializers.id_token.verify_oauth2_token"
USERS_URL = "/api/staff/users/"


def fake_google(monkeypatch, email, sub="google-1"):
    payload = {"sub": sub, "email": email, "email_verified": True, "given_name": "Ana", "family_name": "Jović"}
    monkeypatch.setattr(VERIFY_PATH, lambda token, request, client_id: payload)


# --- last_login ---------------------------------------------------------------------

def test_password_login_records_last_login(api_client, customer):
    assert customer.last_login is None

    response = api_client.post("/api/auth/login/", {"email": customer.email, "password": PASSWORD}, format="json")

    assert response.status_code == 200
    customer.refresh_from_db()
    assert customer.last_login is not None


def test_shop_google_login_records_last_login(api_client, monkeypatch, customer):
    fake_google(monkeypatch, customer.email)

    response = api_client.post("/api/auth/google/", {"credential": "fake"}, format="json")

    assert response.status_code == 200
    customer.refresh_from_db()
    assert customer.last_login is not None


def test_panel_google_login_records_last_login(api_client, monkeypatch, make_user):
    staff = make_user(email="radnik@example.com", is_staff=True)
    fake_google(monkeypatch, staff.email)

    response = api_client.post("/api/auth/staff/google/", {"credential": "fake"}, format="json")

    assert response.status_code == 200
    staff.refresh_from_db()
    assert staff.last_login is not None


def test_refreshing_the_session_is_not_a_login(customer):
    week_ago = timezone.now() - timedelta(days=7)
    User.objects.filter(pk=customer.pk).update(last_login=week_ago)
    refresh = RefreshToken.for_user(customer)

    response = APIClient().post("/api/auth/token/refresh/", {"refresh": str(refresh)}, format="json")

    assert response.status_code == 200
    customer.refresh_from_db()
    assert customer.last_login == week_ago


def test_a_password_link_stops_working_once_its_owner_signs_in(api_client, customer):
    # Django's reset token includes last_login: a link sent before a login is spent by it.
    uid = urlsafe_base64_encode(force_bytes(customer.pk))
    token = default_token_generator.make_token(customer)
    api_client.post("/api/auth/login/", {"email": customer.email, "password": PASSWORD}, format="json")

    response = APIClient().post(
        "/api/auth/password-reset/confirm/",
        {"uid": uid, "token": token, "password": "Nova-lozinka-2026"},
        format="json",
    )

    assert response.status_code == 400


# --- The list -----------------------------------------------------------------------

def row_for(response, email):
    return next(row for row in response.data["results"] if row["email"] == email)


def test_list_shows_roles_last_login_and_invite_state(client_for, staff_admin, staff_groups, make_user):
    invited = invite_staff("pozvan@example.com", "Iva", "Ilić", [staff_groups["Podrška"]])
    with_google = make_user(email="google@example.com", password=None, is_staff=True)
    OAuthAccount.objects.create(user=with_google, provider="google", provider_user_id="g-2")
    User.objects.filter(pk=staff_admin.pk).update(last_login=timezone.now())

    response = client_for(staff_admin).get(USERS_URL, {"is_staff": "true"})

    assert response.status_code == 200
    invited_row = row_for(response, invited.email)
    assert invited_row["groups"] == ["Podrška"]
    assert invited_row["has_password"] is False
    assert invited_row["has_google"] is False
    assert invited_row["last_login"] is None

    google_row = row_for(response, with_google.email)
    assert google_row["has_password"] is False
    assert google_row["has_google"] is True

    admin_row = row_for(response, staff_admin.email)
    assert admin_row["groups"] == ["Administrator"]
    assert admin_row["has_password"] is True
    assert admin_row["last_login"] is not None
    assert admin_row["is_superuser"] is False


def test_list_query_count_does_not_grow_with_rows(client_for, staff_admin, staff_groups, make_user):
    client = client_for(staff_admin)

    def count_queries():
        with CaptureQueriesContext(connection) as queries:
            assert client.get(USERS_URL).status_code == 200
        return len(queries)

    few = count_queries()
    for n in range(5):
        user = make_user(email=f"radnik{n}@example.com", is_staff=True)
        user.groups.add(staff_groups["Podrška"])
        OAuthAccount.objects.create(user=user, provider="google", provider_user_id=f"g-{n}")

    assert count_queries() == few
