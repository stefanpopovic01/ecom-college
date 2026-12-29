"""Favorites: the products a logged-in customer saves with the heart."""
import uuid

import pytest
from rest_framework.test import APIClient

from accounts.models import User
from catalog.models import Product
from catalog.services import create_product
from favorites import services
from favorites.models import Favorite

pytestmark = pytest.mark.django_db

LIST, IDS = "/api/favorites/", "/api/favorites/ids/"


def url(product):
    return f"/api/favorites/{product.pk}/"


def new_product(n, **fields):
    return create_product(name=f"Telefon {n}", slug=f"telefon-{n}", **{"status": Product.Status.ACTIVE, **fields},
                          variants=[{"sku": f"TEL-{n}-A", "price": "30000.00", "stock": 2},
                                    {"sku": f"TEL-{n}-B", "price": "35000.00", "stock": 3}])


def new_client(email):
    client = APIClient()
    client.force_authenticate(User.objects.create_user(email, "Lozinka-2026", first_name="Ana", last_name="Ilić"))
    return client


@pytest.fixture
def ana():
    return new_client("ana@example.com")


@pytest.fixture
def phones():
    return [new_product(n) for n in range(3)]


def test_guests_have_no_favorites(phones):
    guest = APIClient()
    for response in (guest.get(LIST), guest.get(IDS), guest.put(url(phones[0])), guest.delete(url(phones[0]))):
        assert response.status_code == 401


def test_last_saved_comes_first(ana, phones):
    for phone in (phones[1], phones[0], phones[2]):
        assert ana.put(url(phone)).status_code == 204

    expected = [str(phones[2].pk), str(phones[0].pk), str(phones[1].pk)]
    assert [product["id"] for product in ana.get(LIST).data] == expected
    assert [str(pk) for pk in ana.get(IDS).data] == expected


def test_a_favorite_looks_like_any_product_card(ana, phones):
    # Another customer's heart on the same product must not double the summed stock or the list.
    new_client("mina@example.com").put(url(phones[0]))
    ana.put(url(phones[0]))

    listed = next(p for p in APIClient().get("/api/products/").data["results"] if p["id"] == str(phones[0].pk))
    assert ana.get(LIST).data == [listed]


def test_saving_and_removing_twice_is_fine(ana, phones):
    assert [ana.put(url(phones[0])).status_code for _ in range(2)] == [204, 204]
    assert Favorite.objects.count() == 1
    assert [ana.delete(url(phones[0])).status_code for _ in range(2)] == [204, 204]
    assert ana.get(IDS).data == []


def test_customers_only_see_and_change_their_own(ana, phones):
    mina = new_client("mina@example.com")
    mina.put(url(phones[0]))

    assert ana.get(LIST).data == []
    ana.delete(url(phones[0]))
    assert len(mina.get(IDS).data) == 1


def test_only_products_the_shop_shows_can_be_saved(ana):
    draft = new_product("nacrt", status=Product.Status.DRAFT)
    assert ana.put(url(draft)).status_code == 404
    assert ana.put(f"/api/favorites/{uuid.uuid4()}/").status_code == 404


def test_a_product_taken_off_sale_is_hidden_and_comes_back(ana, phones):
    ana.put(url(phones[0]))
    Product.objects.filter(pk=phones[0].pk).update(status=Product.Status.ARCHIVED)
    assert (ana.get(LIST).data, ana.get(IDS).data) == ([], [])

    Product.objects.filter(pk=phones[0].pk).update(status=Product.Status.ACTIVE)
    assert len(ana.get(LIST).data) == len(ana.get(IDS).data) == 1


def test_there_is_a_limit(ana, phones, monkeypatch):
    monkeypatch.setattr(services, "MAX_FAVORITES", 2)
    ana.put(url(phones[0]))
    ana.put(url(phones[1]))

    refused = ana.put(url(phones[2]))
    assert (refused.status_code, refused.data["code"]) == (400, "too_many_favorites")
    assert ana.put(url(phones[0])).status_code == 204       # already saved: nothing to refuse


def test_the_list_takes_the_same_number_of_queries_however_long(ana, phones, django_assert_num_queries):
    for phone in phones:
        ana.put(url(phone))
    with django_assert_num_queries(2):                      # the products, and their photos
        ana.get(LIST)
    with django_assert_num_queries(1):
        ana.get(IDS)


def test_deleting_the_account_deletes_its_favorites(ana, phones):
    ana.put(url(phones[0]))
    User.objects.get(email="ana@example.com").delete()
    assert Favorite.objects.count() == 0
    assert Product.objects.filter(pk=phones[0].pk).exists()
