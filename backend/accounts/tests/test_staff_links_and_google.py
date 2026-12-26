"""
Step 6a: staff emails point to the panel, and the panel's own Google login.

As in test_google_login.py, Google is never called: the token check is replaced by a fake
that returns the payload each test wants.
"""
import pytest
from rest_framework.test import APIClient

from accounts.models import OAuthAccount, User
from conftest import PASSWORD

pytestmark = pytest.mark.django_db

URL = "/api/auth/staff/google/"
VERIFY_PATH = "accounts.serializers.id_token.verify_oauth2_token"


@pytest.fixture
def fake_google(monkeypatch):
    def _set(email="radnik@example.com", sub="google-staff-1"):
        payload = {"sub": sub, "email": email, "email_verified": True, "given_name": "Ana", "family_name": "Jović"}
        monkeypatch.setattr(VERIFY_PATH, lambda token, request, client_id: payload)
    return _set


def sign_in(api_client):
    return api_client.post(URL, {"credential": "fake"}, format="json")


# --- Where the links in staff emails go -----------------------------------------------

def link_in(mail):
    return next(line.strip() for line in mail.body.splitlines() if "#uid=" in line)


def test_staff_reset_link_opens_the_panel(api_client, make_user, mailoutbox, settings):
    make_user(email="radnik@example.com", is_staff=True)
    api_client.post("/api/auth/password-reset/", {"email": "radnik@example.com"}, format="json")
    assert link_in(mailoutbox[-1]).startswith(f"{settings.DASHBOARD_URL}/nova-lozinka#uid=")


def test_customer_reset_link_still_opens_the_shop(api_client, customer, mailoutbox, settings):
    api_client.post("/api/auth/password-reset/", {"email": customer.email}, format="json")
    assert link_in(mailoutbox[-1]).startswith(f"{settings.FRONTEND_URL}/nalog/nova-lozinka#uid=")


def test_invite_link_opens_the_panels_page(client_for, staff_admin, mailoutbox, settings,
                                           django_capture_on_commit_callbacks):
    with django_capture_on_commit_callbacks(execute=True):
        client_for(staff_admin).post("/api/staff/users/invite-staff/", {
            "email": "novi@example.com", "first_name": "Novi", "last_name": "Radnik", "groups": ["Podrška"],
        }, format="json")
    assert link_in(mailoutbox[-1]).startswith(f"{settings.DASHBOARD_URL}/nova-lozinka#uid=")


# --- The panel's Google login -----------------------------------------------------------

def test_invited_staff_signs_in_with_google(api_client, fake_google, make_user):
    invited = make_user(email="radnik@example.com", password=None, is_staff=True)
    fake_google(email="Radnik@Example.com")   # the address as Google writes it

    response = sign_in(api_client)

    assert response.status_code == 200
    assert response.cookies["access_token"].value and response.cookies["refresh_token"].value
    invited.refresh_from_db()
    assert invited.email_verified_at is not None
    assert OAuthAccount.objects.filter(user=invited, provider_user_id="google-staff-1").exists()


def test_staff_with_a_password_keeps_it(api_client, fake_google, make_user):
    staff = make_user(email="radnik@example.com", is_staff=True)     # unconfirmed address, has a password
    fake_google()
    assert sign_in(api_client).status_code == 200
    staff.refresh_from_db()
    assert staff.check_password(PASSWORD)    # the shop's login would have removed it


def test_returning_staff_is_found_by_google_id(api_client, fake_google, make_user):
    staff = make_user(email="radnik@example.com", is_staff=True)
    fake_google()
    sign_in(api_client)
    fake_google(email="novi-mejl@gmail.com")  # changed their Gmail address since; the ID stays
    assert sign_in(api_client).status_code == 200
    assert OAuthAccount.objects.filter(user=staff).count() == 1


def test_unknown_google_account_is_refused_and_nothing_is_created(api_client, fake_google):
    fake_google(email="neko@gmail.com")
    response = sign_in(api_client)
    assert (response.status_code, response.data["code"]) == (403, "not_staff")
    assert "access_token" not in response.cookies
    assert not User.objects.exists() and not OAuthAccount.objects.exists()


def test_customer_is_refused_and_not_linked(api_client, fake_google, customer):
    fake_google(email=customer.email)
    response = sign_in(api_client)
    assert (response.status_code, response.data["code"]) == (403, "not_staff")
    assert not OAuthAccount.objects.exists()


def test_customer_who_used_google_in_the_shop_is_refused(api_client, fake_google):
    fake_google(email="kupac@gmail.com")
    assert api_client.post("/api/auth/google/", {"credential": "fake"}, format="json").status_code == 200
    response = sign_in(APIClient())   # a new browser: no shop cookies along
    assert (response.status_code, response.data["code"]) == (403, "not_staff")
    assert "access_token" not in response.cookies


def test_deactivated_staff_is_refused(api_client, fake_google, make_user):
    make_user(email="radnik@example.com", is_staff=True, is_active=False)
    fake_google()
    response = sign_in(api_client)
    assert (response.status_code, response.data["code"]) == (403, "account_disabled")
    assert "access_token" not in response.cookies

