"""The products the shop shows in its lists, with what a product card needs. Shared by the catalog and favorites."""
from django.db.models import Avg, Count, F, Max, Min, OuterRef, Prefetch, Q, Subquery, Sum
from django.db.models.functions import Coalesce

from .models import Product, ProductImage, ProductVariant


def with_rating(products):
    """
    Adds rating_average (None without reviews) and rating_count, from approved reviews only.
    Subqueries, not joins: a join would repeat the product once per review and multiply
    every other sum in the query, like the stock.
    """
    rated = (Product.objects.filter(pk=OuterRef("pk"), reviews__status="approved")
             .order_by().values("pk").annotate(average=Avg("reviews__rating"), number=Count("reviews")))
    return products.annotate(
        rating_average=Subquery(rated.values("average")),
        rating_count=Coalesce(Subquery(rated.values("number")), 0),
    )


def listed_products():
    """Active products with something to sell: prices, stock and the first photo, in one query plus one."""
    active_variants = Q(variants__is_active=True)
    # The card shows the lowest price, so the old price must come from that same variant.
    # If several share the lowest price, one that is on sale goes first.
    cheapest_variant = ProductVariant.objects.filter(product=OuterRef("pk"), is_active=True).order_by(
        "price", F("compare_at_price").desc(nulls_last=True)
    )

    return (
        with_rating(Product.objects.filter(status=Product.Status.ACTIVE))
        .select_related("category")
        .annotate(
            min_price=Min("variants__price", filter=active_variants),
            max_price=Max("variants__price", filter=active_variants),
            compare_at_price=Subquery(cheapest_variant.values("compare_at_price")[:1]),
            available_stock=Sum(
                F("variants__inventory__quantity") - F("variants__inventory__reserved_quantity"),
                filter=active_variants,
            ),
        )
        .filter(min_price__isnull=False)
        .prefetch_related(
            Prefetch(
                "images",
                queryset=ProductImage.objects.order_by("sort_order", "created_at")[:1],
                to_attr="primary_images",
            )
        )
    )
