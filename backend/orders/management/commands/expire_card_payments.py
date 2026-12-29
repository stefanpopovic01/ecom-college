"""
Cancel card orders nobody paid in time and release their stock. Run every few minutes (cron /
scheduler on the server):

    python manage.py expire_card_payments

The customer's own order page does the same for their order, so this is for the ones who
closed it. Stripe is asked first: an order that was paid after all goes through instead.
"""
from django.core.management.base import BaseCommand
from django.utils import timezone

from orders.card_payments import expire
from orders.models import Order
from orders.stripe_api import StripeUnavailable


class Command(BaseCommand):
    help = "Cancel card orders nobody paid in time and release their stock."

    def handle(self, *args, **options):
        late = Order.objects.filter(status=Order.Status.AWAITING_PAYMENT, reserved_until__lte=timezone.now())
        cancelled = 0
        for order in late:
            try:
                cancelled += expire(order).status == Order.Status.CANCELLED
            except StripeUnavailable as error:               # the others may still work; this one next time
                self.stderr.write(f"{order.order_number}: {error}")
        self.stdout.write(self.style.SUCCESS(f"Cancelled {cancelled} unpaid orders."))
