"""
Card payments: what a payment at Stripe means for our order.

  checkout          the order waits for payment, its stock is only reserved (services.place_order)
  payment_state     the customer's page asks: pay now, already paid, or too late?
  settle            Stripe has the money: the stock is sold and the order becomes an ordinary new one
  expire            nobody paid in time: the order is cancelled and the stock released

settle is reached in two ways, the customer's page and Stripe's webhook, in any order and any
number of times; the first one does the work. Requests to Stripe are made before our rows are
locked, so what they said is checked again under the lock.
"""
import logging

from django.db import transaction
from django.utils import timezone

from catalog.inventory import commit_sale, release_stock

from . import emails, stripe_api
from .models import Order, OrderEvent, Payment

logger = logging.getLogger(__name__)

PROVIDER = "stripe"


def payment_state(order):
    """
    Bring the order up to date with Stripe. Returns (order, client_secret); the secret, which
    the browser pays with, is None when there is nothing to pay (paid, too late, cash).
    """
    if order.status != Order.Status.AWAITING_PAYMENT:
        return order, None
    payment = order.payments.get(provider=PROVIDER)
    if order.reserved_until <= timezone.now():
        return expire(order), None

    if payment.provider_charge_id:
        intent = stripe_api.get_intent(payment.provider_charge_id)
    else:
        intent = stripe_api.create_intent(amount=payment.amount, currency=payment.currency,
                                          order_number=order.order_number, idempotency_key=payment.idempotency_key)
        saved = Payment.objects.filter(pk=payment.pk, status=Payment.Status.PENDING).update(
            provider_charge_id=intent.id, updated_at=timezone.now())
        if not saved:                                        # the order expired while Stripe was answering
            stripe_api.cancel_intent(intent.id)
            return Order.objects.get(pk=order.pk), None

    if intent.status == "succeeded":
        return settle(intent), None
    return order, intent.client_secret


@transaction.atomic
def settle(intent):
    """Stripe has the money. Returns the order, or None if the payment isn't one of ours."""
    payment = Payment.objects.filter(provider=PROVIDER, provider_charge_id=intent.id).first()
    if payment is None:
        return None
    order = Order.objects.select_for_update().get(pk=payment.order_id)
    payment.refresh_from_db()                                # as it is now that we hold the lock
    if payment.status in (Payment.Status.SUCCEEDED, Payment.Status.REFUNDED):
        return order
    if (intent.amount_received, intent.currency.upper()) != (stripe_api.minor_units(payment.amount), payment.currency):
        # We set the amount ourselves, so this means a bug. Don't sell; a person has to look.
        logger.error("Payment %s for %s: received %s %s, expected %s %s.", intent.id, order.order_number,
                     intent.amount_received, intent.currency, payment.amount, payment.currency)
        return order

    payment.status = Payment.Status.SUCCEEDED
    payment.save(update_fields=["status", "updated_at"])
    order.payment_status = Order.PaymentStatus.PAID
    OrderEvent.objects.create(order=order, type=OrderEvent.Type.PAYMENT_CHANGED, from_value="unpaid", to_value="paid",
                              note="Plaćeno karticom.")

    if order.status == Order.Status.AWAITING_PAYMENT:
        items = {item.variant_id: item.quantity for item in order.items.all()}
        commit_sale(items, note=f"Porudžbina {order.order_number}", order=order)
        order.status = Order.Status.PENDING
        order.reserved_until = None
        OrderEvent.objects.create(order=order, type=OrderEvent.Type.STATUS_CHANGED,
                                  from_value=Order.Status.AWAITING_PAYMENT, to_value=Order.Status.PENDING)
        transaction.on_commit(lambda: emails.send_order_confirmation(order), robust=True)
    else:
        # expire() cancels the payment at Stripe first, so this shouldn't happen. If it does,
        # the money is recorded on the cancelled order, where staff see it and can send it back.
        logger.error("Payment %s arrived for %s, which is %s.", intent.id, order.order_number, order.status)
    order.save(update_fields=["status", "payment_status", "reserved_until", "updated_at"])
    return order


def expire(order):
    """
    Nobody paid in time. The payment is cancelled at Stripe before the stock is released, so an
    order can't be paid after its stock went to someone else. If the money did arrive at the
    last moment, the order goes through instead.
    """
    payment = order.payments.get(provider=PROVIDER)
    intent_id = payment.provider_charge_id
    if intent_id:
        intent = stripe_api.cancel_intent(intent_id)
        if intent.status == "succeeded":
            return settle(intent)
        if intent.status != "canceled":                      # the bank is still deciding: ask again later
            return order
    return _release(order, intent_id)


@transaction.atomic
def _release(order, intent_id):
    order = Order.objects.select_for_update().get(pk=order.pk)
    payment = order.payments.get(provider=PROVIDER)
    # Someone else finished it, or a payment was started that we haven't cancelled: not now.
    if order.status != Order.Status.AWAITING_PAYMENT or payment.provider_charge_id != intent_id:
        return order
    items = {item.variant_id: item.quantity for item in order.items.all()}
    release_stock(items, note=f"Porudžbina {order.order_number} nije plaćena", order=order)
    payment.status = Payment.Status.FAILED
    payment.save(update_fields=["status", "updated_at"])
    order.status = Order.Status.CANCELLED
    order.reserved_until = None
    order.save(update_fields=["status", "reserved_until", "updated_at"])
    OrderEvent.objects.create(order=order, type=OrderEvent.Type.STATUS_CHANGED,
                              from_value=Order.Status.AWAITING_PAYMENT, to_value=Order.Status.CANCELLED,
                              note="Isteklo je vreme za plaćanje karticom.")
    return order
