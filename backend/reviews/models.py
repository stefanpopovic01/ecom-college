import uuid

from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone

from catalog.models import Product


class Review(models.Model):
    """
    A customer's stars and text about a product they bought. The shop shows only approved
    ones. One per customer and product: writing again changes the same review.
    """

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"          # waiting for staff to read it
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviews")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField()
    text = models.TextField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    # When the customer last sent it: the date the shop shows, and which text staff read (services.moderate).
    submitted_at = models.DateTimeField(default=timezone.now)
    moderated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name="moderated_reviews")
    moderated_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]
        permissions = [("moderate_reviews", "Can approve and reject reviews")]
        indexes = [
            models.Index(fields=["product", "status", "-submitted_at"], name="review_product_status_idx"),
            models.Index(fields=["status", "-submitted_at"], name="review_status_submitted_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["user", "product"], name="one_review_per_user_and_product"),
            models.CheckConstraint(condition=Q(rating__gte=1) & Q(rating__lte=5), name="review_rating_1_to_5"),
        ]

    def __str__(self):
        return f"{self.rating}/5 {self.product_id} ({self.status})"
