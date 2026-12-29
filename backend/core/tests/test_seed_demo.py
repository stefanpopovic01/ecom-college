"""
manage.py seed_demo: invented orders that follow the real rules, and a --reset that
removes them without touching anything real.
"""
from io import StringIO

import pytest
from django.core import mail
from django.core.management import CommandError, call_command
from django.db.models import Sum
from django.utils import timezone

from accounts.models import User
from cart.models import Cart, new_cart_token
from cart.services import add_item
from catalog.models import Inventory, Product, StockMovement
from catalog.services import create_product
from discounts.models import DiscountCode
from orders import services as orders
from orders.models import Order
from reviews.models import Review
from reviews.services import has_bought
from shipping.models import ShippingMethod

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def shop(settings):
    settings.DEBUG = True
    ShippingMethod.objects.create(name="Dostava", price="450.00", free_over="5000.00")
    ShippingMethod.objects.create(name="Preuzimanje", price="0.00", requires_address=False)
    for n in range(6):
        create_product(name=f"Slušalice {n}", slug=f"slusalice-{n}", status=Product.Status.ACTIVE,
                       variants=[{"sku": f"SL-{n}", "price": f"{(n + 1) * 2000}.00", "stock": 10}])


def seed(*args):
    out = StringIO()
    call_command("seed_demo", *args, stdout=out)
    return out.getvalue()


def stock():
    return dict(Inventory.objects.values_list("variant__sku", "quantity"))


@pytest.mark.django_db(transaction=True)      # real commits: that's when the shop sends its emails
def test_makes_orders_in_the_past_and_leaves_stock_as_it_was():
    seed("--days", "15")

    assert Order.objects.count() > 20
    assert Order.objects.filter(status="delivered").exists()
    assert not Order.objects.filter(created_at__gt=timezone.now()).exists()
    assert not Order.objects.exclude(email__endswith="@example.com").exists()
    assert set(stock().values()) == {10}
    assert mail.outbox == []


def test_every_stock_history_adds_up():
    seed("--days", "15")
    for inventory in Inventory.objects.all():
        balance = 0
        for movement in StockMovement.objects.filter(variant=inventory.variant).order_by("created_at"):
            balance += movement.quantity_change
            assert movement.quantity_after == balance >= 0
        assert balance == inventory.quantity


def test_card_orders_are_paid_at_once_and_unknown_to_stripe():
    """conftest.py makes any request to Stripe fail the test."""
    seed("--days", "30")
    cards = Order.objects.filter(payment_method="card")
    assert 10 < cards.count() < Order.objects.count() / 2
    assert not cards.exclude(payments__provider="stripe", payments__provider_charge_id="").exists()
    assert not cards.filter(status="awaiting_payment").exists()
    assert not cards.filter(payment_status="unpaid").exclude(status="cancelled").exists()       # only expired ones
    assert Order.objects.filter(status="cancelled", payment_status="paid").count() == 1         # a refund to retry
    assert not Inventory.objects.filter(reserved_quantity__gt=0).exists()


def test_reset_releases_stock_held_by_an_unpaid_card_order(settings):
    seed("--days", "5")
    settings.STRIPE_SECRET_KEY = "sk_test_fake"
    variant = Inventory.objects.first().variant
    cart = Cart.objects.create(token=new_cart_token())
    add_item(cart, variant.pk, 1)
    address = {"full_name": "Ana Test", "line1": "Test 1", "city": "Beograd", "postal_code": "11000", "country": "RS"}
    orders.place_order(cart_id=cart.pk, user=None, cart_token=cart.token, email="proba@example.com",
                       phone="+381611111111", shipping_address={}, billing_address=address,
                       shipping_method_id=ShippingMethod.objects.get(requires_address=False).pk,
                       expected_total=variant.price, payment_method="card")
    assert Inventory.objects.get(variant=variant).reserved_quantity == 1

    seed("--reset", "--days", "5")
    assert not Inventory.objects.filter(reserved_quantity__gt=0).exists()
    assert set(stock().values()) == {10}


def test_reviews_come_from_customers_who_received_the_product():
    seed("--days", "30")
    reviews = Review.objects.select_related("user", "product")
    assert reviews.filter(status="approved").count() > 10
    assert not reviews.filter(submitted_at__gt=timezone.now()).exists()
    for review in reviews:
        assert has_bought(review.user, review.product)


def test_does_nothing_when_there_are_orders():
    seed("--days", "5")
    count = Order.objects.count()
    assert "already has orders" in seed("--days", "5")
    assert Order.objects.count() == count


def test_reset_replaces_the_demo_data_and_keeps_real_data():
    real = User.objects.create_user("kupac@shop.rs", "Lozinka-2026", first_name="Pravi", last_name="Kupac")
    seed("--days", "10")
    old = set(Order.objects.values_list("pk", flat=True))
    kept = Order.objects.filter(status__in=["confirmed", "pending", "packed", "shipped", "delivered"]).first()
    Order.objects.filter(pk=kept.pk).update(email=real.email, user=real)
    sold = -kept.stock_movements.aggregate(total=Sum("quantity_change"))["total"]

    seed("--reset", "--days", "10")

    assert old & set(Order.objects.values_list("pk", flat=True)) == {kept.pk}
    assert User.objects.filter(pk=real.pk).exists()
    assert Cart.objects.filter(order=None).count() == 0
    assert DiscountCode.objects.count() == 6
    assert sum(stock().values()) == 60 - sold


def test_reset_puts_stock_back_after_a_demo_order_was_cancelled_by_hand():
    seed("--days", "10")
    order = Order.objects.filter(status__in=["pending", "confirmed", "packed"]).first()
    if order is None:
        order = Order.objects.filter(status="delivered").first()
        orders.return_order(order, by=None)
    else:
        orders.cancel_order(order, by=None, reason="Ručno")
    assert sum(stock().values()) > 60

    seed("--reset", "--days", "10")
    assert set(stock().values()) == {10}


def test_reset_is_refused_in_production(settings):
    seed("--days", "5")
    settings.DEBUG = False
    with pytest.raises(CommandError, match="DEBUG=False"):
        seed("--reset")
    assert Order.objects.exists()


def test_needs_a_catalog():
    Product.objects.update(status=Product.Status.DRAFT)
    with pytest.raises(CommandError, match="seed_catalog"):
        seed()
