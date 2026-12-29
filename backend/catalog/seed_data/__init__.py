"""
The starter catalog that `manage.py seed_catalog` loads: a tech and gadget shop.

Plain data, no logic, so another shop gets its own catalog by replacing this folder: categories
and collections are here, products in one file per department, photos in photos/.
Attribute keys are written as the shop shows them ("Boja", "Memorija"), so the
storefront can print them as labels without knowing the niche. Use the same key for the
same thing everywhere ("Ekran", never "Displej"): filters will rely on it.

color_photos says which photo shows which color ({"Crna": 2} = the second photo), so the
product page can show the chosen color. Leave out a color that has no photo of its own.

The products are real models, for a college project; prices and stock are made up.

Every photo is a 1200 px square with the product alone in the middle of a pure white
background, and every product takes up about the same share of the square, so no card in the
shop looks bigger or greyer than the next. Prepare new photos the same way. A changed photo
needs a new file name: Cloudinary keeps the first file it got under a name.

The photos come from three places:

  - Amazon Berkeley Objects, product photos that Amazon published under CC BY 4.0.
  - Wikimedia Commons, under free licenses that mostly require naming the author, the license
    and the source. Their backgrounds were removed, which the credits must mention.
  - DummyJSON, a demo catalog for practice projects. It doesn't say who made the photos, so
    they are fine for this college project but must not end up in a real shop.

photo_credits.json has the author, license and source of each photo. Show those credits in the
shop before it goes online.
"""
from . import accessories, audio, gaming, laptops, phones, tablets, watches
from .helpers import photo

# (name, slug) -> subcategories. A top-level category with no children is a leaf.
CATEGORIES = {
    ("Mobilni telefoni", "mobilni-telefoni"): [],
    ("Laptopovi", "laptopovi"): [],
    ("Tableti", "tableti"): [],
    ("Audio", "audio"): [
        ("Slušalice", "slusalice"),
        ("Zvučnici", "zvucnici"),
    ],
    ("Gejming", "gejming"): [
        ("Konzole", "konzole"),
        ("Džojstici i dodaci", "dzojstici-i-dodaci"),
        ("Gejming oprema za računar", "gejming-oprema"),
    ],
    ("Pametni satovi", "pametni-satovi"): [],
    ("Dodatna oprema", "dodatna-oprema"): [
        ("Miševi i tastature", "misevi-i-tastature"),
        ("Punjači i baterije", "punjaci-i-baterije"),
        ("Memorija i povezivanje", "memorija-i-povezivanje"),
        ("Torbe, maske i stalci", "torbe-i-stalci"),
        ("Kamere i mikrofoni", "kamere-i-mikrofoni"),
    ],
}

# slug -> collection; products are listed in display order. show_on_home makes it a homepage row.
COLLECTIONS = {
    "najprodavanije": dict(
        name="Najprodavanije",
        description="Uređaji koje kupci najčešće biraju.",
        show_on_home=True,
        products=[
            "apple-iphone-13-pro", "sony-playstation-5", "apple-airpods-max", "apple-macbook-pro-14-m1-pro",
            "google-pixel-8", "sony-dualsense", "bose-soundlink-micro", "xiaomi-mi-smart-band-4",
        ],
    ),
    "za-studente": dict(
        name="Za studente",
        description="Sve za predavanja, učenje i pauzu između ispita.",
        show_on_home=True,
        products=[
            "lenovo-yoga-920", "apple-ipad-mini-2021", "logitech-mx-master-3s", "solimo-ranac-za-laptop",
            "amazon-kindle-paperwhite", "bose-quietcomfort-25", "google-pixel-6", "eono-usb-memorija",
        ],
    ),
}

# Pictures for the homepage category tiles, by category slug. Mostly photos no product uses,
# so the tiles don't repeat the product cards. Subcategories have none.
CATEGORY_IMAGES = {
    "mobilni-telefoni": photo("apple-iphone-13-pro-1"),
    "laptopovi": photo("tile-laptopovi-1"),
    "tableti": photo("tile-tableti-1"),
    "audio": photo("tile-audio-1"),
    "gejming": photo("tile-gejming-1"),
    "pametni-satovi": photo("tile-pametni-satovi-1"),
    "dodatna-oprema": photo("tile-dodatna-oprema-1"),
}

PRODUCTS = [
    *phones.PRODUCTS,
    *laptops.PRODUCTS,
    *tablets.PRODUCTS,
    *audio.PRODUCTS,
    *gaming.PRODUCTS,
    *watches.PRODUCTS,
    *accessories.PRODUCTS,
]
