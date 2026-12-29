import uuid

from django.conf import settings
from django.db import models

from catalog.models import Product


class Favorite(models.Model):
    """A product a customer saved with the heart. Only for accounts: guests have no list."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorites")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="favorites")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "product"], name="one_favorite_per_user_and_product"),
        ]

    def __str__(self):
        return f"{self.user_id} ♥ {self.product_id}"
