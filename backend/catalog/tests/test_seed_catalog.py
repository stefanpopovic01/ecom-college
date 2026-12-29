"""
manage.py seed_catalog: fills an empty shop once, never touches a shop that has products,
and only deletes (--reset) with DEBUG on.

Cloudinary is never called: uploads are replaced by a fake that records the files.
"""
from io import StringIO

import cloudinary.uploader
import pytest
from django.core.management import CommandError, call_command
from rest_framework.test import APIClient

from catalog import seed_data
from catalog.models import Category, Collection, Product, ProductImage, ProductVariant
from shipping.models import ShippingMethod

pytestmark = pytest.mark.django_db

PHOTO_COUNT = sum(len(p["images"]) for p in seed_data.PRODUCTS)


@pytest.fixture(autouse=True)
def uploads(monkeypatch):
    """Fake upload: answers like Cloudinary would, with the folder and fixed public_id."""
    calls = []

    def fake_upload(file, *, folder, public_id, **options):
        calls.append({"file": file, "public_id": public_id, **options})
        return {"public_id": f"{folder}/{public_id}"}

    monkeypatch.setattr(cloudinary.uploader, "upload", fake_upload)
    return calls


def seed(*args):
    out = StringIO()
    call_command("seed_catalog", *args, stdout=out)
    return out.getvalue()


def test_seeds_an_empty_shop(uploads):
    seed()

    assert Product.objects.count() == len(seed_data.PRODUCTS)
    assert ProductImage.objects.count() == PHOTO_COUNT
    assert len(uploads) == PHOTO_COUNT + len(seed_data.CATEGORY_IMAGES)
    assert Collection.objects.count() == len(seed_data.COLLECTIONS)
    assert list(Collection.objects.filter(show_on_home=True).values_list("slug", flat=True)) == ["najprodavanije", "za-studente"]

    # The top-level categories have a picture for the homepage tiles; subcategories don't.
    with_image = {c.slug: c.image.public_id for c in Category.objects.all() if c.image}
    assert with_image == {
        "mobilni-telefoni": "products/seed-apple-iphone-13-pro-1",
        "laptopovi": "products/seed-tile-laptopovi-1",
        "tableti": "products/seed-tile-tableti-1",
        "audio": "products/seed-tile-audio-1",
        "gejming": "products/seed-tile-gejming-1",
        "pametni-satovi": "products/seed-tile-pametni-satovi-1",
        "dodatna-oprema": "products/seed-tile-dodatna-oprema-1",
    }
    assert ShippingMethod.objects.count() == 2

    buds = Product.objects.get(slug="apple-airpods-3")
    assert buds.category.slug == "slusalice"
    assert buds.category.parent.slug == "audio"
    assert [str(i.image) for i in buds.images.all()] == [
        "products/seed-apple-airpods-3-1", "products/seed-apple-airpods-3-2",
    ]

    kindle = Product.objects.get(slug="amazon-kindle-paperwhite")
    assert [v.attributes for v in kindle.variants.order_by("price")] == [{"Memorija": "8 GB"}, {"Memorija": "16 GB"}]

    # Stock goes in through the inventory service, so each variant starts with its history.
    variant = ProductVariant.objects.get(sku="KPW-16")
    assert variant.inventory.quantity == 12
    assert variant.stock_movements.count() == 1


def test_every_photo_has_its_credit():
    """Most licenses require it: author, license and a link to the source, for every photo."""
    photos = [photo for product in seed_data.PRODUCTS for photo in product["images"]]
    photos += seed_data.CATEGORY_IMAGES.values()

    for photo in photos:
        assert photo["author"] and photo["license"], photo["id"]
        assert photo["source"].startswith((
            "https://commons.wikimedia.org/wiki/File:",
            "https://amazon-berkeley-objects.s3.amazonaws.com/",
            "https://dummyjson.com/products/",
        )), photo["id"]
    # The id names the file on Cloudinary, so two product photos with one id would show the same
    # picture. A category tile may borrow a product's photo.
    product_photos = [photo["id"] for product in seed_data.PRODUCTS for photo in product["images"]]
    assert len(set(product_photos)) == len(product_photos)


def test_photo_files_match_the_catalog():
    """Every photo the catalog names is in the folder, and the folder holds nothing the catalog doesn't use."""
    photos = [photo for product in seed_data.PRODUCTS for photo in product["images"]]
    photos += seed_data.CATEGORY_IMAGES.values()
    folder = photos[0]["file"].parent

    assert {photo["file"].name for photo in photos} == {file.name for file in folder.iterdir()}


def test_photos_are_linked_to_their_color():
    seed()

    photos = Product.objects.get(slug="apple-iphone-15").images.order_by("sort_order")
    assert [photo.variant and photo.variant.attributes["Boja"] for photo in photos] == ["Roze", None, "Zelena", "Crna"]


def test_color_photos_name_real_colors_and_photos():
    for product in seed_data.PRODUCTS:
        color_photos = product.get("color_photos", {})
        colors = {variant["attributes"].get("Boja") for variant in product["variants"]}

        assert set(color_photos) <= colors, product["slug"]
        assert set(color_photos.values()) <= set(range(1, len(product["images"]) + 1)), product["slug"]
        assert len(set(color_photos.values())) == len(color_photos), product["slug"]


def test_uploads_reuse_the_same_file_on_every_run(uploads):
    """Fixed public_id + overwrite=False: a second seed doesn't fill Cloudinary with copies."""
    seed()

    photo = seed_data.PRODUCTS[0]["images"][0]
    first = next(call for call in uploads if call["public_id"] == f"seed-{photo['id']}")
    assert first["file"] == str(photo["file"])
    assert first["overwrite"] is False
    assert first["unique_filename"] is False


def test_draft_product_stays_out_of_the_shop():
    seed()

    # The total, not the results: the list is split into pages.
    assert APIClient().get("/api/products/").json()["count"] == len(seed_data.PRODUCTS) - 1
    assert APIClient().get("/api/products/samsung-galaxy-tab-s-10-5/").status_code == 404


def test_second_run_adds_nothing(uploads):
    seed()
    uploads.clear()

    out = seed()

    assert "already has products" in out
    assert Product.objects.count() == len(seed_data.PRODUCTS)
    assert uploads == []


def test_refuses_any_shop_that_has_products(uploads):
    """Not just a shop seeded before: one real product is enough to stop it."""
    Product.objects.create(name="Pravi proizvod", slug="pravi-proizvod")

    out = seed()

    assert "already has products" in out
    assert Product.objects.count() == 1
    assert Category.objects.count() == 0
    assert uploads == []


def test_failed_upload_adds_nothing(monkeypatch):
    def broken(*args, **kwargs):
        raise OSError("network down")

    monkeypatch.setattr(cloudinary.uploader, "upload", broken)

    with pytest.raises(CommandError, match="nothing was added"):
        seed()

    assert Product.objects.count() == 0
    assert Category.objects.count() == 0
    assert ShippingMethod.objects.count() == 0


def test_failed_upload_during_reset_keeps_the_old_catalog(settings, monkeypatch):
    """Photos upload before anything is deleted, so a network error can't leave an empty shop."""
    settings.DEBUG = True
    Product.objects.create(name="Stari proizvod", slug="stari-proizvod")

    def broken(*args, **kwargs):
        raise OSError("network down")

    monkeypatch.setattr(cloudinary.uploader, "upload", broken)

    with pytest.raises(CommandError):
        seed("--reset")

    assert Product.objects.filter(slug="stari-proizvod").exists()


def test_reset_refused_without_debug(settings):
    settings.DEBUG = False
    Product.objects.create(name="Pravi proizvod", slug="pravi-proizvod")

    with pytest.raises(CommandError, match="DEBUG=False"):
        seed("--reset")

    assert Product.objects.filter(slug="pravi-proizvod").exists()


def test_reset_replaces_the_catalog_in_development(settings):
    settings.DEBUG = True
    seed()
    Product.objects.create(name="Stari proizvod", slug="stari-proizvod")

    seed("--reset")

    assert not Product.objects.filter(slug="stari-proizvod").exists()
    assert Product.objects.count() == len(seed_data.PRODUCTS)
    assert ShippingMethod.objects.count() == 2  # kept, not duplicated
