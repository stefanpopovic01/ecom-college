"""
The cart: guest carts (X-Cart-Token), customer carts, stock checks, merging after login.
"""
from decimal import Decimal

import pytest
from rest_framework.test import APIClient

from cart.models import Cart, CartItem, new_cart_token
from cart.services import CartError, ItemGone, add_item, merge_guest_cart, remove_item, set_quantity
from catalog.inventory import adjust_stock, reserve_stock
from catalog.models import Product, ProductImage
from catalog.services import create_product

pytestmark = pytest.mark.django_db

CART = "/api/cart/"
ITEMS = "/api/cart/items/"
MERGE = "/api/cart/merge/"


def item_url(item_id):
    return f"{ITEMS}{item_id}/"


@pytest.fixture
def shop():
    majica = create_product(name="Majica", slug="majica", status=Product.Status.ACTIVE, variants=[
        {"sku": "MAJ-M", "price": Decimal("1990.00"), "stock": 5},
        {"sku": "MAJ-L", "price": Decimal("1990.00"), "stock": 1},
    ])
    duks = create_product(name="Duks", slug="duks", status=Product.Status.ACTIVE,
                          variants=[{"sku": "DUKS-M", "price": Decimal("4490.00"), "stock": 10}])
    draft = create_product(name="Draft", slug="draft",
                           variants=[{"sku": "DRAFT-1", "price": Decimal("100.00"), "stock": 10}])
    return {
        "m": majica.variants.get(sku="MAJ-M"),
        "l": majica.variants.get(sku="MAJ-L"),
        "duks": duks.variants.get(),
        "draft": draft.variants.get(),
    }


class Guest:
    """A browser without an account: remembers the cart token like the frontend would."""

    def __init__(self):
        self.client = APIClient()
        self.token = None

    def _headers(self):
        return {"HTTP_X_CART_TOKEN": self.token} if self.token else {}

    def add(self, variant, quantity=1):
        response = self.client.post(ITEMS, {"variant": str(variant.pk), "quantity": quantity},
                                    format="json", **self._headers())
        if response.status_code == 200 and response.data["token"]:
            self.token = response.data["token"]
        return response

    def get(self):
        return self.client.get(CART, **self._headers())

    def patch(self, item_id, quantity):
        return self.client.patch(item_url(item_id), {"quantity": quantity}, format="json", **self._headers())

    def delete(self, item_id):
        return self.client.delete(item_url(item_id), **self._headers())


@pytest.fixture
def guest():
    return Guest()


def line(response, sku):
    return next(i for i in response.data["items"] if i["sku"] == sku)


# --- Guest cart -------------------------------------------------------------

def test_empty_cart_without_token_creates_nothing(guest):
    response = guest.get()
    assert response.status_code == 200
    assert response.data["items"] == [] and response.data["subtotal"] == "0.00"
    assert not Cart.objects.exists()


def test_first_add_creates_guest_cart_and_returns_token(guest, shop):
    response = guest.add(shop["m"], 2)

    assert response.status_code == 200, response.data
    assert response.data["token"]
    assert response.data["item_count"] == 2
    assert response.data["subtotal"] == "3980.00"
    assert line(response, "MAJ-M")["line_total"] == "3980.00"
    assert Cart.objects.get().user is None


def test_token_brings_back_the_same_cart(guest, shop):
    guest.add(shop["m"])
    guest.add(shop["duks"])
    response = guest.get()
    assert {i["sku"] for i in response.data["items"]} == {"MAJ-M", "DUKS-M"}
    assert Cart.objects.count() == 1


def test_adding_same_variant_again_adds_up(guest, shop):
    guest.add(shop["m"], 2)
    response = guest.add(shop["m"], 1)
    assert line(response, "MAJ-M")["quantity"] == 3
    assert CartItem.objects.count() == 1


def test_unknown_token_does_not_see_anyone_elses_cart(guest, shop):
    guest.add(shop["m"])
    stranger = APIClient()
    assert stranger.get(CART, HTTP_X_CART_TOKEN="made-up").data["items"] == []


# --- Stock and availability -------------------------------------------------

def test_cannot_add_more_than_available(guest, shop):
    response = guest.add(shop["l"], 2)
    assert response.status_code == 400
    assert (response.data["code"], response.data["available"]) == ("not_enough_stock", 1)


def test_adding_up_past_stock_is_refused(guest, shop):
    guest.add(shop["m"], 4)
    response = guest.add(shop["m"], 2)
    assert response.status_code == 400
    assert (response.data["code"], response.data["available"]) == ("not_enough_stock", 5)
    assert CartItem.objects.get().quantity == 4


def test_sold_out_message(guest, shop):
    adjust_stock(shop["l"], 0)
    response = guest.add(shop["l"])
    assert response.status_code == 400
    assert (response.data["code"], response.data["detail"]) == ("out_of_stock", "This item is sold out.")


def test_reserved_stock_is_not_available(guest, shop):
    reserve_stock({shop["m"].id: 4})
    assert guest.add(shop["m"], 2).status_code == 400
    assert guest.add(shop["m"], 1).status_code == 200


def test_cart_does_not_reserve_stock(guest, shop):
    guest.add(shop["m"], 5)
    inv = shop["m"].inventory
    inv.refresh_from_db()
    assert inv.reserved_quantity == 0


def test_cannot_add_draft_or_inactive_or_unknown(guest, shop):
    def refusal(variant):
        response = guest.add(variant)
        return response.status_code, response.data["code"]

    assert refusal(shop["draft"]) == (400, "unavailable")
    shop["duks"].is_active = False
    shop["duks"].save()
    assert refusal(shop["duks"]) == (400, "unavailable")
    fake = type("V", (), {"pk": "00000000-0000-0000-0000-000000000000"})
    assert refusal(fake) == (400, "unavailable")


@pytest.mark.parametrize("bad", [0, -1, 100, "abc"])
def test_invalid_quantity(guest, shop, bad):
    assert guest.add(shop["m"], bad).status_code == 400


# --- Change and remove --------------------------------------------------------

def test_change_quantity(guest, shop):
    item_id = guest.add(shop["m"], 1).data["items"][0]["id"]
    response = guest.patch(item_id, 4)
    assert response.status_code == 200
    assert line(response, "MAJ-M")["quantity"] == 4


def test_change_quantity_past_stock_is_refused(guest, shop):
    item_id = guest.add(shop["m"], 1).data["items"][0]["id"]
    response = guest.patch(item_id, 6)
    assert response.status_code == 400
    assert (response.data["code"], response.data["available"]) == ("not_enough_stock", 5)


def test_change_quantity_of_an_item_no_longer_for_sale_is_refused(guest, shop):
    """The cart still shows it (flagged unavailable) so the customer can remove it, but not buy more."""
    item_id = guest.add(shop["duks"], 1).data["items"][0]["id"]
    shop["duks"].is_active = False
    shop["duks"].save()

    response = guest.patch(item_id, 2)

    assert (response.status_code, response.data["code"]) == (400, "unavailable")
    assert CartItem.objects.get(pk=item_id).quantity == 1
    assert guest.delete(item_id).status_code in (200, 204)   # removing it still works


# --- A checkout of the same cart finished while the change waited for the lock ---------
# The view loaded the cart while it was active; by the time the change gets the lock,
# checkout has marked it converted. Simulated with a stale object, no threads needed.

def converted_behind_its_back(cart):
    Cart.objects.filter(pk=cart.pk).update(status=Cart.Status.CONVERTED)


def test_add_to_a_cart_that_was_just_ordered_is_refused(shop):
    cart = Cart.objects.create(token=new_cart_token())
    converted_behind_its_back(cart)

    with pytest.raises(CartError) as e:
        add_item(cart, shop["m"].pk, 1)
    assert e.value.code == "cart_not_active"
    assert not CartItem.objects.filter(cart=cart).exists()


def test_quantity_change_on_a_cart_that_was_just_ordered_is_refused(shop):
    cart = Cart.objects.create(token=new_cart_token())
    item = add_item(cart, shop["m"].pk, 1)
    converted_behind_its_back(cart)

    with pytest.raises(CartError) as e:
        set_quantity(item, 3)
    assert e.value.code == "cart_not_active"
    item.refresh_from_db()
    assert item.quantity == 1



def test_removal_from_a_cart_that_was_just_ordered_is_refused(shop):
    """Checkout ordered the cart while the removal waited for its lock: the order keeps the
    item, so the removal must not report success."""
    cart = Cart.objects.create(token=new_cart_token())
    item = add_item(cart, shop["m"].pk, 1)
    converted_behind_its_back(cart)

    with pytest.raises(CartError) as e:
        remove_item(item)
    assert e.value.code == "cart_not_active"
    assert CartItem.objects.filter(pk=item.pk).exists()


def test_removal_answers_with_the_code_the_shop_reloads_on(guest, shop, monkeypatch):
    """The request found the line just before checkout ordered the cart."""
    item_id = guest.add(shop["m"]).data["items"][0]["id"]
    found = CartItem.objects.get(pk=item_id)
    monkeypatch.setattr("cart.views.find_item", lambda request, item_id: found)
    converted_behind_its_back(Cart.objects.get(token=guest.token))

    response = guest.delete(item_id)

    assert response.status_code == 400
    assert response.data["code"] == "cart_not_active"


def test_removing_a_line_another_tab_already_removed_is_fine(shop):
    cart = Cart.objects.create(token=new_cart_token())
    item = add_item(cart, shop["m"].pk, 1)
    CartItem.objects.filter(pk=item.pk).delete()          # the other tab was faster

    remove_item(item)                                      # no error: the line is gone either way


def test_quantity_change_on_a_line_another_tab_removed(guest, shop, monkeypatch):
    """The request found the line, then another tab's removal finished first: a clear 404
    (the shop reloads the cart on it), not a 500 from saving a row that no longer exists."""
    item_id = guest.add(shop["m"]).data["items"][0]["id"]
    stale = CartItem.objects.get(pk=item_id)
    monkeypatch.setattr("cart.views.find_item", lambda request, item_id: stale)
    CartItem.objects.filter(pk=item_id).delete()

    with pytest.raises(ItemGone):
        set_quantity(stale, 3)
    assert guest.patch(item_id, 3).status_code == 404

def test_remove_item(guest, shop):
    item_id = guest.add(shop["m"]).data["items"][0]["id"]
    guest.add(shop["duks"])
    response = guest.delete(item_id)
    assert response.status_code == 200
    assert [i["sku"] for i in response.data["items"]] == ["DUKS-M"]


def test_cannot_touch_another_guests_item(guest, shop):
    item_id = guest.add(shop["m"]).data["items"][0]["id"]
    other = Guest()
    other.add(shop["duks"])
    assert other.patch(item_id, 2).status_code == 404
    assert other.delete(item_id).status_code == 404
    assert CartItem.objects.filter(pk=item_id).exists()


# --- Problems that appear after adding ------------------------------------------

def test_cart_flags_stock_that_dropped_after_adding(guest, shop):
    guest.add(shop["m"], 4)
    adjust_stock(shop["m"], 2)
    response = guest.get()
    item = line(response, "MAJ-M")
    assert (item["issue"], item["available"]) == ("not_enough_stock", 2)
    assert response.data["has_issues"] is True


def test_cart_flags_sold_out_and_unavailable(guest, shop):
    guest.add(shop["l"])
    guest.add(shop["duks"])
    adjust_stock(shop["l"], 0)
    shop["duks"].product.status = Product.Status.ARCHIVED
    shop["duks"].product.save()

    response = guest.get()

    assert line(response, "MAJ-L")["issue"] == "out_of_stock"
    assert line(response, "DUKS-M")["issue"] == "unavailable"
    assert response.data["subtotal"] == "1990.00"       # unavailable items aren't counted


def test_cart_always_shows_current_price(guest, shop):
    guest.add(shop["m"], 2)
    shop["m"].price = Decimal("1790.00")
    shop["m"].save()

    response = guest.get()
    item = line(response, "MAJ-M")
    assert item["unit_price"] == "1790.00"
    assert item["price_at_add"] == "1990.00"
    assert item["price_changed"] is True
    assert response.data["subtotal"] == "3580.00"


# --- Logged-in customer -------------------------------------------------------

def test_customer_cart_is_tied_to_account(client_for, customer, shop):
    client = client_for(customer)
    response = client.post(ITEMS, {"variant": str(shop["m"].pk)}, format="json")
    assert response.status_code == 200
    assert response.data["token"] is None                # no token needed when logged in
    assert Cart.objects.get().user == customer

    again = client_for(customer).get(CART)               # e.g. another device
    assert [i["sku"] for i in again.data["items"]] == ["MAJ-M"]


def test_customer_has_one_active_cart(client_for, customer, shop):
    client = client_for(customer)
    client.post(ITEMS, {"variant": str(shop["m"].pk)}, format="json")
    client.post(ITEMS, {"variant": str(shop["duks"].pk)}, format="json")
    assert Cart.objects.filter(user=customer, status="active").count() == 1


def test_customer_cannot_read_a_guest_cart_by_token(client_for, customer, guest, shop):
    guest.add(shop["m"])
    response = client_for(customer).get(CART, HTTP_X_CART_TOKEN=guest.token)
    assert response.data["items"] == []


# --- Merge after login --------------------------------------------------------

def test_merge_moves_guest_items_into_customer_cart(client_for, customer, guest, shop):
    client = client_for(customer)
    client.post(ITEMS, {"variant": str(shop["duks"].pk)}, format="json")
    guest.add(shop["m"], 2)

    response = client.post(MERGE, HTTP_X_CART_TOKEN=guest.token)

    assert response.status_code == 200
    assert {i["sku"]: i["quantity"] for i in response.data["items"]} == {"DUKS-M": 1, "MAJ-M": 2}
    assert Cart.objects.get(token=guest.token).status == "converted"
    assert guest.get().data["items"] == []                # the guest token no longer works


def test_merge_adds_quantities_capped_at_stock(client_for, customer, guest, shop):
    client = client_for(customer)
    client.post(ITEMS, {"variant": str(shop["m"].pk), "quantity": 3}, format="json")
    guest.add(shop["m"], 4)                               # 3 + 4 = 7, but only 5 in stock

    response = client.post(MERGE, HTTP_X_CART_TOKEN=guest.token)
    assert line(response, "MAJ-M")["quantity"] == 5


def test_merge_into_customer_without_cart(client_for, customer, guest, shop):
    guest.add(shop["m"], 2)
    response = client_for(customer).post(MERGE, HTTP_X_CART_TOKEN=guest.token)
    assert line(response, "MAJ-M")["quantity"] == 2
    assert Cart.objects.get(user=customer).status == "active"


def test_merge_drops_items_no_longer_for_sale(client_for, customer, guest, shop):
    guest.add(shop["m"])
    guest.add(shop["duks"])
    shop["duks"].is_active = False
    shop["duks"].save()

    response = client_for(customer).post(MERGE, HTTP_X_CART_TOKEN=guest.token)
    assert [i["sku"] for i in response.data["items"]] == ["MAJ-M"]


def test_merge_twice_changes_nothing(client_for, customer, guest, shop):
    guest.add(shop["m"], 2)
    client = client_for(customer)
    client.post(MERGE, HTTP_X_CART_TOKEN=guest.token)
    response = client.post(MERGE, HTTP_X_CART_TOKEN=guest.token)
    assert line(response, "MAJ-M")["quantity"] == 2


def test_merge_that_lost_the_race_changes_nothing(customer, guest, shop):
    """Two merge requests at once both find the guest cart active before either locks it.
    The second one gets the lock after the first converted the cart, and must add nothing."""
    guest.add(shop["m"], 2)
    guest_cart = Cart.objects.get(token=guest.token)          # what both requests loaded

    merge_guest_cart(guest_cart, customer)
    user_cart = merge_guest_cart(guest_cart, customer)        # the stale copy still says "active"

    assert user_cart.items.get(variant=shop["m"]).quantity == 2


def test_merge_without_token_just_returns_customer_cart(client_for, customer, shop):
    assert client_for(customer).post(MERGE).status_code == 200


def test_merge_requires_login(guest, shop):
    guest.add(shop["m"])
    assert APIClient().post(MERGE, HTTP_X_CART_TOKEN=guest.token).status_code == 401


# --- Photos -------------------------------------------------------------------

@pytest.fixture
def phone():
    """Black (two sizes, one photo), blue (one photo) and red (no photo). The main photo shows blue."""
    phone = create_product(name="Telefon", slug="telefon", status=Product.Status.ACTIVE, variants=[
        {"sku": sku, "price": Decimal("100.00"), "stock": 5, "attributes": {"Boja": color, "Memorija": size}}
        for sku, color, size in [
            ("CR-128", "Crna", "128 GB"), ("CR-256", "Crna", "256 GB"),
            ("PL-128", "Plava", "128 GB"), ("CV-128", "Crvena", "128 GB"),
        ]
    ])
    for position, (image, sku) in enumerate([("plava", "PL-128"), ("ekran", None), ("crna", "CR-128")]):
        ProductImage.objects.create(product=phone, image=image, sort_order=position,
                                    variant=phone.variants.get(sku=sku) if sku else None)
    return phone


@pytest.mark.parametrize(("sku", "photo"), [
    ("CR-128", "crna"),     # its own photo
    ("CR-256", "crna"),     # the photo of the same color in another size
    ("CV-128", "plava"),    # none of this color: the main photo
])
def test_line_shows_the_photo_of_the_chosen_color(guest, phone, sku, photo):
    response = guest.add(phone.variants.get(sku=sku))
    assert response.data["items"][0]["image"] == photo


def test_line_without_photos_has_no_image(guest, shop):
    assert guest.add(shop["m"]).data["items"][0]["image"] is None


def test_a_variant_without_a_color_gets_its_own_photo_or_the_main_one(guest, shop):
    product = shop["m"].product
    ProductImage.objects.create(product=product, image="glavna", sort_order=0)
    ProductImage.objects.create(product=product, image="velicina-l", sort_order=1, variant=shop["l"])

    assert guest.add(shop["m"]).data["items"][0]["image"] == "glavna"
    images = {item["sku"]: item["image"] for item in guest.add(shop["l"]).data["items"]}
    assert images == {"MAJ-M": "glavna", "MAJ-L": "velicina-l"}


# --- Performance --------------------------------------------------------------

def test_guest_cart_query_count(guest, shop, django_assert_num_queries):
    guest.add(shop["m"])
    guest.add(shop["duks"])
    # find cart by token + reload cart + items (with variant, product, stock) + images
    with django_assert_num_queries(4):
        guest.get()