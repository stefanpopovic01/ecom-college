"""Which photo stands for a variant in the cart and on orders."""
from django.db.models import Prefetch

from .models import ProductImage

# The option you can see in a photo, as written in the variants' attributes. One photo of a
# color serves all its sizes. The storefront has the same setting: photoOption in shop.ts.
PHOTO_OPTION = "Boja"


def prefetch_variant_photos():
    """For cart items: loads every product's photos in one query, ready for variant_photo()."""
    return Prefetch(
        "variant__product__images",
        queryset=ProductImage.objects.select_related("variant").order_by("sort_order", "created_at"),
        to_attr="photos",
    )


def variant_photo(variant):
    """
    The public_id of the photo that shows this variant, or "" if the product has no photos:
    the variant's own photo, else one of the same color, else the product's main photo.
    """
    photos = [photo for photo in variant.product.photos if photo.image]
    color = variant.attributes.get(PHOTO_OPTION)

    own = [photo for photo in photos if photo.variant_id == variant.pk]
    same_color = [
        photo for photo in photos
        if color and photo.variant and photo.variant.attributes.get(PHOTO_OPTION) == color
    ]
    best = next(iter(own + same_color + photos), None)
    return best.image.public_id if best else ""
