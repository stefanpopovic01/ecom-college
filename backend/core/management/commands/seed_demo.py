"""
Fill the shop with invented customers, orders, reviews and discount codes, so the panel has something to show.

    python manage.py seed_demo              # the last 90 days; refuses if there is already any order
    python manage.py seed_demo --reset      # delete the demo data and make it again, up to today (DEBUG only)
    python manage.py seed_demo --days 30    # a shorter history

Run it after seed_catalog. The home page counts "today" and "the last 30 days", so demo
orders go stale: run it with --reset shortly before showing the panel to someone.

Every order goes through the real checkout and the real staff actions, with the clock set
to the moment it "happened". So totals, stock, payments and histories follow the same rules
as real ones. No emails are sent.

About a third of the orders are paid by card. Stripe never hears of them: they carry no
Stripe payment id, so refunding one in the panel only changes it here.

Demo people all have an @example.com address (nobody can own one), and that's also how
--reset finds what to delete: real orders and accounts are never touched. Stock ends up
where it started: what the demo sells arrives first as a delivery.
"""
import random
import secrets
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, time, timedelta
from itertools import count
from unittest import mock

from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models import Q, Sum
from django.test.utils import override_settings
from django.utils import timezone

from accounts.models import Address, User
from cart.models import Cart, new_cart_token
from cart.services import add_item
from catalog.inventory import receive_stock, release_stock
from catalog.models import Inventory, Product, ProductVariant, StockMovement
from discounts.models import DiscountCode
from orders import card_payments
from orders import services as orders
from orders.models import Order, Payment
from orders.stripe_api import Intent, minor_units
from reviews import services as reviews
from reviews.models import Review
from shipping.models import ShippingMethod

from ._demo_reviews import ANY, BY_CATEGORY, REJECTED

DOMAIN = "@example.com"
DELIVERY_NOTE = "Prijem robe (demo podaci)"
OPENING_NOTE = "Početno stanje"      # catalog.services.add_variant writes this
CUSTOMERS = 90
# Card payments on, whatever .env has, with a key Stripe would refuse: nothing here may reach it.
CARDS_ON = {"STRIPE_SECRET_KEY": "sk_test_demo_data"}

MEN = ["Marko", "Nikola", "Ognjen", "Luka", "Miloš", "Aleksandar", "Filip", "Nemanja", "Vuk", "Dušan", "Petar",
       "Ivan", "Uroš", "Lazar", "Đorđe"]
WOMEN = ["Jovana", "Ana", "Milica", "Teodora", "Katarina", "Marija", "Sara", "Tamara", "Ivana", "Nevena", "Anđela",
         "Maja", "Dragana", "Tijana", "Jelena"]
LAST_NAMES = ["Jovanović", "Petrović", "Nikolić", "Marković", "Đorđević", "Stojanović", "Ilić", "Stanković",
              "Pavlović", "Milošević", "Popović", "Kovačević", "Živković", "Tomić", "Lukić", "Ristić", "Savić",
              "Simić", "Vasić", "Kostić"]
CITIES = [("Beograd", "11000"), ("Beograd", "11070"), ("Beograd", "11030"), ("Novi Sad", "21000"), ("Niš", "18000"),
          ("Kragujevac", "34000"), ("Subotica", "24000"), ("Čačak", "32000"), ("Zrenjanin", "23000"),
          ("Pančevo", "26000"), ("Kraljevo", "36000"), ("Užice", "31000")]
STREETS = ["Cara Dušana", "Vojvode Stepe", "Bulevar oslobođenja", "Nemanjina", "Kralja Petra", "Svetog Save",
           "Karađorđeva", "Njegoševa", "Vuka Karadžića", "Hajduk Veljkova", "Partizanska", "Zmaj Jovina"]
CUSTOMER_NOTES = ["Molim vas da me kurir pozove pre dolaska.", "Interfon ne radi, pozovite telefonom.",
                  "Isporuka posle 16h ako je moguće.", "Poklon je, molim bez cene u paketu.",
                  "Ostavite kod komšije u prizemlju ako nisam tu."]
STAFF_NOTES = ["Kupac potvrdio porudžbinu telefonom.", "Kupac se ne javlja, pokušati ponovo popodne.",
               "Kupac moli da paket stigne do petka.", "Proverena kutija pre pakovanja, sve u redu."]
CANCEL_REASONS = ["Kupac je odustao.", "Kupac se ne javlja na telefon.", "Dupla porudžbina.",
                  "Kupac je izabrao drugi model."]

# (email name, first name, last name, group)
STAFF = [("jelena.markovic.tim", "Jelena", "Marković", "Administrator"),
         ("ivana.savic.tim", "Ivana", "Savić", "Podrška"),
         ("milan.tomic.tim", "Milan", "Tomić", "Magacin"),
         ("petar.lukic.tim", "Petar", "Lukić", "Katalog")]


def discount_codes(start, now):
    """The demo codes: valid ones, one that has ended and one switched off."""
    day = timedelta(days=1)
    return [
        {"code": "DOBRODOSLI10", "description": "Prva kupovina", "type": "percentage", "value": 10,
         "usage_limit_per_email": 1},
        {"code": "STUDENT1000", "description": "Popust za studente", "type": "fixed_amount", "value": 1000,
         "min_order_amount": 10000},
        {"code": "BESPLATNADOSTAVA", "description": "Za manje porudžbine", "type": "free_shipping", "value": 0},
        {"code": "PRAZNICI15", "description": "Praznična akcija, Instagram", "type": "percentage", "value": 15,
         "starts_at": now - 14 * day, "ends_at": now + 14 * day, "usage_limit": 200, "usage_limit_per_email": 2},
        {"code": "VIKEND20", "description": "Vikend akcija", "type": "percentage", "value": 20,
         "starts_at": start, "ends_at": start + (now - start) / 3, "usage_limit": 50},
        {"code": "PARTNER5", "description": "Saradnja sa partnerima, završena", "type": "percentage", "value": 5,
         "is_active": False},
    ]


CODES = ["DOBRODOSLI10", "STUDENT1000", "BESPLATNADOSTAVA", "PRAZNICI15", "VIKEND20", "PARTNER5"]


@dataclass
class Person:
    first_name: str
    last_name: str
    email: str
    phone: str
    address: dict
    user: User | None = None      # set once they "register"; until then they order as a guest


@dataclass
class PlannedOrder:
    person: Person
    lines: list                   # [(variant, quantity)]
    pickup: bool
    code: str
    note: str
    by_card: bool = False
    abandoned: bool = False       # chose the card and never paid
    steps: list = field(default_factory=list)   # [(moment, function(order))], after checkout
    restocked_at: datetime | None = None        # when a cancelled or returned order goes back on the shelf
    order: Order | None = None


def clock_at(moment):
    """
    Inside this block timezone.now() starts at `moment`, so everything saved gets that date.
    It moves on by a millisecond per call: histories are sorted by time, and "reserved" then
    "sold" saved at the very same moment could show up the wrong way round.
    """
    ticks = count()
    return mock.patch.object(timezone, "now", lambda: moment + timedelta(milliseconds=next(ticks)))


class Command(BaseCommand):
    help = "Fill the shop with invented customers, orders, reviews and discount codes."

    def add_arguments(self, parser):
        parser.add_argument("--days", type=int, default=90, help="How many days of history to make (default 90).")
        parser.add_argument("--reset", action="store_true",
                            help="Delete the existing demo data first (refused when DEBUG is False).")

    def handle(self, *args, **options):
        if options["reset"] and not settings.DEBUG:
            raise CommandError("Refusing to delete demo data with DEBUG=False (production?).")
        if options["days"] < 1:
            raise CommandError("--days must be at least 1.")
        if not options["reset"] and Order.objects.exists():
            self.stdout.write(self.style.WARNING(
                "The shop already has orders, so nothing was added. Use --reset (development only) to redo the demo data."
            ))
            return
        if not Product.objects.filter(status=Product.Status.ACTIVE).exists():
            raise CommandError("The shop has no products. Run seed_catalog first.")

        self.random = random.Random(2026)  # noqa: S311 - demo data, not security. Fixed: the same people every time
        self.now = timezone.now()
        self.start = self.now - timedelta(days=options["days"])

        # All or nothing. What the shop does after the commit is skipped: the emails, and the
        # automatic refund of a cancelled card order, which would get today's date. The plan
        # below makes the refunds itself, at their own time.
        with (override_settings(**CARDS_ON), mock.patch.object(transaction, "on_commit", lambda *args, **kwargs: None),
              transaction.atomic()):
            if options["reset"]:
                self.reset()
            self.create_staff()
            self.create_codes()
            self.run(self.plan_orders(self.make_people()))
            self.write_reviews()

        demo = Order.objects.filter(email__iendswith=DOMAIN)
        self.stdout.write(self.style.SUCCESS(
            f"Added {demo.count()} orders, {User.objects.filter(email__iendswith=DOMAIN).count()} accounts, "
            f"{Review.objects.filter(user__email__iendswith=DOMAIN).count()} reviews and {len(CODES)} discount codes."
        ))

    # --- Deleting ---------------------------------------------------------------

    def reset(self):
        demo_orders = Order.objects.filter(email__iendswith=DOMAIN)
        movements = StockMovement.objects.filter(Q(order__in=demo_orders) | Q(note=DELIVERY_NOTE))
        # Usually zero per variant. Not if someone cancelled a demo order in the panel since.
        for row in movements.order_by().values("variant").annotate(change=Sum("quantity_change")):
            if row["change"]:
                inventory = Inventory.objects.select_for_update().get(variant=row["variant"])
                inventory.quantity -= row["change"]
                inventory.save(update_fields=["quantity", "updated_at"])
        # Unpaid card orders (someone trying the checkout) only hold their stock.
        for order in demo_orders.filter(status=Order.Status.AWAITING_PAYMENT):
            release_stock({item.variant_id: item.quantity for item in order.items.all()}, order=order)
        cart_ids = list(demo_orders.exclude(cart=None).values_list("cart", flat=True))
        movements.delete()
        demo_orders.delete()
        Cart.objects.filter(pk__in=cart_ids).delete()
        User.objects.filter(email__iendswith=DOMAIN).delete()               # their reviews go with them
        DiscountCode.objects.filter(code__in=CODES, usages=None).delete()   # one a real order used stays

    # --- People and codes ---------------------------------------------------------

    def create_staff(self):
        if Group.objects.filter(name__in={group for *_, group in STAFF}).count() < len(STAFF):
            call_command("setup_groups", stdout=self.stdout)
        # A random password nobody knows: these accounts are there to be seen, not to log in with.
        self.password = make_password(secrets.token_urlsafe(32))
        self.staff = {}
        for number, (name, first, last, group) in enumerate(STAFF):
            with clock_at(self.start - timedelta(days=30 - number)):
                user = User.objects.create(email=name + DOMAIN, first_name=first, last_name=last, is_staff=True,
                                           phone=f"+3816000009{number:02}", password=self.password,
                                           email_verified_at=timezone.now())
                user.groups.add(Group.objects.get(name=group))
            self.staff[group] = user

    def create_codes(self):
        for fields in discount_codes(self.start, self.now):
            with clock_at(fields.get("starts_at", self.start)):
                DiscountCode.objects.get_or_create(code=fields["code"], defaults=fields)

    def make_people(self):
        names = [(first, last) for first in MEN + WOMEN for last in LAST_NAMES]
        plain = str.maketrans({"č": "c", "ć": "c", "š": "s", "ž": "z", "đ": "dj"})
        people = []
        for number, (first, last) in enumerate(self.random.sample(names, CUSTOMERS)):
            city, postal_code = self.random.choice(CITIES)
            address = {"full_name": f"{first} {last}", "line2": "", "city": city, "postal_code": postal_code,
                       "line1": f"{self.random.choice(STREETS)} {self.random.randint(1, 120)}", "country": "RS"}
            people.append(Person(first, last, f"{first}.{last}".lower().translate(plain) + DOMAIN,
                                 f"+38160000{number:04}", address))
        return people

    def register(self, person):
        person.user = User.objects.create(
            email=person.email, first_name=person.first_name, last_name=person.last_name, phone=person.phone,
            password=self.password, email_verified_at=timezone.now(),
        )
        Address.objects.create(user=person.user, label="Kuća", phone=person.phone, is_default_shipping=True,
                               is_default_billing=True, **person.address)

    # --- Planning: who orders what, when, and what happens to it --------------------

    def plan_orders(self, people):
        """
        Everything that will happen, as [(moment, function)] in time order. Anything later than
        now is left out, so the newest orders are naturally still waiting to be confirmed,
        packed or delivered.
        """
        rnd = self.random
        delivery = ShippingMethod.objects.active().filter(requires_address=True).first()
        pickup = ShippingMethod.objects.active().filter(requires_address=False).first()
        if delivery is None or pickup is None:
            raise CommandError("The shop needs one delivery method and one pickup method. Run seed_catalog first.")
        self.methods = {True: pickup, False: delivery}

        # Only what can be sold and isn't nearly gone, so products marked as low or sold out stay that way.
        variants = list(ProductVariant.objects.filter(is_active=True, product__status=Product.Status.ACTIVE,
                                                      inventory__quantity__gte=4).order_by("sku"))
        if not variants:
            raise CommandError("No product has enough stock to sell.")
        popularity = [float(variant.price) ** -0.5 for variant in variants]   # cheaper things sell more often

        timeline = []
        # Two in three customers have an account; what they ordered before opening it was as guests.
        for person in people[: CUSTOMERS * 2 // 3]:
            moment = self.start + (self.now - self.start) * rnd.random()
            timeline.append((moment, lambda person=person: self.register(person)))

        self.arriving = Counter()
        first_day = timezone.localdate(self.start) + timedelta(days=1)
        days = (timezone.localdate(self.now) - first_day).days
        for number in range(days + 1):
            day = first_day + timedelta(days=number)
            growth = number / max(days, 1)
            for position in range(rnd.randint(1, 3) + round(growth * 3) + (day.weekday() >= 5)):
                minutes = rnd.triangular(7 * 60, 24 * 60 - 1, 20 * 60)       # mostly in the evening
                placed = datetime.combine(day, time(), timezone.get_default_timezone()) + timedelta(minutes=minutes)
                plan = self.plan_order(rnd.choice(people), variants, popularity)
                # One recent refund that Stripe "refused", so the panel has something to retry.
                refund_failed = number == days - 2 and position == 0
                plan.by_card = refund_failed or rnd.random() < 0.35
                self.plan_steps(plan, placed, refund_failed)
                if placed > self.now:
                    continue
                timeline.append((placed, lambda plan=plan: self.checkout(plan)))
                timeline += [(moment, lambda plan=plan, step=step: step(plan.order))
                             for moment, step in plan.steps if moment <= self.now]
                if plan.restocked_at is None or plan.restocked_at > self.now:
                    for variant, quantity in plan.lines:
                        self.arriving[variant] += quantity
        return sorted(timeline, key=lambda event: event[0])

    def plan_order(self, person, variants, popularity):
        rnd = self.random
        lines = {}
        for variant in rnd.choices(variants, popularity, k=rnd.choice([1, 1, 1, 2, 2, 3])):
            lines[variant] = 2 if variant.price < 5000 and rnd.random() < 0.2 else 1
        return PlannedOrder(
            person=person, lines=list(lines.items()), pickup=rnd.random() < 0.15,
            code=rnd.choice(CODES) if rnd.random() < 0.3 else "",
            note=rnd.choice(CUSTOMER_NOTES) if rnd.random() < 0.15 else "",
        )

    def plan_steps(self, plan, placed, refund_failed=False):
        """What staff do with the order after checkout, during working hours."""
        rnd = self.random
        support, warehouse, manager = (self.staff[name] for name in ("Podrška", "Magacin", "Administrator"))
        steps = plan.steps

        def after(moment, least, most):
            """A working moment between `least` and `most` hours later."""
            return self.working_hours(moment + timedelta(hours=rnd.uniform(least, most)))

        # A card that was never charged: the order expires by itself. Not in the last half hour,
        # where it would still be waiting.
        too_late = placed + timedelta(minutes=settings.CARD_PAYMENT_MINUTES + 1)
        if plan.by_card and not refund_failed and rnd.random() < 0.05 and too_late <= self.now:
            plan.abandoned = True
            plan.restocked_at = too_late
            steps.append((too_late, card_payments.expire))
            return

        moment = after(placed, 0.3, 4)
        ending = rnd.choices(["fine", "cancelled", "undelivered", "sent back"], [88, 5, 3, 4])[0]
        if refund_failed:
            ending = "cancelled"
        if ending == "cancelled":
            reason = rnd.choice(CANCEL_REASONS)
            steps.append((moment, lambda order: orders.cancel_order(order, by=support, reason=reason)))
            if plan.by_card and not refund_failed:
                steps.append((moment + timedelta(seconds=2), lambda order: orders.mark_refunded(order, by=support)))
            plan.restocked_at = moment
            return

        steps.append((moment, lambda order: orders.confirm_order(order, by=support)))
        if rnd.random() < 0.2:
            text = rnd.choice(STAFF_NOTES)
            steps.append((moment + timedelta(minutes=2), lambda order: orders.add_note(order, by=support, note=text)))

        moment = after(moment, 1, 20)
        receipt = f"PF-{rnd.randint(100000, 999999)}" if rnd.random() < 0.96 else ""   # sometimes forgotten
        steps.append((moment, lambda order: orders.pack_order(order, by=warehouse, fiscal_receipt_number=receipt)))

        if plan.pickup:
            moment = after(moment, 2, 48)
            steps.append((moment, lambda order: orders.deliver_order(order, by=warehouse)))
            if not plan.by_card:
                steps.append((moment + timedelta(minutes=1), lambda order: orders.mark_paid(order, by=manager)))
            return

        moment = after(moment, 1, 6)
        tracking = f"PE{rnd.randint(10**8, 10**9 - 1)}RS"
        steps.append((moment, lambda order: orders.ship_order(order, by=warehouse, tracking_number=tracking)))

        if ending == "undelivered":
            plan.restocked_at = after(moment, 100, 170)
            steps.append((plan.restocked_at,
                          lambda order: orders.return_order(order, by=warehouse, note="Kupac nije preuzeo paket.")))
            if plan.by_card:
                steps.append((after(plan.restocked_at, 1, 20), lambda order: orders.mark_refunded(order, by=manager)))
            return

        moment = after(moment, 20, 70)
        steps.append((moment, lambda order: orders.deliver_order(order, by=warehouse)))
        moment = after(moment, 72, 200)
        if not plan.by_card:                                                 # the courier pays out days later
            steps.append((moment, lambda order: orders.mark_paid(order, by=manager)))
        if ending == "sent back":
            plan.restocked_at = moment = after(moment, 10, 60)
            steps.append((moment, lambda order: orders.return_order(order, by=warehouse, note="Kupac je odustao od kupovine.")))
            steps.append((after(moment, 4, 30), lambda order: orders.mark_refunded(order, by=manager)))

    def working_hours(self, moment):
        """The moment itself, or the next morning if nobody is at work then (9–17h, not on Sunday)."""
        local = timezone.localtime(moment)
        if 9 <= local.hour < 17 and local.weekday() != 6:
            return moment
        if local.hour >= 9:
            local += timedelta(days=1)
        if local.weekday() == 6:
            local += timedelta(days=1)
        return local.replace(hour=9, minute=0) + timedelta(minutes=self.random.randint(0, 120))

    # --- Doing it -------------------------------------------------------------------

    def run(self, timeline):
        # The seeded stock has to be older than the first sale, or a variant's history reads backwards.
        before = self.start - timedelta(days=1)
        StockMovement.objects.filter(note=OPENING_NOTE, created_at__gt=before).update(created_at=before)
        with clock_at(self.start):
            for variant, quantity in self.arriving.items():
                receive_stock(variant, quantity, user=self.staff["Magacin"], note=DELIVERY_NOTE)
        for moment, action in timeline:
            with clock_at(moment):
                action()

    def checkout(self, plan):
        person, user = plan.person, plan.person.user
        cart = Cart.objects.create(user=user, token=None if user else new_cart_token())
        for variant, quantity in plan.lines:
            add_item(cart, variant.pk, quantity)

        method = self.methods[plan.pickup]
        who = {"cart_id": cart.pk, "user": user, "cart_token": cart.token, "shipping_method_id": method.pk,
               "email": person.email}
        code = plan.code
        try:
            totals, _ = orders.preview_totals(**who, discount_code=code)
        except orders.CheckoutError:       # expired, already used, order too small: they buy without it
            code = ""
            totals, _ = orders.preview_totals(**who)
        plan.order, _ = orders.place_order(
            **who, phone=person.phone, shipping_address=person.address, billing_address=person.address,
            expected_total=totals.grand_total, customer_note=plan.note, discount_code=code,
            payment_method=Order.PaymentMethod.CARD if plan.by_card else Order.PaymentMethod.COD,
        )
        if plan.by_card and not plan.abandoned:
            self.pay(plan.order)

    def pay(self, order):
        """What happens when Stripe says the card was charged, without Stripe."""
        payment = Payment.objects.filter(order=order)
        payment.update(provider_charge_id=f"demo_{order.pk}")            # settle finds the payment by it
        card_payments.settle(Intent(f"demo_{order.pk}", "succeeded", minor_units(order.grand_total), "rsd"))
        payment.update(provider_charge_id="")
        order.refresh_from_db()

    # --- Reviews --------------------------------------------------------------------

    def write_reviews(self):
        """
        Most customers with an account review what they received, days after delivery. Support
        reads them within a day or two, so the newest ones are still waiting.
        """
        rnd = self.random
        rejected = iter(REJECTED)
        used = {}                      # product -> texts it already has, so they repeat only when they run out
        written = set()
        delivered = (Order.objects.filter(email__iendswith=DOMAIN, status=Order.Status.DELIVERED)
                     .order_by("created_at").prefetch_related("items__variant__product__category__parent", "events"))
        users = {user.email: user for user in User.objects.filter(email__iendswith=DOMAIN, is_staff=False)}

        plans = []
        for order in delivered:
            user = users.get(order.email)
            if user is None:
                continue
            arrived = next(event.created_at for event in order.events.all() if event.to_value == Order.Status.DELIVERED)
            for product in dict.fromkeys(item.variant.product for item in order.items.all()):
                moment = max(arrived, user.created_at) + timedelta(hours=rnd.uniform(12, 150))
                if (user, product) not in written and moment <= self.now and rnd.random() < 0.8:
                    written.add((user, product))
                    plans.append((moment, user, product))

        for number, (moment, user, product) in enumerate(sorted(plans, key=lambda plan: plan[0]), start=1):
            status = Review.Status.APPROVED
            rating, text = self.review_text(product, used.setdefault(product.pk, set()))
            if number % 25 == 0 and (refused := next(rejected, None)):
                status, (rating, text) = Review.Status.REJECTED, refused
            with clock_at(moment):
                review = reviews.submit_review(user, product, rating, text)
            decided = self.working_hours(moment + timedelta(hours=rnd.uniform(3, 40)))
            if decided <= self.now:
                with clock_at(decided):
                    reviews.moderate(review.pk, status, by=self.staff["Podrška"], submitted_at=review.submitted_at)

    def review_text(self, product, used):
        """Mostly happy customers; half of the happiest say something about this kind of product."""
        rnd = self.random
        category = product.category
        slugs = [c.slug for c in (category, category and category.parent) if c]
        fitting = next((BY_CATEGORY[slug] for slug in slugs if slug in BY_CATEGORY), [])
        rating = rnd.choices([5, 4, 3, 2, 1], [58, 27, 9, 4, 2])[0]
        unused = [text for text in ANY[rating] if text not in used]
        if rating == 5 and rnd.random() < 0.5:
            unused = [text for text in fitting if text not in used] or unused
        text = rnd.choice(unused or ANY[rating])
        used.add(text)
        return rating, text
