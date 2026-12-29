"""
The only file that talks to Stripe. The rules about orders are in card_payments.py; tests
replace the functions here, so no test ever reaches Stripe.

Stripe calls one payment a PaymentIntent: it's created with an amount, the customer's
browser confirms it with a card (the number goes straight to Stripe, never to us), and it
ends as "succeeded" or "canceled". Amounts are in paras: 1990.00 RSD is 199000.
"""
from dataclasses import dataclass

import stripe
from django.conf import settings


class StripeUnavailable(Exception):
    """Stripe couldn't be reached or refused the request. Nothing of ours has changed."""


class BadSignature(Exception):
    """A webhook that Stripe didn't send, or that was changed on the way."""


@dataclass(frozen=True)
class Intent:
    id: str
    status: str
    amount_received: int
    currency: str
    client_secret: str = ""      # lets a browser pay this one payment; only for the order's own customer


def _client():
    # A short timeout: customers and locked rows wait for the answer. The library repeats a
    # request lost on the way, with the same idempotency key, so nothing happens twice.
    return stripe.StripeClient(settings.STRIPE_SECRET_KEY, max_network_retries=1,
                               http_client=stripe.RequestsClient(timeout=10),
                               base_addresses={"api": settings.STRIPE_API_BASE} if settings.STRIPE_API_BASE else None)


def _intent(data):
    return Intent(id=data["id"], status=data["status"], amount_received=data["amount_received"],
                  currency=data["currency"], client_secret=data["client_secret"] or "")


def minor_units(amount):
    return int(amount * 100)


def create_intent(*, amount, currency, order_number, idempotency_key):
    """The same key always gives the same payment, so a repeated request can't make a second one."""
    try:
        return _intent(_client().v1.payment_intents.create(
            {"amount": minor_units(amount), "currency": currency.lower(),
             "description": f"Porudžbina {order_number}", "metadata": {"order_number": order_number},
             # Cards, and nothing that would send the customer to another site and back.
             "automatic_payment_methods": {"enabled": True, "allow_redirects": "never"}},
            {"idempotency_key": idempotency_key},
        ))
    except stripe.StripeError as error:
        raise StripeUnavailable(str(error)) from error


def get_intent(intent_id):
    try:
        return _intent(_client().v1.payment_intents.retrieve(intent_id))
    except stripe.StripeError as error:
        raise StripeUnavailable(str(error)) from error


def cancel_intent(intent_id):
    """
    Cancel it, so it can't be paid any more. Returns the payment as it ended: "canceled", or
    "succeeded" when the customer was faster.
    """
    try:
        return _intent(_client().v1.payment_intents.cancel(intent_id))
    except stripe.InvalidRequestError:
        return get_intent(intent_id)              # already paid or already canceled: say which
    except stripe.StripeError as error:
        raise StripeUnavailable(str(error)) from error


def refund_intent(intent_id):
    """Send all the money back. Already sent back counts as done, so trying again is safe."""
    try:
        refund = _client().v1.refunds.create({"payment_intent": intent_id})
    except stripe.StripeError as error:
        if error.code == "charge_already_refunded":
            return
        raise StripeUnavailable(str(error)) from error
    if refund["status"] in ("failed", "canceled"):
        raise StripeUnavailable(f"The refund ended as {refund['status']}.")


def read_event(payload, signature):
    """A webhook's (type, Intent or None), once its signature proves Stripe sent it."""
    try:
        event = stripe.Webhook.construct_event(payload, signature, settings.STRIPE_WEBHOOK_SECRET)
    except (ValueError, stripe.SignatureVerificationError) as error:
        raise BadSignature(str(error)) from error
    data = event["data"]["object"]
    return event["type"], _intent(data) if data["object"] == "payment_intent" else None
