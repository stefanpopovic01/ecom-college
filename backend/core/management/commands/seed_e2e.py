"""
`manage.py seed_e2e`: empty the browser tests' database and load what the tests expect.

The browser tests (e2e/ at the repository root) start Django with this command first, so
every run begins from the same data. Only a database whose name ends in "_e2e" is
accepted: the command deletes everything, and must never run on development or
production data by mistake.

No photos: the starter catalog (seed_catalog) uploads to Cloudinary, and tests never do.
"""
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.cache import cache
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import connection

from catalog.models import Category, Product
from catalog.services import create_product
from orders.models import Order, OrderItem
from shipping.models import ShippingMethod

# The browser tests log in with it. Public on purpose: these accounts exist only in the
# _e2e database, which nothing but the tests uses.
PASSWORD = "e2e-test-password"  # noqa: S105 (a test password, on purpose: see above)

# One staff member per role, so the tests can check what each one sees.
STAFF = {
    "e2e-admin@example.com": "Administrator",
    "e2e-katalog@example.com": "Katalog",
    "e2e-magacin@example.com": "Magacin",
    "e2e-podrska@example.com": "Podrška",
}

# A customer with an account, for what guests can't do.
CUSTOMER = "e2e-kupac@example.com"


class Command(BaseCommand):
    help = "Empty the browser tests' database (name ending in _e2e) and load their data."

    def handle(self, *args, **options):
        name = connection.settings_dict["NAME"]
        if not name.endswith("_e2e"):
            raise CommandError(f'Refusing to empty "{name}": seed_e2e only runs on a database named *_e2e.')

        call_command("flush", interactive=False, verbosity=0)
        # The throttles count in the cache: without this, the logins of the previous run
        # would still count against the limit (10 a minute) and the next run's would be refused.
        cache.clear()
        call_command("setup_groups", verbosity=0)

        User = get_user_model()
        for email, group in STAFF.items():
            user = User.objects.create_user(email=email, password=PASSWORD, is_staff=True,
                                            first_name="Test", last_name=group)
            user.groups.add(Group.objects.get(name=group))

        customer = User.objects.create_user(email=CUSTOMER, password=PASSWORD, first_name="Petra", last_name="Test")

        audio = Category.objects.create(name="Audio", slug="audio")
        headphones = create_product(
            name="Bežične slušalice", slug="bezicne-slusalice", category=audio, status=Product.Status.ACTIVE,
            description="Lagane slušalice za svaki dan.",
            variants=[{"sku": "E2E-SLUSALICE", "price": Decimal("1500.00"), "stock": 50,
                       "attributes": {"Boja": "Crna"}}],
        )
        create_product(
            name="Prenosni zvučnik", slug="prenosni-zvucnik", category=audio, status=Product.Status.ACTIVE,
            variants=[{"sku": "E2E-ZVUCNIK", "price": Decimal("2200.00"), "stock": 20,
                       "attributes": {"Boja": "Plava"}}],
        )

        # For the choices on the product page: blue isn't made with 128 GB, and red is sold out.
        phones = Category.objects.create(name="Mobilni telefoni", slug="mobilni-telefoni")
        create_product(
            name="Telefon Volt", slug="telefon-volt", category=phones, status=Product.Status.ACTIVE,
            attributes={"Težina": "180 g", "Ekran": "6,1\" OLED", "Brend": "Volt"},
            variants=[
                {"sku": f"E2E-TELEFON-{number}", "price": Decimal(price), "stock": stock,
                 "attributes": {"Boja": color, "Memorija": storage}}
                for number, (color, storage, price, stock) in enumerate([
                    ("Crna", "128 GB", "30000.00", 10),
                    ("Crna", "256 GB", "35000.00", 10),
                    ("Plava", "256 GB", "36000.00", 10),
                    ("Crvena", "128 GB", "30000.00", 0),
                ], start=1)
            ],
        )

        delivery = ShippingMethod.objects.create(name="Dostava na adresu", price=Decimal("350.00"),
                                                 requires_address=True, estimated_days_min=1, estimated_days_max=3)
        self.deliver_order(customer, headphones.variants.get(), delivery)

        self.stdout.write(self.style.SUCCESS(f"Loaded the browser tests' data into {name}."))

    def deliver_order(self, customer, variant, method):
        """An order the customer has already received, so they may review what was in it."""
        address = {"full_name": "Petra Test", "line1": "Test ulica 1", "line2": "", "city": "Beograd",
                   "postal_code": "11000", "country": "RS"}
        total = variant.price + method.price
        order = Order.objects.create(
            order_number="SR-E2E1", user=customer, email=customer.email, phone="+381601234567",
            status=Order.Status.DELIVERED, payment_status=Order.PaymentStatus.PAID, subtotal=variant.price,
            shipping_total=method.price, grand_total=total, tax_rate=20, tax_total=(total / 6).quantize(Decimal("0.01")),
            shipping_address=address, billing_address=address, shipping_method=method, shipping_method_name=method.name,
        )
        OrderItem.objects.create(order=order, variant=variant, product_name=variant.product.name, sku=variant.sku,
                                 variant_attributes=variant.attributes, unit_price=variant.price, quantity=1,
                                 line_total=variant.price)
