import django_filters
from django.db.models import Count, Q
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response

from core.permissions import StrictModelPermissions, require_perm

from .models import Review
from .services import ReviewError, moderate
from .staff_serializers import ModerateSerializer, ReviewSummarySerializer, StaffReviewSerializer

MODERATE = [IsAdminUser, require_perm("reviews.moderate_reviews")]


class StaffReviewFilter(django_filters.FilterSet):
    """?status=pending  ?search=slušalice (product, customer's name or email, or the text)"""
    status = django_filters.ChoiceFilter(choices=Review.Status.choices)
    search = django_filters.CharFilter(method="filter_search")

    class Meta:
        model = Review
        fields = []

    def filter_search(self, queryset, name, value):
        # Every word has to be somewhere, so "Jovana Petrović" finds her by both names.
        for word in value.split():
            queryset = queryset.filter(
                Q(product__name__unaccent__icontains=word) | Q(text__unaccent__icontains=word)
                | Q(user__first_name__unaccent__icontains=word) | Q(user__last_name__unaccent__icontains=word)
                | Q(user__email__icontains=word)
            )
        return queryset


MODERATION_SCHEMA = extend_schema(request=ModerateSerializer, responses={
    200: StaffReviewSerializer,
    409: OpenApiResponse(description="{code, detail}: review_changed, the customer changed it meanwhile"),
})


class StaffReviewViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """
    Reviews in the dashboard: read, approve, reject. Staff can't change a customer's words.
    A decision can be reversed: an approved review can still be rejected, and the other way round.
    """
    permission_classes = [IsAdminUser, StrictModelPermissions]
    serializer_class = StaffReviewSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = StaffReviewFilter
    queryset = Review.objects.select_related("product", "user", "moderated_by").order_by("-submitted_at", "pk")

    @extend_schema(responses=ReviewSummarySerializer)
    @action(detail=False, methods=["get"], filterset_class=None, pagination_class=None)
    def summary(self, request):
        """How many are waiting, approved and rejected: the tab counts and the home page's number."""
        return Response(Review.objects.aggregate(
            **{value: Count("pk", filter=Q(status=value)) for value in Review.Status.values}))

    def _moderate(self, request, new_status):
        review = self.get_object()
        serializer = ModerateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            moderate(review.pk, new_status, by=request.user, submitted_at=serializer.validated_data["submitted_at"])
        except ReviewError as error:
            return Response({"code": error.code, "detail": error.detail}, status=status.HTTP_409_CONFLICT)
        return Response(StaffReviewSerializer(self.get_queryset().get(pk=review.pk)).data)

    @MODERATION_SCHEMA
    @action(detail=True, methods=["post"], permission_classes=MODERATE)
    def approve(self, request, pk=None):
        """Show it in the shop."""
        return self._moderate(request, Review.Status.APPROVED)

    @MODERATION_SCHEMA
    @action(detail=True, methods=["post"], permission_classes=MODERATE)
    def reject(self, request, pk=None):
        """Keep it out of the shop. The customer sees that, and can change it and send it again."""
        return self._moderate(request, Review.Status.REJECTED)
