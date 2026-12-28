"""
Cart changes that race each other. Real threads and real commits, so PostgreSQL only
(SQLite ignores row locks).

Two "add to cart" clicks arriving at the same moment for the same cart and variant:
without the cart lock, both would see "not in the cart yet" and both try to insert a row.
The second insert breaks the one-row-per-variant constraint and the customer gets a 500.
With the lock, the second request waits, then finds the first one's row and adds to it.

A merge after login while checkout orders the account's cart: the merge must check the
cart again once it has the lock, and not write into a cart that was just ordered.
The same goes for the replacement cart it then picks, which another checkout may be ordering.
"""
import threading
import time
from decimal import Decimal

import pytest
from django.db import connection, transaction

from accounts.models import User
from cart.models import Cart, CartItem, new_cart_token
from cart.services import add_item, merge_guest_cart
from catalog.models import Product
from catalog.services import create_product

pytestmark = pytest.mark.django_db(transaction=True)


def test_simultaneous_adds_to_same_cart_add_up():
    variant = create_product(
        name="Majica", slug="majica", status=Product.Status.ACTIVE,
        variants=[{"sku": "MAJ-M", "price": Decimal("1990.00"), "stock": 50}],
    ).variants.get()
    cart = Cart.objects.create(token=new_cart_token())

    workers = 8
    barrier = threading.Barrier(workers)
    errors = []

    def click():
        try:
            barrier.wait(timeout=10)
            add_item(cart, variant.pk, 1)
        except Exception as exc:
            errors.append(exc)
        finally:
            connection.close()

    threads = [threading.Thread(target=click) for _ in range(workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)

    assert errors == []
    item = CartItem.objects.get(cart=cart)
    assert item.quantity == workers


def test_merge_that_waited_for_a_checkout_keeps_the_guest_items():
    """
    The customer's cart is being ordered in one tab while they log in in another. The merge
    finds the account's cart active, then waits for its lock while checkout converts it.
    The guest items must land in a new active cart, not in the cart that was just ordered.
    """
    customer = User.objects.create_user(email="kupac@example.com", password="test-password-123")
    variant = create_product(
        name="Majica", slug="majica", status=Product.Status.ACTIVE,
        variants=[{"sku": "MAJ-M", "price": Decimal("1990.00"), "stock": 50}],
    ).variants.get()
    ordered = Cart.objects.create(user=customer)
    guest_cart = Cart.objects.create(token=new_cart_token())
    CartItem.objects.create(cart=guest_cart, variant=variant, quantity=2, price_at_add=variant.price)

    locked = threading.Event()
    errors = []

    def checkout():
        # Stands in for place_order: lock the cart, mark it ordered, commit a moment later.
        try:
            with transaction.atomic():
                cart = Cart.objects.select_for_update().get(pk=ordered.pk)
                locked.set()
                time.sleep(0.5)                 # the merge is now waiting for this lock
                cart.status = Cart.Status.CONVERTED
                cart.save(update_fields=["status"])
        except Exception as exc:
            errors.append(exc)
        finally:
            connection.close()

    def merge():
        try:
            locked.wait(timeout=10)
            merge_guest_cart(guest_cart, customer)
        except Exception as exc:
            errors.append(exc)
        finally:
            connection.close()

    threads = [threading.Thread(target=checkout), threading.Thread(target=merge)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)

    assert errors == []
    assert not ordered.items.exists()                       # nothing slipped into the ordered cart
    active = Cart.objects.get(user=customer, status=Cart.Status.ACTIVE)
    assert active.items.get(variant=variant).quantity == 2
    assert Cart.objects.get(pk=guest_cart.pk).status == Cart.Status.CONVERTED


def test_merge_locks_the_replacement_cart_too(monkeypatch):
    """
    Two checkouts during one merge. The first orders the account's cart while the merge
    waits for it; by then another tab has started a new cart, and a second checkout is
    ordering that one. The merge must lock and check the replacement as well, and put the
    guest items in a cart that is still active.
    """
    customer = User.objects.create_user(email="kupac@example.com", password="test-password-123")
    variant = create_product(
        name="Majica", slug="majica", status=Product.Status.ACTIVE,
        variants=[{"sku": "MAJ-M", "price": Decimal("1990.00"), "stock": 50}],
    ).variants.get()
    ordered = Cart.objects.create(user=customer)
    guest_cart = Cart.objects.create(token=new_cart_token())
    CartItem.objects.create(cart=guest_cart, variant=variant, quantity=2, price_at_add=variant.price)

    first_locked = threading.Event()
    first_done = threading.Event()
    second_locked = threading.Event()
    replacement = {}
    errors = []

    # The merge's second get_or_create is its fallback after finding the first cart ordered.
    # Hold it until the second checkout has the replacement locked, so the timing is fixed.
    real_get_or_create = Cart.objects.get_or_create
    calls = []

    def get_or_create(**kwargs):
        calls.append(kwargs)
        if len(calls) == 2:
            second_locked.wait(timeout=10)
        return real_get_or_create(**kwargs)

    monkeypatch.setattr(Cart.objects, "get_or_create", get_or_create)

    def first_checkout():
        # Orders the account's cart; the customer's other tab then starts a new one.
        try:
            with transaction.atomic():
                cart = Cart.objects.select_for_update().get(pk=ordered.pk)
                first_locked.set()
                time.sleep(0.5)                 # the merge is now waiting for this lock
                cart.status = Cart.Status.CONVERTED
                cart.save(update_fields=["status"])
                replacement["cart"] = Cart.objects.create(user=customer)
        except Exception as exc:
            errors.append(exc)
        finally:
            first_done.set()
            connection.close()

    def second_checkout():
        # Orders the replacement while the merge is about to write into it.
        try:
            first_done.wait(timeout=10)
            with transaction.atomic():
                cart = Cart.objects.select_for_update().get(pk=replacement["cart"].pk)
                second_locked.set()
                time.sleep(0.5)
                cart.status = Cart.Status.CONVERTED
                cart.save(update_fields=["status"])
        except Exception as exc:
            errors.append(exc)
        finally:
            second_locked.set()
            connection.close()

    def merge():
        try:
            first_locked.wait(timeout=10)
            merge_guest_cart(guest_cart, customer)
        except Exception as exc:
            errors.append(exc)
        finally:
            connection.close()

    threads = [threading.Thread(target=f) for f in (first_checkout, second_checkout, merge)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)

    assert errors == []
    assert not ordered.items.exists()
    assert not replacement["cart"].items.exists()           # nothing in the second ordered cart either
    active = Cart.objects.get(user=customer, status=Cart.Status.ACTIVE)
    assert active.items.get(variant=variant).quantity == 2  # exactly once, in a cart still active
    assert Cart.objects.get(pk=guest_cart.pk).status == Cart.Status.CONVERTED
