"""Reviews: customers write about what they received, staff approve, and only then does the shop show it."""
from datetime import timedelta
from decimal import Decimal

import pytest
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.utils import timezone

from accounts.models import User
from catalog.models import Product
from catalog.services import create_product
from orders.models import Order, OrderItem
from reviews.models import Review
from shipping.models import ShippingMethod

pytestmark = pytest.mark.django_db

TEXT = "Odličan zvuk, preporuka."
STAFF = "/api/staff/reviews/"


def mine(product):
    return f"/api/reviews/mine/{product.pk}/"


def public(product):
    return f"/api/products/{product.slug}/reviews/"


def send(client, product, rating=5, text=TEXT):
    return client.put(mine(product), {"rating": rating, "text": text}, format="json")


@pytest.fixture
def product():
    return create_product(name="Slušalice Volt", slug="slusalice-volt", status=Product.Status.ACTIVE,
                          variants=[{"sku": "SL-A", "price": "3000.00", "stock": 4},
                                    {"sku": "SL-B", "price": "4000.00", "stock": 5}])


@pytest.fixture
def order_for(product):
    """Factory: an order with the product, delivered unless said otherwise."""
    method = ShippingMethod.objects.create(name="Dostava", price="0.00")

    def _order(user=None, email=None, status=Order.Status.DELIVERED):
        variant = product.variants.first()
        order = Order.objects.create(
            order_number=f"T-{Order.objects.count()}", user=user, email=email or user.email, phone="+381601234567",
            status=status, subtotal=variant.price, grand_total=variant.price, tax_rate=20, tax_total=Decimal("0.00"),
            billing_address={}, shipping_method=method, shipping_method_name=method.name)
        OrderItem.objects.create(order=order, variant=variant, product_name=product.name, sku=variant.sku,
                                 unit_price=variant.price, quantity=1, line_total=variant.price)
        return order
    return _order


@pytest.fixture
def buyer(make_user, client_for, order_for):
    """Factory: a logged-in customer who received the product."""
    def _buyer(email="jovana@example.com", first_name="Jovana", last_name="Petrović"):
        user = make_user(email=email, first_name=first_name, last_name=last_name)
        order_for(user)
        client = client_for(user)
        client.user = user
        return client
    return _buyer


@pytest.fixture
def staff(make_user, client_for):
    """Factory: a logged-in member of a staff group."""
    call_command("setup_groups")

    def _staff(group):
        user = make_user(email=f"{group.lower()}@shop.rs", is_staff=True, first_name="Ivana", last_name="Savić")
        user.groups.add(Group.objects.get(name=group))
        return client_for(user)
    return _staff


def decide(client, review, action, submitted_at=None):
    return client.post(f"{STAFF}{review.pk}/{action}/",
                       {"submitted_at": (submitted_at or review.submitted_at).isoformat()}, format="json")


# --- Who may write ------------------------------------------------------------------

def test_guests_read_but_do_not_write(api_client, product):
    assert api_client.get(public(product)).status_code == 200
    for response in (api_client.get(mine(product)), send(api_client, product), api_client.delete(mine(product))):
        assert response.status_code == 401


def test_only_a_delivered_order_counts(customer, client_for, order_for, product):
    client = client_for(customer)
    for status in Order.Status.values:
        order = order_for(customer, status=status)
        allowed = status == Order.Status.DELIVERED
        assert client.get(mine(product)).data["can_review"] is allowed, status
        if not allowed:
            refused = send(client, product)
            assert (refused.status_code, refused.data["code"]) == (403, "not_bought")
        order.delete()
    assert Review.objects.count() == 0


def test_someone_elses_order_does_not_count(customer, client_for, make_user, order_for, product):
    order_for(make_user(email="druga@example.com"))
    assert send(client_for(customer), product).status_code == 403


def test_guest_orders_count_once_the_email_is_confirmed(customer, client_for, order_for, product):
    order_for(email=customer.email.upper())
    client = client_for(customer)
    assert send(client, product).status_code == 403

    customer.email_verified_at = timezone.now()
    customer.save()
    assert send(client, product).status_code == 200


@pytest.mark.parametrize("body", [
    {"rating": 0, "text": TEXT}, {"rating": 6, "text": TEXT}, {"text": TEXT}, {"rating": 5},
    {"rating": 5, "text": "Super"}, {"rating": 5, "text": "          " * 3}, {"rating": 5, "text": "a" * 2001},
])
def test_bad_input_is_refused(buyer, product, body):
    assert buyer().put(mine(product), body, format="json").status_code == 400


def test_the_database_refuses_impossible_stars(customer, product):
    with pytest.raises(IntegrityError), transaction.atomic():
        Review.objects.create(user=customer, product=product, rating=6, text=TEXT)


def test_a_product_off_sale_has_no_reviews_page(api_client, buyer, product):
    client = buyer()
    Product.objects.update(status=Product.Status.ARCHIVED)
    assert api_client.get(public(product)).status_code == 404
    assert send(client, product).status_code == 404


def test_writing_is_limited_but_reading_is_not(buyer, product, monkeypatch):
    from rest_framework.throttling import ScopedRateThrottle
    monkeypatch.setitem(ScopedRateThrottle.THROTTLE_RATES, "reviews", "2/hour")
    client = buyer()
    assert [send(client, product).status_code for _ in range(3)] == [200, 200, 429]
    assert [client.get(mine(product)).status_code for _ in range(4)] == [200] * 4


# --- From writing to the shop -----------------------------------------------------------

def test_a_review_shows_only_after_approval(api_client, buyer, staff, product):
    client = buyer()
    assert send(client, product, 4).data["status"] == "pending"
    assert api_client.get(public(product)).data["count"] == 0

    assert decide(staff("Podrška"), Review.objects.get(), "approve").data["status"] == "approved"

    [review] = api_client.get(public(product)).data["results"]
    assert (review["author"], review["rating"], review["text"]) == ("Jovana P.", 4, TEXT)
    assert set(review) == {"id", "author", "rating", "text", "submitted_at"}      # no email, no full name
    assert client.get(mine(product)).data["review"]["status"] == "approved"


def test_changing_a_review_sends_it_back_for_approval(api_client, buyer, staff, product):
    client = buyer()
    send(client, product)
    decide(staff("Podrška"), Review.objects.get(), "approve")

    assert send(client, product, 2, "Ipak se pokvarilo posle mesec dana.").data["status"] == "pending"

    review = Review.objects.get()                       # still one
    assert (review.moderated_by, review.moderated_at) == (None, None)
    assert api_client.get(public(product)).data["count"] == 0


def test_after_a_return_an_existing_review_can_still_be_changed(buyer, product):
    client = buyer()
    send(client, product)
    Order.objects.update(status=Order.Status.RETURNED)
    assert client.get(mine(product)).data["can_review"] is True
    assert send(client, product, 1, "Vraćeno, nije radilo kako treba.").status_code == 200


def test_deleting_only_your_own(buyer, product):
    jovana, ana = buyer(), buyer("ana@example.com", "Ana", "Ilić")
    send(jovana, product)
    send(ana, product)
    assert jovana.delete(mine(product)).status_code == 204
    assert Review.objects.get().user == ana.user


def test_deleting_the_account_deletes_its_reviews(buyer, product):
    client = buyer()
    send(client, product)
    User.objects.get(pk=client.user.pk).delete()
    assert Review.objects.count() == 0


# --- Stars in the catalog ---------------------------------------------------------------

def test_average_and_count_come_from_approved_reviews_only(api_client, make_user, product):
    for number, (rating, status) in enumerate([(5, "approved"), (5, "approved"), (4, "approved"),
                                               (1, "pending"), (1, "rejected")]):
        Review.objects.create(user=make_user(email=f"k{number}@example.com"), product=product, rating=rating,
                              text=TEXT, status=status)

    [listed] = api_client.get("/api/products/").data["results"]
    detail = api_client.get(f"/api/products/{product.slug}/").data
    for shown in (listed, detail):
        assert (shown["rating_average"], shown["rating_count"]) == ("4.7", 3)
    # The reviews must not multiply the variants: prices, stock and the variants stay as they are.
    assert (listed["min_price"], listed["max_price"], len(detail["variants"])) == ("3000.00", "4000.00", 2)
    from catalog.queries import listed_products
    assert listed_products().get().available_stock == 9


def test_without_reviews_there_is_no_average(api_client, product):
    [listed] = api_client.get("/api/products/").data["results"]
    assert (listed["rating_average"], listed["rating_count"]) == (None, 0)


def test_the_public_list_does_not_ask_once_per_review(api_client, make_user, product, django_assert_num_queries):
    for number in range(5):
        Review.objects.create(user=make_user(email=f"k{number}@example.com"), product=product, rating=5,
                              text=TEXT, status="approved")
    with django_assert_num_queries(3):                  # the product, the count, the reviews with authors
        api_client.get(public(product))


# --- The dashboard ---------------------------------------------------------------------

@pytest.mark.parametrize(("group", "allowed"), [("Administrator", True), ("Podrška", True),
                                                ("Magacin", False), ("Katalog", False)])
def test_who_approves(buyer, staff, product, group, allowed):
    send(buyer(), product)
    client = staff(group)
    expected = 200 if allowed else 403
    assert client.get(STAFF).status_code == expected
    assert client.get(f"{STAFF}summary/").status_code == expected
    assert decide(client, Review.objects.get(), "approve").status_code == expected


def test_customers_cannot_approve_their_own(buyer, product):
    client = buyer()
    send(client, product)
    assert client.get(STAFF).status_code == 403
    assert decide(client, Review.objects.get(), "approve").status_code == 403


def test_staff_never_approve_a_text_they_have_not_seen(buyer, staff, product):
    client, support = buyer(), staff("Podrška")
    send(client, product)
    seen = support.get(STAFF).data["results"][0]
    send(client, product, 1, "Sasvim drugačiji tekst od prvog.")

    refused = support.post(f"{STAFF}{seen['id']}/approve/", {"submitted_at": seen["submitted_at"]}, format="json")
    assert (refused.status_code, refused.data["code"]) == (409, "review_changed")
    assert Review.objects.get().status == "pending"

    fresh = support.get(STAFF).data["results"][0]
    accepted = support.post(f"{STAFF}{fresh['id']}/approve/", {"submitted_at": fresh["submitted_at"]}, format="json")
    assert (accepted.data["status"], accepted.data["moderated_by"]) == ("approved", "Ivana Savić")


def test_a_decision_can_be_reversed(api_client, buyer, staff, product):
    support = staff("Podrška")
    send(buyer(), product)
    review = Review.objects.get()
    decide(support, review, "approve")
    decide(support, review, "reject")
    assert api_client.get(public(product)).data["count"] == 0
    assert support.get(f"{STAFF}summary/").data == {"pending": 0, "approved": 0, "rejected": 1}


def test_filters_and_search(make_user, staff, product):
    now = timezone.now()
    for number, (first, status, text) in enumerate([("Jovana", "pending", "Odličan bas i zvuk."),
                                                    ("Đorđe", "approved", "Udobne su i lagane.")]):
        user = make_user(email=f"k{number}@example.com", first_name=first, last_name="Petrović")
        Review.objects.create(user=user, product=product, rating=5, text=text, status=status,
                              submitted_at=now - timedelta(days=number))
    support = staff("Podrška")

    def names(query):
        return [review["customer_name"] for review in support.get(f"{STAFF}?{query}").data["results"]]

    assert names("") == ["Jovana Petrović", "Đorđe Petrović"]
    assert names("status=approved") == ["Đorđe Petrović"]
    assert names("search=jovana petrovic") == ["Jovana Petrović"]
    assert names("search=lagane") == ["Đorđe Petrović"]
    assert len(names("search=slusalice volt")) == 2
    assert names("search=nema") == []
