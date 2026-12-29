"""
Card payments, against a fake Stripe that keeps its payments in a dict. The last tests check
stripe_api itself: webhook signatures and what it does with Stripe's errors.
"""
import json
import os
import subprocess
import sys
import time
from dataclasses import replace
from datetime import timedelta
from decimal import Decimal
from types import SimpleNamespace

import pytest
import stripe
from django.conf import settings
from django.core import mail
from django.core.management import call_command
from django.utils import timezone
from rest_framework.test import APIClient

from cart.models import Cart, CartItem, new_cart_token
from catalog.models import Inventory, Product
from catalog.services import create_product
from orders import card_payments, services, stripe_api
from orders.models import Order, Payment
from orders.services import CheckoutError, OrderActionError, make_guest_token, place_order
from orders.stats import order_stats
from orders.stripe_api import Intent, StripeUnavailable
from shipping.models import ShippingMethod

pytestmark = pytest.mark.django_db

D = Decimal
ADDRESS = {"full_name": "Marko Petrović", "line1": "Knez Mihailova 1", "city": "Beograd",
           "postal_code": "11000", "country": "RS"}
WEBHOOK = "/api/payments/stripe/webhook/"
GUEST_PAYMENT = "/api/orders/guest/payment/"


class FakeStripe:
    """The same functions as stripe_api, with the payments in memory."""

    def __init__(self):
        self.intents = {}
        self.refunded = []
        self.down = False

    def _check(self):
        if self.down:
            raise StripeUnavailable("down")

    def create_intent(self, *, amount, currency, order_number, idempotency_key):
        self._check()
        intent_id = f"pi_{idempotency_key}"
        self.intents.setdefault(intent_id, Intent(intent_id, "requires_payment_method", 0, currency.lower(), "secret"))
        self.amount = stripe_api.minor_units(amount)
        return self.intents[intent_id]

    def get_intent(self, intent_id):
        self._check()
        return self.intents[intent_id]

    def cancel_intent(self, intent_id):
        self._check()
        if self.intents[intent_id].status not in ("succeeded", "processing"):
            self.set(intent_id, status="canceled")
        return self.intents[intent_id]

    def refund_intent(self, intent_id):
        self._check()
        self.refunded.append(intent_id)

    def set(self, intent_id, **changes):
        self.intents[intent_id] = replace(self.intents[intent_id], **changes)

    def pay(self, order, amount=None):
        """The customer's browser confirms the payment with a card that works."""
        intent_id = order.payments.get().provider_charge_id
        self.set(intent_id, status="succeeded", amount_received=amount or self.amount)
        return self.intents[intent_id]


@pytest.fixture
def fake(settings, monkeypatch):
    settings.STRIPE_SECRET_KEY = "sk_test_fake"
    settings.STRIPE_WEBHOOK_SECRET = "whsec_fake"
    fake = FakeStripe()
    for name in ("create_intent", "get_intent", "cancel_intent", "refund_intent"):
        monkeypatch.setattr(stripe_api, name, getattr(fake, name))
    return fake


@pytest.fixture
def variant():
    return create_product(name="Slušalice", slug="slusalice", status=Product.Status.ACTIVE, variants=[
        {"sku": "SLU-1", "price": D("1990.00"), "stock": 5},
    ]).variants.get()


@pytest.fixture
def place(variant):
    pickup = ShippingMethod.objects.create(name="Lično preuzimanje", price=D("0.00"), requires_address=False)

    def _place(user=None, payment_method="card", quantity=2, **overrides):
        cart = Cart.objects.create(user=user) if user else Cart.objects.create(token=new_cart_token())
        CartItem.objects.create(cart=cart, variant=variant, quantity=quantity, price_at_add=variant.price)
        data = {"cart_id": cart.pk, "user": user, "cart_token": cart.token, "email": "kupac@example.com",
                "phone": "+381601234567", "shipping_method_id": pickup.pk, "shipping_address": {},
                "billing_address": ADDRESS, "expected_total": variant.price * quantity,
                "payment_method": payment_method}
        return place_order(**{**data, **overrides})[0]
    return _place


@pytest.fixture
def paid(place, fake, django_capture_on_commit_callbacks):
    """A paid card order, its confirmation email already sent."""
    order = place()
    card_payments.payment_state(order)
    with django_capture_on_commit_callbacks(execute=True):
        card_payments.settle(fake.pay(order))
    mail.outbox.clear()
    order.refresh_from_db()
    return order


@pytest.fixture
def staff(make_user):
    return make_user(email="staff@example.com", is_staff=True)


def stock(variant):
    inventory = Inventory.objects.get(variant=variant)
    return inventory.quantity, inventory.reserved_quantity


def states(order):
    order.refresh_from_db()
    return order.status, order.payment_status, order.payments.get().status


def make_late(order):
    Order.objects.filter(pk=order.pk).update(reserved_until=timezone.now() - timedelta(seconds=1))
    order.refresh_from_db()


def signed(event_type, intent, secret="whsec_fake"):
    """A webhook body and headers, signed the way Stripe signs them."""
    payload = json.dumps({"id": "evt_1", "object": "event", "type": event_type, "data": {"object": {
        "object": "payment_intent", "id": intent.id, "status": intent.status, "currency": intent.currency,
        "amount_received": intent.amount_received, "client_secret": intent.client_secret}}})
    now = int(time.time())
    signature = stripe.WebhookSignature._compute_signature(f"{now}.{payload}", secret)
    return {"data": payload, "content_type": "application/json", "HTTP_STRIPE_SIGNATURE": f"t={now},v1={signature}"}


# --- Checkout ----------------------------------------------------------------------------

def test_card_checkout_only_reserves_and_sends_nothing(place, fake, variant, django_capture_on_commit_callbacks):
    with django_capture_on_commit_callbacks(execute=True):
        order = place()

    assert states(order) == ("awaiting_payment", "unpaid", "pending")
    assert order.payment_method == "card"
    assert order.payments.get().provider == "stripe"
    assert timedelta(minutes=29) < order.reserved_until - timezone.now() <= timedelta(minutes=30)
    assert stock(variant) == (5, 2)
    assert mail.outbox == []
    assert fake.intents == {}                               # no request to Stripe inside checkout


def test_cash_checkout_is_unchanged(place, fake, variant, django_capture_on_commit_callbacks):
    with django_capture_on_commit_callbacks(execute=True):
        order = place(payment_method="cod")

    assert states(order) == ("pending", "unpaid", "pending")
    assert (order.payment_method, order.reserved_until, order.payments.get().provider) == ("cod", None, "cod")
    assert stock(variant) == (3, 0)
    assert len(mail.outbox) == 1


def test_checkout_api_takes_the_payment_method(variant, fake):
    pickup = ShippingMethod.objects.create(name="Lično preuzimanje", price=D("0.00"), requires_address=False)
    cart = Cart.objects.create(token=new_cart_token())
    CartItem.objects.create(cart=cart, variant=variant, quantity=1, price_at_add=variant.price)
    body = {"cart_id": str(cart.pk), "email": "kupac@example.com", "phone": "0601234567", "expected_total": "1990.00",
            "shipping_method": str(pickup.pk), "billing_address": ADDRESS, "payment_method": "bitcoin"}
    post = lambda: APIClient().post("/api/checkout/", body, format="json", HTTP_X_CART_TOKEN=cart.token)  # noqa: E731

    assert post().status_code == 400
    body["payment_method"] = "card"
    response = post()
    assert response.status_code == 201, response.data
    assert (response.data["status"], response.data["payment_method"]) == ("awaiting_payment", "card")
    assert response.data["reserved_until"]


def test_no_key_means_no_card_payments(place, variant):
    with pytest.raises(CheckoutError) as error:
        place()
    assert error.value.code == "card_unavailable"
    assert not Order.objects.exists()
    assert stock(variant) == (5, 0)


def test_too_small_for_a_card(place, fake, variant):
    variant.price = D("99.00")
    variant.save()
    with pytest.raises(CheckoutError) as error:
        place(quantity=1)
    assert error.value.code == "card_total_too_low"


def test_unpaid_card_orders_count_as_open_and_paid_ones_dont(place, paid, settings):
    settings.CHECKOUT_MAX_OPEN_ORDERS = 1
    place(quantity=1)                                       # the paid one doesn't count
    with pytest.raises(CheckoutError) as error:
        place(quantity=1)
    assert error.value.code == "too_many_open_orders"


# --- Paying ------------------------------------------------------------------------------

def test_guest_pays(place, fake, variant, django_capture_on_commit_callbacks):
    order = place()
    client, token = APIClient(), {"HTTP_X_ORDER_TOKEN": make_guest_token(order)}

    first = client.post(GUEST_PAYMENT, **token)
    assert first.status_code == 200, first.data
    assert (first.data["status"], first.data["client_secret"]) == ("awaiting_payment", "secret")
    assert first["Cache-Control"] == "no-store"
    client.post(GUEST_PAYMENT, **token)                     # page reloaded: the same payment
    assert len(fake.intents) == 1
    assert fake.amount == 398000                            # 3980.00 RSD in paras

    fake.pay(order)
    with django_capture_on_commit_callbacks(execute=True):
        done = client.post(GUEST_PAYMENT, **token)
    assert (done.data["status"], done.data["payment_status"], done.data["client_secret"]) == ("pending", "paid", None)
    assert states(order) == ("pending", "paid", "succeeded")
    assert order.reserved_until is None
    assert stock(variant) == (3, 0)
    assert len(mail.outbox) == 1


def test_customer_pays_only_their_own_order(place, fake, make_user, client_for):
    me, other = make_user(email="me@example.com"), make_user(email="other@example.com")
    url = f"/api/orders/{place(user=me).order_number}/payment/"
    assert client_for(me).post(url).data["client_secret"] == "secret"
    assert client_for(other).post(url).status_code == 404
    assert APIClient().post(url).status_code in (401, 403)


@pytest.mark.parametrize("token", ["", "not-a-token"])
def test_bad_guest_token(token, fake):
    assert APIClient().post(GUEST_PAYMENT, HTTP_X_ORDER_TOKEN=token).status_code == 404


def test_cash_order_has_nothing_to_pay(place, fake):
    order = place(payment_method="cod")
    assert card_payments.payment_state(order)[1] is None
    assert fake.intents == {}


def test_stripe_down_changes_nothing(place, fake):
    order = place()
    fake.down = True
    response = APIClient().post(GUEST_PAYMENT, HTTP_X_ORDER_TOKEN=make_guest_token(order))
    assert (response.status_code, response.data["code"]) == (503, "payment_unavailable")
    assert states(order) == ("awaiting_payment", "unpaid", "pending")


# --- Webhook -----------------------------------------------------------------------------

def test_webhook_settles_once(place, fake, variant, django_capture_on_commit_callbacks):
    order = place()
    card_payments.payment_state(order)
    request = signed("payment_intent.succeeded", fake.pay(order))
    with django_capture_on_commit_callbacks(execute=True):
        assert APIClient().post(WEBHOOK, **request).status_code == 200
        assert APIClient().post(WEBHOOK, **request).status_code == 200        # Stripe may repeat it
        card_payments.payment_state(order)                                    # and the page asks too

    assert states(order) == ("pending", "paid", "succeeded")
    assert stock(variant) == (3, 0)
    assert order.events.filter(type="payment_changed").count() == 1
    assert len(mail.outbox) == 1


def test_webhook_with_a_wrong_signature(place, fake):
    order = place()
    card_payments.payment_state(order)
    request = signed("payment_intent.succeeded", fake.pay(order), secret="whsec_someone_else")
    assert APIClient().post(WEBHOOK, **request).status_code == 400
    assert APIClient().post(WEBHOOK, data="{}", content_type="application/json").status_code == 400
    assert states(order)[0] == "awaiting_payment"


def test_webhook_about_something_else(place, fake):
    order = place()
    card_payments.payment_state(order)
    unknown = Intent("pi_unknown", "succeeded", 100, "rsd")
    assert APIClient().post(WEBHOOK, **signed("payment_intent.succeeded", unknown)).status_code == 200
    failed = fake.get_intent(order.payments.get().provider_charge_id)
    assert APIClient().post(WEBHOOK, **signed("payment_intent.payment_failed", failed)).status_code == 200
    assert states(order)[0] == "awaiting_payment"


def test_webhook_without_our_secret(settings):
    settings.STRIPE_WEBHOOK_SECRET = ""                     # must never mean "believe everyone"
    request = signed("payment_intent.succeeded", Intent("pi_1", "succeeded", 100, "rsd"), secret="")
    assert APIClient().post(WEBHOOK, **request).status_code == 503


@pytest.mark.parametrize("changes", [{"amount_received": 100}, {"currency": "eur"}])
def test_wrong_amount_or_currency_sells_nothing(place, fake, variant, changes):
    order = place()
    card_payments.payment_state(order)
    card_payments.settle(replace(fake.pay(order), **changes))
    assert states(order) == ("awaiting_payment", "unpaid", "pending")
    assert stock(variant) == (5, 2)


# --- Too late ----------------------------------------------------------------------------

@pytest.mark.parametrize("opened", [True, False])
def test_late_order_is_cancelled_and_stock_released(place, fake, variant, opened):
    order = place()
    if opened:
        card_payments.payment_state(order)
    make_late(order)

    order, secret = card_payments.payment_state(order)
    assert secret is None
    assert states(order) == ("cancelled", "unpaid", "failed")
    assert stock(variant) == (5, 0)
    assert [intent.status for intent in fake.intents.values()] == (["canceled"] if opened else [])


def test_paid_at_the_last_moment_goes_through(place, fake, variant):
    order = place()
    card_payments.payment_state(order)
    fake.pay(order)
    make_late(order)
    card_payments.expire(order)
    assert states(order) == ("pending", "paid", "succeeded")
    assert stock(variant) == (3, 0)


def test_bank_still_deciding_keeps_the_stock(place, fake, variant):
    order = place()
    card_payments.payment_state(order)
    fake.set(order.payments.get().provider_charge_id, status="processing")
    make_late(order)
    card_payments.expire(order)
    assert states(order)[0] == "awaiting_payment"
    assert stock(variant) == (5, 2)


def test_payment_started_while_expiring_keeps_the_stock(place, fake, variant):
    order = place()
    card_payments.payment_state(order)                      # expire() looked before this and saw no payment
    card_payments._release(order, "")
    assert states(order)[0] == "awaiting_payment"
    assert stock(variant) == (5, 2)


def test_order_expired_while_the_payment_was_created(place, fake, monkeypatch):
    order = place()

    def slow_create(**kwargs):
        card_payments._release(order, "")
        return fake.create_intent(**kwargs)
    monkeypatch.setattr(stripe_api, "create_intent", slow_create)

    result, secret = card_payments.payment_state(order)
    assert (result.status, secret) == ("cancelled", None)
    assert [intent.status for intent in fake.intents.values()] == ["canceled"]      # can't be paid any more


def test_money_for_a_cancelled_order_is_recorded_not_sold(place, fake, variant):
    order = place()
    card_payments.payment_state(order)
    intent_id = order.payments.get().provider_charge_id
    card_payments._release(order, intent_id)
    card_payments.settle(fake.pay(order))
    assert states(order) == ("cancelled", "paid", "succeeded")
    assert stock(variant) == (5, 0)
    assert "mark_refunded" in services.available_actions(order)


def test_cleanup_command(place, fake, variant, capsys):
    late, unreachable, fresh = place(quantity=1), place(quantity=1), place(quantity=1)
    card_payments.payment_state(unreachable)
    make_late(late)
    make_late(unreachable)
    fake.down = True                                        # only the opened one needs Stripe

    call_command("expire_card_payments")
    assert [states(order)[0] for order in (late, unreachable, fresh)] == [
        "cancelled", "awaiting_payment", "awaiting_payment"]
    assert stock(variant) == (5, 2)
    output = capsys.readouterr()
    assert "Cancelled 1 " in output.out
    assert unreachable.order_number in output.err


# --- Staff -------------------------------------------------------------------------------

def test_staff_can_only_wait_for_an_unpaid_card_order(place, fake, staff):
    order = place()
    assert set(services.available_actions(order)).isdisjoint({"confirm", "cancel", "mark_paid", "mark_refunded"})
    for action in (lambda: services.confirm_order(order, by=staff),
                   lambda: services.cancel_order(order, by=staff, reason="x"),
                   lambda: services.mark_paid(order, by=staff)):
        with pytest.raises(OrderActionError):
            action()
    assert states(order)[0] == "awaiting_payment"


def test_cancelling_a_paid_order_refunds_it(paid, fake, staff, variant, django_capture_on_commit_callbacks):
    with django_capture_on_commit_callbacks(execute=True):
        services.cancel_order(paid, by=staff, reason="Kupac je odustao")
    assert states(paid) == ("cancelled", "refunded", "refunded")
    assert fake.refunded == [paid.payments.get().provider_charge_id]
    assert stock(variant) == (5, 0)
    assert "mark_refunded" not in services.available_actions(paid)


def test_failed_refund_can_be_tried_again(paid, fake, client_for, django_capture_on_commit_callbacks, make_user):
    boss = client_for(make_user(email="boss@example.com", is_staff=True, is_superuser=True))
    url = f"/api/staff/orders/{paid.order_number}/"
    fake.down = True
    with django_capture_on_commit_callbacks(execute=True):
        cancelled = boss.post(url + "cancel/", {"reason": "Kupac je odustao"}, format="json")
    assert cancelled.status_code == 200, cancelled.data
    assert states(paid) == ("cancelled", "paid", "succeeded")

    # Staff find it: on the home page's list, in the filter, on the order.
    assert boss.get("/api/staff/orders/summary/").data["refund_due"] == 1
    assert [row["order_number"] for row in boss.get("/api/staff/orders/?refund_due=true").data["results"]] == [
        paid.order_number]
    assert "mark_refunded" in cancelled.data["allowed_actions"]

    refused = boss.post(url + "mark-refunded/")
    assert (refused.status_code, refused.data["code"]) == (503, "refund_failed")
    assert states(paid) == ("cancelled", "paid", "succeeded")

    fake.down = False
    assert boss.post(url + "mark-refunded/").status_code == 200
    assert states(paid) == ("cancelled", "refunded", "refunded")
    assert boss.post(url + "mark-refunded/").status_code == 409
    assert boss.get("/api/staff/orders/summary/").data["refund_due"] == 0
    assert boss.get("/api/staff/orders/?refund_due=true").data["count"] == 0
    assert len(fake.refunded) == 1


def test_returned_card_order_is_refunded_by_staff(paid, fake, staff):
    Order.objects.filter(pk=paid.pk).update(status="returned")
    services.mark_refunded(paid, by=staff)
    assert states(paid) == ("returned", "refunded", "refunded")
    assert len(fake.refunded) == 1


def test_demo_payment_is_refunded_only_here(paid, fake, staff):
    """Demo orders were never paid at Stripe: no payment id, so there's nothing to ask it."""
    Order.objects.filter(pk=paid.pk).update(status="returned")
    Payment.objects.filter(order=paid).update(provider_charge_id="")
    services.mark_refunded(paid, by=staff)
    assert states(paid)[1] == "refunded"
    assert fake.refunded == []


def test_unpaid_card_orders_are_not_sales(place, paid):
    before = order_stats()
    place()
    assert order_stats() == before


# --- stripe_api and settings -------------------------------------------------------------

def client_that(**methods):
    """A Stripe client whose payment_intents / refunds methods are the given functions."""
    service = SimpleNamespace(**methods)
    return lambda: SimpleNamespace(v1=SimpleNamespace(payment_intents=service, refunds=service))


def fails_with(error):
    def call(*args, **kwargs):
        raise error
    return call


INTENT = {"id": "pi_1", "status": "succeeded", "amount_received": 100, "currency": "rsd", "client_secret": "s"}


def test_cancelling_a_paid_intent_says_it_was_paid(monkeypatch):
    error = stripe.InvalidRequestError("no", None, code="payment_intent_unexpected_state")
    monkeypatch.setattr(stripe_api, "_client", client_that(cancel=fails_with(error), retrieve=lambda _: INTENT))
    assert stripe_api.cancel_intent("pi_1").status == "succeeded"


def test_refunding_twice_counts_as_done(monkeypatch):
    error = stripe.InvalidRequestError("no", None, code="charge_already_refunded")
    monkeypatch.setattr(stripe_api, "_client", client_that(create=fails_with(error)))
    stripe_api.refund_intent("pi_1")


@pytest.mark.parametrize("create", [
    fails_with(stripe.APIConnectionError("no network")),
    fails_with(stripe.InvalidRequestError("other", None, code="resource_missing")),
    lambda _: {"status": "failed"},
])
def test_refund_that_didnt_happen_is_an_error(monkeypatch, create):
    monkeypatch.setattr(stripe_api, "_client", client_that(create=create))
    with pytest.raises(StripeUnavailable):
        stripe_api.refund_intent("pi_1")


@pytest.mark.parametrize(("key", "starts"), [("sk_live_abc", False), ("sk_test_abc", True), ("", True)])
def test_backend_refuses_a_live_key(key, starts):
    result = subprocess.run([sys.executable, "-c", "import core.settings"], cwd=settings.BASE_DIR,
                            env={**os.environ, "STRIPE_SECRET_KEY": key}, capture_output=True, text=True)
    assert (result.returncode == 0) is starts, result.stderr
    assert key == "" or key not in result.stderr            # never print a key
