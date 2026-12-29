import logging
from dataclasses import asdict
from decimal import Decimal

from django.conf import settings
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import OpenApiParameter, OpenApiResponse, extend_schema
from rest_framework import status
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from cart.services import CART_TOKEN_HEADER
from cart.views import TOKEN_PARAM

from . import card_payments, stripe_api
from .models import Order
from .serializers import (
    CheckoutOrderSerializer,
    CheckoutPreviewSerializer,
    CheckoutSerializer,
    CustomerOrderSerializer,
    GuestOrderSerializer,
    OrderListSerializer,
    PaymentStateSerializer,
    TotalsSerializer,
)
from .services import CheckoutError, order_from_guest_token, place_order, preview_totals

logger = logging.getLogger(__name__)

# Which HTTP status each checkout refusal gets. 409 = "the world changed since you looked":
# the customer can fix it by reviewing the cart, which is different from bad input (400).
CHECKOUT_ERROR_STATUS = {
    "cart_not_found": status.HTTP_404_NOT_FOUND,
    "price_changed": status.HTTP_409_CONFLICT,
    "out_of_stock": status.HTTP_409_CONFLICT,
    "unavailable": status.HTTP_409_CONFLICT,
    "over_limit": status.HTTP_409_CONFLICT,
    "too_many_open_orders": status.HTTP_429_TOO_MANY_REQUESTS,
}


def checkout_error_response(error):
    # Money as "4580.00" strings like everywhere else (a raw Decimal would become a float in JSON)
    details = {k: f"{v:.2f}" if isinstance(v, Decimal) else v for k, v in error.details.items()}
    body = {"code": error.code, "detail": str(error), **details}
    return Response(body, status=CHECKOUT_ERROR_STATUS.get(error.code, status.HTTP_400_BAD_REQUEST))


def load_order(order):
    return Order.objects.prefetch_related("items").get(pk=order.pk)


class CheckoutView(APIView):
    """
    Place an order from a cart. Guests send X-Cart-Token; customers their JWT.

    201: order created. 200: this cart was already ordered (double click, retried
    request): the same order is returned, nothing new is created.
    Refusals: {"code": ..., "detail": ...} plus details, e.g. new totals for price_changed.
    """
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "checkout"

    @extend_schema(
        parameters=[TOKEN_PARAM],
        request=CheckoutSerializer,
        responses={
            201: CheckoutOrderSerializer,
            200: OpenApiResponse(CheckoutOrderSerializer, description="Already ordered: the existing order."),
            400: OpenApiResponse(description="Invalid input, or address_required / shipping_method_unavailable / cart_empty / cart_not_active / discount_* (code not usable)."),
            404: OpenApiResponse(description="cart_not_found"),
            409: OpenApiResponse(description="price_changed (with new totals), out_of_stock, unavailable, "
                                             "over_limit (+ max_quantity)"),
            429: OpenApiResponse(description="too_many_open_orders (+ limit): pending orders waiting for a call"),
        },
    )
    def post(self, request):
        serializer = CheckoutSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        try:
            order, created = place_order(
                cart_id=data["cart_id"],
                user=request.user,
                cart_token=request.headers.get(CART_TOKEN_HEADER),
                email=data["email"],
                phone=data["phone"],
                shipping_method_id=data["shipping_method"],
                shipping_address=data.get("shipping_address") or {},
                billing_address=data["billing_address"],
                expected_total=data["expected_total"],
                customer_note=data["customer_note"],
                discount_code=data["discount_code"],
                payment_method=data["payment_method"],
            )
        except CheckoutError as error:
            return checkout_error_response(error)

        return Response(CheckoutOrderSerializer(load_order(order)).data,
                        status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)


class CheckoutPreviewView(APIView):
    """
    What checkout would charge right now, with an optional discount code. Call it when the
    checkout page opens and whenever shipping method or code changes; send grand_total
    back as expected_total. Nothing is saved.
    Throttled harder than the cart: it answers "does this code exist?", so it must not
    become a way to try thousands of codes.
    """
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "checkout_preview"

    @extend_schema(
        parameters=[TOKEN_PARAM], request=CheckoutPreviewSerializer,
        responses={200: TotalsSerializer,
                   400: OpenApiResponse(description="{code, detail}: discount_not_found, discount_expired, "
                                                    "discount_min_order (+ min_order_amount), discount_used_up, ..."),
                   404: OpenApiResponse(description="cart_not_found"),
                   409: OpenApiResponse(description="unavailable")},
    )
    def post(self, request):
        serializer = CheckoutPreviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        try:
            totals, discount = preview_totals(
                cart_id=data["cart_id"], user=request.user,
                cart_token=request.headers.get(CART_TOKEN_HEADER),
                shipping_method_id=data["shipping_method"],
                discount_code=data["discount_code"], email=data["email"],
            )
        except CheckoutError as error:
            return checkout_error_response(error)
        return Response(TotalsSerializer({**asdict(totals), "discount_code": discount.code if discount else None}).data)


class MyOrderListView(ListAPIView):
    """The logged-in customer's orders, newest first."""
    permission_classes = [IsAuthenticated]
    serializer_class = OrderListSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related("items")


class MyOrderDetailView(RetrieveAPIView):
    """One of the customer's orders, by its number. Someone else's number is a 404."""
    permission_classes = [IsAuthenticated]
    serializer_class = CustomerOrderSerializer
    lookup_field = "order_number"

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related("items__variant__product")


ORDER_TOKEN_HEADER = "X-Order-Token"  # noqa: S105 - a header name, not a secret


class GuestOrderView(APIView):
    """
    A guest's order, from the signed link in their confirmation email.

    The frontend page reads the token from its own address and sends it here in the
    X-Order-Token header, never in this URL: server access logs (nginx, the host's)
    record every URL but not headers, and the token opens the order for as long as
    it exists.
    """
    authentication_classes = []          # a public link: an expired login must not break it
    permission_classes = [AllowAny]

    @extend_schema(
        parameters=[OpenApiParameter(ORDER_TOKEN_HEADER, location=OpenApiParameter.HEADER, required=True,
                                     description="The token from the order link in the confirmation email.")],
        responses={200: GuestOrderSerializer, 404: OpenApiResponse(description="Missing or invalid token.")},
    )
    def get(self, request):
        token = request.headers.get(ORDER_TOKEN_HEADER, "")
        order = order_from_guest_token(token) if token else None
        if order is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        response = Response(GuestOrderSerializer(order).data)
        # A name and a home address: no browser or proxy cache may keep a copy.
        response["Cache-Control"] = "no-store"
        return response


PAYMENT_SCHEMA = extend_schema(request=None, responses={
    200: PaymentStateSerializer,
    404: OpenApiResponse(description="No such order (or a bad guest token)."),
    503: OpenApiResponse(description="{code: payment_unavailable}: Stripe can't be reached, try again."),
})


def payment_response(order):
    try:
        order, client_secret = card_payments.payment_state(order)
    except stripe_api.StripeUnavailable:
        logger.exception("Payment of %s: Stripe unavailable.", order.order_number)
        return Response({"code": "payment_unavailable", "detail": "Card payments are unavailable right now."},
                        status=status.HTTP_503_SERVICE_UNAVAILABLE)
    response = Response(PaymentStateSerializer({
        "status": order.status, "payment_status": order.payment_status,
        "reserved_until": order.reserved_until, "client_secret": client_secret,
    }).data)
    response["Cache-Control"] = "no-store"
    return response


class MyOrderPaymentView(APIView):
    """
    Pay one of the customer's orders by card. Call it to start or continue paying, and again
    after Stripe.js finishes: it asks Stripe, so the answer never depends on what a browser
    claims or on the webhook having arrived. POST, because it can change the order.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "payment"

    @PAYMENT_SCHEMA
    def post(self, request, order_number):
        return payment_response(get_object_or_404(Order, user=request.user, order_number=order_number))


class GuestOrderPaymentView(APIView):
    """The same for a guest's order; the signed token comes in the X-Order-Token header."""
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "payment"

    @extend_schema(parameters=[OpenApiParameter(ORDER_TOKEN_HEADER, str, OpenApiParameter.HEADER, required=True)])
    @PAYMENT_SCHEMA
    def post(self, request):
        order = order_from_guest_token(request.headers.get(ORDER_TOKEN_HEADER, ""))
        if order is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        return payment_response(order)


class StripeWebhookView(APIView):
    """
    Stripe tells us about payments here, also when the customer closed the page before we could
    ask. Public, but only a request signed with STRIPE_WEBHOOK_SECRET is believed. Any answer
    but 2xx makes Stripe send it again later, so an error on our side loses nothing.
    """
    authentication_classes = []
    permission_classes = [AllowAny]

    @extend_schema(exclude=True)
    def post(self, request):
        if not settings.STRIPE_WEBHOOK_SECRET:
            return Response(status=status.HTTP_503_SERVICE_UNAVAILABLE)
        try:
            # The body exactly as sent: the signature is over its bytes.
            event_type, intent = stripe_api.read_event(request.body, request.headers.get("Stripe-Signature", ""))
        except stripe_api.BadSignature:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        if event_type == "payment_intent.succeeded":
            card_payments.settle(intent)
        return Response(status=status.HTTP_200_OK)
