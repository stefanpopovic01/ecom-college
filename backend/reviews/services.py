from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from orders.models import Order

from .models import Review


class ReviewError(Exception):
    """A refusal, with a code for the API's answer."""

    def __init__(self, code, detail):
        super().__init__(detail)
        self.code = code
        self.detail = detail


def has_bought(user, product):
    """
    True if a delivered order of this customer has the product. Orders placed as a guest
    count too, but only once the account's email is confirmed: otherwise anyone could
    register with someone else's address and review what that person bought.
    """
    mine = Q(user=user)
    if user.email_verified_at is not None:
        mine |= Q(user=None, email__iexact=user.email)
    return Order.objects.filter(mine, status=Order.Status.DELIVERED, items__variant__product=product).exists()


def own_review(user, product):
    return Review.objects.filter(user=user, product=product).first()


def can_review(user, product):
    """Bought it, or already wrote one: a returned order doesn't stop them from correcting their text."""
    return own_review(user, product) is not None or has_bought(user, product)


def submit_review(user, product, rating, text):
    """Write the customer's review, or change it. Either way staff read it (again) before the shop shows it."""
    if not can_review(user, product):
        raise ReviewError("not_bought", "Only customers who received this product can review it.")
    review, _ = Review.objects.update_or_create(user=user, product=product, defaults={
        "rating": rating, "text": text, "status": Review.Status.PENDING, "submitted_at": timezone.now(),
        "moderated_by": None, "moderated_at": None,
    })
    return review


@transaction.atomic
def moderate(review_id, status, by, submitted_at):
    """
    Approve or reject. submitted_at says which text staff had on screen: if the customer
    changed it since, the new text would go public unread, so it's refused.
    """
    review = Review.objects.select_for_update().get(pk=review_id)
    if review.submitted_at != submitted_at:
        raise ReviewError("review_changed", "The customer changed this review. Read it again.")
    if review.status != status:
        review.status = status
        review.moderated_by = by
        review.moderated_at = timezone.now()
        review.save(update_fields=["status", "moderated_by", "moderated_at"])
    return review
