"""seed_e2e: the browser tests' data, and the guard that keeps it off any other database."""
import pytest
from django.contrib.auth import get_user_model
from django.core.management import CommandError, call_command
from django.db import connection

from catalog.models import Product
from core.management.commands.seed_e2e import CUSTOMER, PASSWORD, STAFF
from shipping.models import ShippingMethod

pytestmark = pytest.mark.django_db


def test_refuses_a_database_not_named_e2e(make_user):
    # The test database is "test_…", like a developer's "ecom": nothing may be deleted.
    make_user(email="keep@example.com")

    with pytest.raises(CommandError, match="_e2e"):
        call_command("seed_e2e")

    assert get_user_model().objects.filter(email="keep@example.com").exists()


def test_empties_the_database_and_loads_the_tests_data(make_user, monkeypatch):
    monkeypatch.setitem(connection.settings_dict, "NAME", "ecom_college_e2e")
    make_user(email="leftover@example.com")

    call_command("seed_e2e")

    users = get_user_model().objects.all()
    assert set(users.values_list("email", flat=True)) == {*STAFF, CUSTOMER}
    for email, group in STAFF.items():
        user = users.get(email=email)
        assert user.is_staff and not user.is_superuser
        assert list(user.groups.values_list("name", flat=True)) == [group]
        assert user.check_password(PASSWORD)
    assert Product.objects.filter(status="active").count() == 3
    assert all(p.variants.filter(inventory__quantity__gt=0).exists() for p in Product.objects.all())
    assert ShippingMethod.objects.filter(is_active=True).count() == 1
