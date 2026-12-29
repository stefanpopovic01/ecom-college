from django.db.models import OuterRef, Subquery

from catalog.queries import listed_products

from .models import Favorite

# Enough for anyone, and few enough to send the whole list at once, without pages.
MAX_FAVORITES = 100


class TooManyFavorites(Exception):
    """The customer already has MAX_FAVORITES products saved."""


def favorite_products(user):
    """
    The customer's favorites as the shop's product list shows them, last saved first.
    A product taken off sale drops out here but stays saved, so it's back when it returns.
    """
    saved_at = Favorite.objects.filter(user=user, product=OuterRef("pk")).values("created_at")
    return (listed_products().annotate(saved_at=Subquery(saved_at))
            .filter(saved_at__isnull=False).order_by("-saved_at", "pk"))


def add_favorite(user, product):
    """Saving it twice is fine. The limit isn't locked: two clicks at once may end one over it."""
    if Favorite.objects.filter(user=user, product=product).exists():
        return
    if Favorite.objects.filter(user=user).count() >= MAX_FAVORITES:
        raise TooManyFavorites
    Favorite.objects.get_or_create(user=user, product=product)


def remove_favorite(user, product_id):
    """Removing one that isn't saved is fine too."""
    Favorite.objects.filter(user=user, product=product_id).delete()
