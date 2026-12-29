from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import serializers, status
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.models import Product
from catalog.queries import listed_products
from catalog.serializers import ProductListSerializer

from .services import MAX_FAVORITES, TooManyFavorites, add_favorite, favorite_products, remove_favorite


class FavoriteListView(ListAPIView):
    """The customer's favorites, last saved first. All of them: there are at most 100."""
    permission_classes = [IsAuthenticated]
    serializer_class = ProductListSerializer
    pagination_class = None

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):  # API docs generation, no real user
            return Product.objects.none()
        return favorite_products(self.request.user)


class FavoriteIdsView(APIView):
    """Only the ids: every page needs them, to fill the hearts and count them in the header."""
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=serializers.ListSerializer(child=serializers.UUIDField()))
    def get(self, request):
        return Response(list(favorite_products(request.user).values_list("pk", flat=True)))


class FavoriteView(APIView):
    """
    Save or remove one product. PUT and DELETE, not a "toggle": sent twice (a double click,
    a retry after a lost answer), each still ends where the customer wanted.
    """
    permission_classes = [IsAuthenticated]

    @extend_schema(request=None, responses={204: None})
    def put(self, request, product_id):
        product = get_object_or_404(listed_products(), pk=product_id)
        try:
            add_favorite(request.user, product)
        except TooManyFavorites:
            return Response({"code": "too_many_favorites", "detail": f"At most {MAX_FAVORITES} favorites.",
                             "limit": MAX_FAVORITES}, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @extend_schema(responses={204: None})
    def delete(self, request, product_id):
        remove_favorite(request.user, product_id)
        return Response(status=status.HTTP_204_NO_CONTENT)
