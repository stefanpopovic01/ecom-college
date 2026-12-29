from django.shortcuts import get_object_or_404
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import status
from rest_framework.generics import ListAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from catalog.models import Product

from .models import Review
from .serializers import MyReviewSerializer, OwnReviewSerializer, PublicReviewSerializer, ReviewInputSerializer
from .services import ReviewError, can_review, own_review, submit_review


def product_on_sale(**lookup):
    return get_object_or_404(Product, status=Product.Status.ACTIVE, **lookup)


class ReviewPages(PageNumberPagination):
    page_size = 6


class ProductReviewListView(ListAPIView):
    """A product's approved reviews, newest first. Their average and count come with the product."""
    authentication_classes = []
    permission_classes = [AllowAny]
    serializer_class = PublicReviewSerializer
    pagination_class = ReviewPages

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):  # API docs generation, no real product
            return Review.objects.none()
        product = product_on_sale(slug=self.kwargs["slug"])
        return (product.reviews.filter(status=Review.Status.APPROVED)
                .select_related("user").order_by("-submitted_at", "pk"))


class MyReviewView(APIView):
    """The logged-in customer's review of one product: may they write one, and what they wrote."""
    permission_classes = [IsAuthenticated]
    throttle_scope = "reviews"

    def get_throttles(self):
        # Only writing is limited: every product page asks for the current one.
        return [ScopedRateThrottle()] if self.request.method == "PUT" else []

    @extend_schema(responses=MyReviewSerializer)
    def get(self, request, product_id):
        product = product_on_sale(pk=product_id)
        return Response(MyReviewSerializer({
            "can_review": can_review(request.user, product), "review": own_review(request.user, product),
        }).data)

    @extend_schema(request=ReviewInputSerializer, responses={
        200: OwnReviewSerializer, 403: OpenApiResponse(description="{code, detail}: not_bought"),
    })
    def put(self, request, product_id):
        """Write it or change it. It waits for staff again either way."""
        product = product_on_sale(pk=product_id)
        serializer = ReviewInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            review = submit_review(request.user, product, **serializer.validated_data)
        except ReviewError as error:
            return Response({"code": error.code, "detail": error.detail}, status=status.HTTP_403_FORBIDDEN)
        return Response(OwnReviewSerializer(review).data)

    @extend_schema(responses={204: None})
    def delete(self, request, product_id):
        Review.objects.filter(user=request.user, product=product_id).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
