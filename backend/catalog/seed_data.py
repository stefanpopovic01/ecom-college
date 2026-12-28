"""
The starter catalog that `manage.py seed_catalog` loads: a tech and gadget shop.

Plain data, no logic, so another shop gets its own catalog by replacing this file.
Attribute keys are written as the shop shows them ("Boja", "Memorija"), so the
storefront can print them as labels without knowing the niche. Use the same key for the
same thing everywhere ("Ekran", never "Displej"): filters will rely on it.

The products are real models, for a college project; prices and stock are made up.

Every photo shows the product alone on white, like in a real tech shop. They come from two
places:

  - DummyJSON, a demo catalog for practice projects. It doesn't say who made the photos, so
    they are fine for this college project but must not end up in a real shop.
  - Wikimedia Commons, under free licenses that mostly require naming the author, the license
    and the source.

Each photo keeps its author, license and source. Show those credits in the shop before it
goes online.
"""
from decimal import Decimal
from urllib.parse import quote

# (name, slug) -> subcategories. A top-level category with no children is a leaf.
CATEGORIES = {
    ("Mobilni telefoni", "mobilni-telefoni"): [],
    ("Laptopovi", "laptopovi"): [],
    ("Tableti", "tableti"): [],
    ("Audio", "audio"): [
        ("Slušalice", "slusalice"),
        ("Zvučnici", "zvucnici"),
    ],
    ("Gejming", "gejming"): [],
    ("Pametni satovi", "pametni-satovi"): [],
    ("Dodatna oprema", "dodatna-oprema"): [],
}

# slug -> collection; products are listed in display order. show_on_home makes it a homepage row.
COLLECTIONS = {
    "najprodavanije": dict(
        name="Najprodavanije",
        description="Uređaji koje kupci najčešće biraju.",
        show_on_home=True,
        products=[
            "apple-iphone-13-pro", "apple-airpods-3", "apple-macbook-pro-14-m1-pro",
            "sony-dualsense", "samsung-galaxy-s10-plus",
        ],
    ),
    "za-studente": dict(
        name="Za studente",
        description="Sve za predavanja, učenje i pauzu između ispita.",
        show_on_home=True,
        products=[
            "lenovo-yoga-920", "apple-ipad-mini-2021", "realme-c35",
            "amazon-kindle-paperwhite", "logitech-mx-master",
        ],
    ),
}


def variant(sku, price, stock, compare_at_price=None, **options):
    """One thing the customer can buy: variant("X-1", "990.00", 5, Boja="Crna"). No options = sold in one form."""
    return {
        "sku": sku,
        "price": Decimal(price),
        "compare_at_price": Decimal(compare_at_price) if compare_at_price else None,
        "attributes": options,
        "stock": stock,
    }


def photo(photo_id, file_name, author, license_name, alt=""):
    """A Wikimedia Commons photo; file_name is the exact name of its page there, without "File:"."""
    name = quote(file_name.replace(" ", "_"))
    return {
        "id": f"{photo_id}-white",
        # 1920 px wide is enough for any screen; Cloudinary resizes on delivery.
        "url": f"https://commons.wikimedia.org/wiki/Special:FilePath/{name}?width=1920",
        "source": f"https://commons.wikimedia.org/wiki/File:{name}",
        "author": author,
        "license": license_name,
        "alt": alt,
        # Their white is slightly grey, which shows as a box on the white tile. The photo
        # credits must say the photos were brightened: the licenses ask for changes to be named.
        "upload_options": {"effect": "brightness:8"},
    }


def demo_photo(photo_id, product_number, path, alt=""):
    """A DummyJSON photo: product_number is the product's number there, path the end of the photo's URL."""
    return {
        "id": photo_id,
        "url": f"https://cdn.dummyjson.com/product-images/{path}",
        "source": f"https://dummyjson.com/products/{product_number}",
        "author": "DummyJSON",
        "license": "Demo photo, author not stated",
        "alt": alt,
        "upload_options": {},
    }


# Pictures for the homepage category tiles, by category slug. Photos no product uses, so
# the tiles don't repeat the product cards. Subcategories have none.
CATEGORY_IMAGES = {
    "mobilni-telefoni": demo_photo("tile-mobilni-telefoni", 130, "smartphones/realme-xt/3.webp"),
    "laptopovi": demo_photo("tile-laptopovi", 78, "laptops/apple-macbook-pro-14-inch-space-grey/2.webp"),
    "tableti": demo_photo("tile-tableti", 160, "tablets/samsung-galaxy-tab-s8-plus-grey/4.webp"),
    "audio": demo_photo("tile-audio", 100, "mobile-accessories/apple-airpods/2.webp"),
    "gejming": photo("kategorija-gejming", "Playstation 5 DualSense controller in Midnight Black, 2026-02-07 (detail of joysticks).jpg",
                     "Chris Woodrich", "CC BY-SA 4.0"),
    "pametni-satovi": demo_photo("tile-pametni-satovi", 106, "mobile-accessories/apple-watch-series-4-gold/3.webp"),
    "dodatna-oprema": demo_photo("tile-dodatna-oprema", 109, "mobile-accessories/monopod/2.webp"),
}


PRODUCTS = [
    # --- Mobilni telefoni ---
    dict(
        name="Apple iPhone 13 Pro",
        slug="apple-iphone-13-pro",
        category="mobilni-telefoni",
        description=(
            "Tri kamere sa trostrukim optičkim zumom, ekran od 120 Hz i A15 Bionic čip. Telefon koji "
            "i danas bez napora nosi zahtevne igre, fotografiju i video."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "6,1\" OLED, 2532 × 1170, 120 Hz",
            "Procesor": "Apple A15 Bionic",
            "RAM": "6 GB",
            "Kamera": "12 MP + 12 MP ultraširoka + 12 MP telefoto",
            "Baterija": "Do 22 h video reprodukcije",
            "Zaštita": "IP68",
            "Težina": "203 g",
        },
        # One color sold out on purpose, so the shop shows an unavailable choice.
        variants=[
            variant("IP13P-128-PL", "74990.00", 12, Boja="Plava", Memorija="128 GB"),
            variant("IP13P-256-PL", "84990.00", 8, Boja="Plava", Memorija="256 GB"),
            variant("IP13P-128-GR", "74990.00", 0, Boja="Grafit", Memorija="128 GB"),
            variant("IP13P-256-GR", "84990.00", 0, Boja="Grafit", Memorija="256 GB"),
        ],
        images=[
            demo_photo("apple-iphone-13-pro-foto-1", 123, "smartphones/iphone-13-pro/3.webp",
                       "Plavi iPhone 13 Pro, prednja i zadnja strana"),
            demo_photo("apple-iphone-13-pro-foto-2", 123, "smartphones/iphone-13-pro/2.webp",
                       "iPhone 13 Pro, prednja strana"),
        ],
    ),
    dict(
        name="Apple iPhone X",
        slug="apple-iphone-x",
        category="mobilni-telefoni",
        description=(
            "Prvi iPhone sa ekranom preko cele prednje strane i otključavanjem licem. Kompaktan, "
            "lagan i povoljan ulaz u Apple svet."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "5,8\" OLED, 2436 × 1125",
            "Procesor": "Apple A11 Bionic",
            "RAM": "3 GB",
            "Kamera": "12 MP + 12 MP telefoto",
            "Baterija": "Do 13 h video reprodukcije",
            "Zaštita": "IP67",
            "Težina": "174 g",
        },
        variants=[
            variant("IPX-64", "29990.00", 9, compare_at_price="34990.00", Boja="Siva", Memorija="64 GB"),
            variant("IPX-256", "35990.00", 6, compare_at_price="40990.00", Boja="Siva", Memorija="256 GB"),
        ],
        images=[
            demo_photo("apple-iphone-x-foto-1", 124, "smartphones/iphone-x/1.webp",
                       "Sivi iPhone X, zadnja strana"),
            demo_photo("apple-iphone-x-foto-2", 124, "smartphones/iphone-x/2.webp",
                       "iPhone X, prednja strana"),
            demo_photo("apple-iphone-x-foto-3", 124, "smartphones/iphone-x/3.webp",
                       "Sivi iPhone X, prednja i zadnja strana"),
        ],
    ),
    dict(
        name="Samsung Galaxy S10+",
        slug="samsung-galaxy-s10-plus",
        category="mobilni-telefoni",
        description=(
            "Zakrivljen AMOLED ekran, čitač otiska ispod stakla i bežično punjenje. Može i sam "
            "bežično da dopuni slušalice ili drugi telefon."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "6,4\" AMOLED, 3040 × 1440",
            "Procesor": "Exynos 9820",
            "RAM": "8 GB",
            "Kamera": "12 MP + 16 MP ultraširoka + 12 MP telefoto",
            "Baterija": "4100 mAh",
            "Zaštita": "IP68",
            "Težina": "175 g",
        },
        variants=[
            variant("S10P-128", "44990.00", 10, Boja="Crna", Memorija="128 GB"),
            variant("S10P-512", "52990.00", 6, Boja="Crna", Memorija="512 GB"),
        ],
        images=[
            demo_photo("samsung-galaxy-s10-plus-foto-1", 133, "smartphones/samsung-galaxy-s10/1.webp",
                       "Crni Galaxy S10+, zadnja strana"),
            demo_photo("samsung-galaxy-s10-plus-foto-2", 133, "smartphones/samsung-galaxy-s10/2.webp",
                       "Galaxy S10+, prednja strana"),
            demo_photo("samsung-galaxy-s10-plus-foto-3", 133, "smartphones/samsung-galaxy-s10/3.webp",
                       "Crni Galaxy S10+, prednja i zadnja strana"),
        ],
    ),
    dict(
        name="Samsung Galaxy S8",
        slug="samsung-galaxy-s8",
        category="mobilni-telefoni",
        description=(
            "Elegantan telefon sa ekranom zakrivljenim na ivicama. Dovoljno mali za jednu ruku, a "
            "otporan na vodu i prašinu."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "5,8\" AMOLED, 2960 × 1440",
            "Procesor": "Exynos 8895",
            "RAM": "4 GB",
            "Kamera": "12 MP",
            "Baterija": "3000 mAh",
            "Zaštita": "IP68",
            "Težina": "155 g",
        },
        variants=[
            variant("S8-64", "24990.00", 7, Boja="Crna", Memorija="64 GB"),
        ],
        images=[
            demo_photo("samsung-galaxy-s8-foto-1", 132, "smartphones/samsung-galaxy-s8/1.webp",
                       "Crni Galaxy S8, zadnja strana"),
            demo_photo("samsung-galaxy-s8-foto-2", 132, "smartphones/samsung-galaxy-s8/2.webp",
                       "Galaxy S8, prednja strana"),
            demo_photo("samsung-galaxy-s8-foto-3", 132, "smartphones/samsung-galaxy-s8/3.webp",
                       "Crni Galaxy S8, prednja i zadnja strana"),
        ],
    ),
    dict(
        name="Oppo F19 Pro+",
        slug="oppo-f19-pro-plus",
        category="mobilni-telefoni",
        description=(
            "Tanak telefon sa 5G mrežom i veoma brzim punjenjem od 50 W. Četiri kamere i živ AMOLED "
            "ekran za svakodnevno korišćenje."
        ),
        attributes={
            "Brend": "Oppo",
            "Ekran": "6,43\" AMOLED, 2400 × 1080",
            "Procesor": "MediaTek Dimensity 800U",
            "RAM": "8 GB",
            "Kamera": "48 MP + 8 MP ultraširoka + 2 MP + 2 MP",
            "Baterija": "4310 mAh",
            "Težina": "173 g",
        },
        variants=[
            variant("F19PP-128", "36990.00", 13, Boja="Crna", Memorija="128 GB"),
        ],
        images=[
            demo_photo("oppo-f19-pro-plus-foto-1", 126, "smartphones/oppo-f19-pro-plus/3.webp",
                       "Crni Oppo F19 Pro+, prednja i zadnja strana"),
            demo_photo("oppo-f19-pro-plus-foto-2", 126, "smartphones/oppo-f19-pro-plus/1.webp",
                       "Crni Oppo F19 Pro+, zadnja strana"),
            demo_photo("oppo-f19-pro-plus-foto-3", 126, "smartphones/oppo-f19-pro-plus/2.webp",
                       "Oppo F19 Pro+, prednja strana"),
        ],
    ),
    dict(
        name="Oppo K1",
        slug="oppo-k1",
        category="mobilni-telefoni",
        description=(
            "Upadljiv preliv plave i ljubičaste boje i čitač otiska ispod ekrana. Dobar izbor za one "
            "koji žele lep telefon po razumnoj ceni."
        ),
        attributes={
            "Brend": "Oppo",
            "Ekran": "6,4\" AMOLED, 2340 × 1080",
            "Procesor": "Snapdragon 660",
            "RAM": "6 GB",
            "Kamera": "16 MP + 2 MP",
            "Baterija": "3600 mAh",
            "Težina": "156 g",
        },
        variants=[
            variant("OPK1-64", "22990.00", 11, Boja="Plavo-ljubičasta", Memorija="64 GB"),
        ],
        images=[
            demo_photo("oppo-k1-foto-1", 127, "smartphones/oppo-k1/1.webp",
                       "Plavo-ljubičasti Oppo K1, zadnja strana"),
            demo_photo("oppo-k1-foto-2", 127, "smartphones/oppo-k1/2.webp",
                       "Oppo K1, prednja strana"),
            demo_photo("oppo-k1-foto-3", 127, "smartphones/oppo-k1/4.webp",
                       "Plavo-ljubičasti Oppo K1, pogled iz ugla"),
        ],
    ),
    dict(
        name="Realme C35",
        slug="realme-c35",
        category="mobilni-telefoni",
        description=(
            "Baterija od 5000 mAh i veliki ekran po pristupačnoj ceni. Kamera od 50 megapiksela lepo "
            "snima po danu."
        ),
        attributes={
            "Brend": "Realme",
            "Ekran": "6,6\" IPS, 2408 × 1080",
            "Procesor": "Unisoc T616",
            "RAM": "4 GB",
            "Kamera": "50 MP + 2 MP makro + 0,3 MP",
            "Baterija": "5000 mAh",
            "Težina": "189 g",
        },
        variants=[
            variant("RC35-64", "17990.00", 20, compare_at_price="20990.00", Boja="Zelena", Memorija="64 GB"),
            variant("RC35-128", "19990.00", 16, compare_at_price="22990.00", Boja="Zelena", Memorija="128 GB"),
        ],
        images=[
            demo_photo("realme-c35-foto-1", 128, "smartphones/realme-c35/3.webp",
                       "Zeleni Realme C35, prednja i zadnja strana"),
            demo_photo("realme-c35-foto-2", 128, "smartphones/realme-c35/1.webp",
                       "Zeleni Realme C35, zadnja strana"),
            demo_photo("realme-c35-foto-3", 128, "smartphones/realme-c35/2.webp",
                       "Realme C35, prednja strana"),
        ],
    ),
    dict(
        name="Realme XT",
        slug="realme-xt",
        category="mobilni-telefoni",
        description=(
            "Glavna kamera od 64 megapiksela, 8 GB memorije i staklena leđa koja menjaju boju na "
            "svetlu."
        ),
        attributes={
            "Brend": "Realme",
            "Ekran": "6,4\" AMOLED, 2340 × 1080",
            "Procesor": "Snapdragon 712",
            "RAM": "8 GB",
            "Kamera": "64 MP + 8 MP ultraširoka + 2 MP + 2 MP",
            "Baterija": "4000 mAh",
            "Težina": "183 g",
        },
        # Low stock on purpose.
        variants=[
            variant("RXT-128", "27990.00", 3, Boja="Plava", Memorija="128 GB"),
        ],
        images=[
            demo_photo("realme-xt-foto-1", 130, "smartphones/realme-xt/1.webp",
                       "Plavi Realme XT, zadnja strana"),
            demo_photo("realme-xt-foto-2", 130, "smartphones/realme-xt/2.webp",
                       "Realme XT, prednja strana"),
        ],
    ),
    dict(
        name="Vivo S1",
        slug="vivo-s1",
        category="mobilni-telefoni",
        description=(
            "Prednja kamera od 32 megapiksela za dobre selfije i baterija koja lako izdrži ceo dan."
        ),
        attributes={
            "Brend": "Vivo",
            "Ekran": "6,38\" AMOLED, 2340 × 1080",
            "Procesor": "MediaTek Helio P65",
            "RAM": "4 GB",
            "Kamera": "16 MP + 8 MP ultraširoka + 2 MP",
            "Baterija": "4500 mAh",
            "Težina": "179 g",
        },
        variants=[
            variant("VS1-128", "25990.00", 12, Boja="Svetloplava", Memorija="128 GB"),
        ],
        images=[
            demo_photo("vivo-s1-foto-1", 134, "smartphones/vivo-s1/1.webp",
                       "Svetloplavi Vivo S1, zadnja strana"),
            demo_photo("vivo-s1-foto-2", 134, "smartphones/vivo-s1/2.webp",
                       "Vivo S1, prednja strana"),
            demo_photo("vivo-s1-foto-3", 134, "smartphones/vivo-s1/3.webp",
                       "Svetloplavi Vivo S1, prednja i zadnja strana"),
        ],
    ),
    dict(
        name="Vivo X21",
        slug="vivo-x21",
        category="mobilni-telefoni",
        description=(
            "Jedan od prvih telefona sa čitačem otiska ispod ekrana. Staklena leđa u jarko crvenoj "
            "boji ne prolaze neprimećeno."
        ),
        attributes={
            "Brend": "Vivo",
            "Ekran": "6,28\" AMOLED, 2280 × 1080",
            "Procesor": "Snapdragon 660",
            "RAM": "6 GB",
            "Kamera": "12 MP + 5 MP",
            "Baterija": "3200 mAh",
            "Težina": "156 g",
        },
        variants=[
            variant("VX21-128", "23990.00", 8, Boja="Crvena", Memorija="128 GB"),
        ],
        images=[
            demo_photo("vivo-x21-foto-1", 136, "smartphones/vivo-x21/3.webp",
                       "Crveni Vivo X21, prednja i zadnja strana"),
            demo_photo("vivo-x21-foto-2", 136, "smartphones/vivo-x21/1.webp",
                       "Crveni Vivo X21, zadnja strana"),
            demo_photo("vivo-x21-foto-3", 136, "smartphones/vivo-x21/2.webp",
                       "Vivo X21, prednja strana"),
        ],
    ),

    # --- Laptopovi ---
    dict(
        name="Apple MacBook Pro 14\" M1 Pro",
        slug="apple-macbook-pro-14-m1-pro",
        category="laptopovi",
        description=(
            "Za montažu, programiranje i rad sa velikim fajlovima. Mini LED ekran od 120 Hz je među "
            "najboljima na laptopu, a tu su i HDMI priključak i čitač SD kartica."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "14,2\" mini LED, 3024 × 1964, 120 Hz",
            "Procesor": "Apple M1 Pro",
            "Grafika": "Integrisana",
            "Baterija": "Do 17 h",
            "Operativni sistem": "macOS",
            "Težina": "1,6 kg",
        },
        variants=[
            variant("MBP14-16-512", "189990.00", 6, Boja="Svemirski siva", RAM="16 GB", Memorija="512 GB"),
            variant("MBP14-16-1TB", "219990.00", 6, Boja="Svemirski siva", RAM="16 GB", Memorija="1 TB"),
        ],
        images=[
            demo_photo("apple-macbook-pro-14-m1-pro-foto-1", 78, "laptops/apple-macbook-pro-14-inch-space-grey/1.webp",
                       "MacBook Pro od 14 inča, pogled spreda"),
            demo_photo("apple-macbook-pro-14-m1-pro-foto-2", 78, "laptops/apple-macbook-pro-14-inch-space-grey/3.webp",
                       "MacBook Pro od 14 inča, pogled sa desne strane"),
        ],
    ),
    dict(
        name="Asus ZenBook Pro Duo 15",
        slug="asus-zenbook-pro-duo-15",
        category="laptopovi",
        description=(
            "Laptop sa dva ekrana: glavni je 4K OLED, a drugi, iznad tastature, drži alate, ćaskanje "
            "ili beleške. Napravljen za kreativni posao."
        ),
        attributes={
            "Brend": "Asus",
            "Ekran": "15,6\" OLED, 3840 × 2160, na dodir",
            "Procesor": "Intel Core i7-10870H",
            "Grafika": "NVIDIA GeForce RTX 3070",
            "Baterija": "92 Wh",
            "Operativni sistem": "Windows 11",
            "Težina": "2,34 kg",
        },
        variants=[
            variant("ZPD15-32-1TB", "259990.00", 6, RAM="32 GB", Memorija="1 TB"),
        ],
        images=[
            demo_photo("asus-zenbook-pro-duo-15-foto-1", 79, "laptops/asus-zenbook-pro-dual-screen-laptop/1.webp",
                       "Asus ZenBook sa dva ekrana, pogled spreda"),
            demo_photo("asus-zenbook-pro-duo-15-foto-2", 79, "laptops/asus-zenbook-pro-dual-screen-laptop/2.webp",
                       "Asus ZenBook sa dva ekrana, pogled sa leve strane"),
            demo_photo("asus-zenbook-pro-duo-15-foto-3", 79, "laptops/asus-zenbook-pro-dual-screen-laptop/3.webp",
                       "Asus ZenBook sa dva ekrana, pogled sa desne strane"),
        ],
    ),
    dict(
        name="Huawei MateBook X Pro",
        slug="huawei-matebook-x-pro",
        category="laptopovi",
        description=(
            "Skoro da nema ivice oko ekrana: 13,9 inča u kućištu manjem od većine laptopova. Ekran je "
            "na dodir i viši je nego obično, pa staje više teksta."
        ),
        attributes={
            "Brend": "Huawei",
            "Ekran": "13,9\" IPS, 3000 × 2000, na dodir",
            "Procesor": "Intel Core i7-8550U",
            "Grafika": "NVIDIA GeForce MX150",
            "Baterija": "Do 12 h",
            "Operativni sistem": "Windows 11",
            "Težina": "1,33 kg",
        },
        variants=[
            variant("MBXP-8-256", "99990.00", 8, compare_at_price="114990.00", RAM="8 GB", Memorija="256 GB"),
            variant("MBXP-16-512", "119990.00", 6, compare_at_price="134990.00", RAM="16 GB", Memorija="512 GB"),
        ],
        images=[
            demo_photo("huawei-matebook-x-pro-foto-1", 80, "laptops/huawei-matebook-x-pro/1.webp",
                       "Huawei MateBook X Pro, pogled spreda"),
            demo_photo("huawei-matebook-x-pro-foto-2", 80, "laptops/huawei-matebook-x-pro/2.webp",
                       "Huawei MateBook X Pro, pogled sa leve strane"),
            demo_photo("huawei-matebook-x-pro-foto-3", 80, "laptops/huawei-matebook-x-pro/3.webp",
                       "Huawei MateBook X Pro, pogled sa desne strane"),
        ],
    ),
    dict(
        name="Lenovo Yoga 920",
        slug="lenovo-yoga-920",
        category="laptopovi",
        description=(
            "Laptop i tablet u jednom: ekran se okreće za 360 stepeni. Praktičan za predavanja, "
            "crtanje i gledanje filmova."
        ),
        attributes={
            "Brend": "Lenovo",
            "Ekran": "13,9\" IPS, 1920 × 1080, na dodir",
            "Procesor": "Intel Core i7-8550U",
            "Grafika": "Integrisana",
            "Baterija": "Do 15 h",
            "Operativni sistem": "Windows 11",
            "Težina": "1,37 kg",
        },
        variants=[
            variant("YOGA920-8-256", "74990.00", 9, RAM="8 GB", Memorija="256 GB"),
            variant("YOGA920-16-512", "89990.00", 6, RAM="16 GB", Memorija="512 GB"),
        ],
        images=[
            demo_photo("lenovo-yoga-920-foto-1", 81, "laptops/lenovo-yoga-920/1.webp",
                       "Srebrni Lenovo Yoga 920, pogled spreda"),
            demo_photo("lenovo-yoga-920-foto-2", 81, "laptops/lenovo-yoga-920/2.webp",
                       "Srebrni Lenovo Yoga 920, pogled sa leve strane"),
            demo_photo("lenovo-yoga-920-foto-3", 81, "laptops/lenovo-yoga-920/3.webp",
                       "Srebrni Lenovo Yoga 920, pogled sa desne strane"),
        ],
    ),
    dict(
        name="Dell XPS 13 9300",
        slug="dell-xps-13-9300",
        category="laptopovi",
        description=(
            "Mali, čvrst i lagan laptop od aluminijuma. Ekran sa veoma tankim ivicama i udobna "
            "tastatura čine ga odličnim za rad u pokretu."
        ),
        attributes={
            "Brend": "Dell",
            "Ekran": "13,4\" IPS, 1920 × 1200",
            "Procesor": "Intel Core i7-1065G7",
            "Grafika": "Integrisana",
            "Baterija": "52 Wh",
            "Operativni sistem": "Windows 11",
            "Težina": "1,2 kg",
        },
        variants=[
            variant("XPS13-8-256", "94990.00", 7, RAM="8 GB", Memorija="256 GB"),
            variant("XPS13-16-512", "112990.00", 7, RAM="16 GB", Memorija="512 GB"),
        ],
        images=[
            demo_photo("dell-xps-13-9300-foto-1", 82, "laptops/new-dell-xps-13-9300-laptop/1.webp",
                       "Dell XPS 13, pogled spreda"),
            demo_photo("dell-xps-13-9300-foto-2", 82, "laptops/new-dell-xps-13-9300-laptop/2.webp",
                       "Dell XPS 13, pogled sa leve strane"),
            demo_photo("dell-xps-13-9300-foto-3", 82, "laptops/new-dell-xps-13-9300-laptop/3.webp",
                       "Dell XPS 13, pogled sa desne strane"),
        ],
    ),

    # --- Tableti ---
    dict(
        name="Apple iPad mini 2021",
        slug="apple-ipad-mini-2021",
        category="tableti",
        description=(
            "Tablet koji staje u jednu ruku. Dovoljno jak za igre i crtanje, a dovoljno mali da bude "
            "uvek sa Vama."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "8,3\" IPS, 2266 × 1488",
            "Procesor": "Apple A15 Bionic",
            "RAM": "4 GB",
            "Kamera": "12 MP",
            "Baterija": "Do 10 h",
            "Težina": "293 g",
        },
        variants=[
            variant("IPADM-64", "59990.00", 10, Boja="Zvezdano bela", Memorija="64 GB"),
            variant("IPADM-256", "76990.00", 6, Boja="Zvezdano bela", Memorija="256 GB"),
        ],
        images=[
            demo_photo("apple-ipad-mini-2021-foto-1", 159, "tablets/ipad-mini-2021-starlight/1.webp",
                       "iPad mini, prednja strana"),
            demo_photo("apple-ipad-mini-2021-foto-2", 159, "tablets/ipad-mini-2021-starlight/3.webp",
                       "iPad mini, zadnja strana"),
            demo_photo("apple-ipad-mini-2021-foto-3", 159, "tablets/ipad-mini-2021-starlight/2.webp",
                       "iPad mini, pogled iz ugla"),
        ],
    ),
    dict(
        name="Samsung Galaxy Tab S8+",
        slug="samsung-galaxy-tab-s8-plus",
        category="tableti",
        description=(
            "Veliki AMOLED ekran od 120 Hz i S Pen olovka u kutiji. Odličan za beleške, crtanje i "
            "serije."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "12,4\" AMOLED, 2800 × 1752, 120 Hz",
            "Procesor": "Snapdragon 8 Gen 1",
            "RAM": "8 GB",
            "Kamera": "13 MP + 6 MP ultraširoka",
            "Baterija": "10090 mAh",
            "Težina": "567 g",
        },
        variants=[
            variant("TABS8P-128", "89990.00", 7, compare_at_price="99990.00", Boja="Siva", Memorija="128 GB"),
            variant("TABS8P-256", "99990.00", 6, compare_at_price="109990.00", Boja="Siva", Memorija="256 GB"),
        ],
        images=[
            demo_photo("samsung-galaxy-tab-s8-plus-foto-1", 160, "tablets/samsung-galaxy-tab-s8-plus-grey/1.webp",
                       "Galaxy Tab S8+ sa S Pen olovkom"),
            demo_photo("samsung-galaxy-tab-s8-plus-foto-2", 160, "tablets/samsung-galaxy-tab-s8-plus-grey/3.webp",
                       "Galaxy Tab S8+, zadnja strana"),
            demo_photo("samsung-galaxy-tab-s8-plus-foto-3", 160, "tablets/samsung-galaxy-tab-s8-plus-grey/2.webp",
                       "Galaxy Tab S8+, pogled iz ugla"),
        ],
    ),
    # An older model staff haven't decided to sell yet: shows in the panel, not in the shop.
    dict(
        name="Samsung Galaxy Tab S 10.5",
        slug="samsung-galaxy-tab-s-10-5",
        category="tableti",
        status="draft",
        description=(
            "Tanak i lagan tablet sa oštrim AMOLED ekranom, za filmove, čitanje i internet kod kuće."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "10,5\" AMOLED, 2560 × 1600",
            "Procesor": "Exynos 5420",
            "RAM": "3 GB",
            "Kamera": "8 MP",
            "Baterija": "7900 mAh",
            "Težina": "465 g",
        },
        variants=[
            variant("TABS105-16", "14990.00", 6, Boja="Bela", Memorija="16 GB"),
        ],
        images=[
            demo_photo("samsung-galaxy-tab-s-10-5-foto-1", 161, "tablets/samsung-galaxy-tab-white/1.webp",
                       "Beli Galaxy Tab S, prednja strana"),
            demo_photo("samsung-galaxy-tab-s-10-5-foto-2", 161, "tablets/samsung-galaxy-tab-white/3.webp",
                       "Beli Galaxy Tab S, zadnja strana"),
            demo_photo("samsung-galaxy-tab-s-10-5-foto-3", 161, "tablets/samsung-galaxy-tab-white/2.webp",
                       "Beli Galaxy Tab S, pogled iz ugla"),
        ],
    ),

    # --- Audio: slušalice ---
    dict(
        name="Apple AirPods 3",
        slug="apple-airpods-3",
        category="slusalice",
        description=(
            "Lagane bubice bez silikonskih umetaka, sa prostornim zvukom koji prati pokrete glave. "
            "Otporne su na znoj i kišu."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Bubice, bežične",
            "Poništavanje buke": "Ne",
            "Baterija": "Do 6 h, do 30 h sa futrolom",
            "Povezivanje": "Bluetooth 5.0",
            "Zaštita": "IPX4",
        },
        variants=[
            variant("AIRPODS3", "21990.00", 25),
        ],
        images=[
            demo_photo("apple-airpods-3-foto-1", 100, "mobile-accessories/apple-airpods/1.webp",
                       "AirPods bubice u otvorenoj futroli"),
            demo_photo("apple-airpods-3-foto-2", 100, "mobile-accessories/apple-airpods/3.webp",
                       "AirPods bubice izbliza"),
        ],
    ),
    dict(
        name="Apple AirPods Max",
        slug="apple-airpods-max",
        category="slusalice",
        description=(
            "Velike slušalice od aluminijuma sa mekim jastučićima od tkanine. Izuzetan zvuk, snažno "
            "poništavanje buke i točkić za precizno podešavanje jačine."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Preko ušiju, bežične",
            "Poništavanje buke": "Da",
            "Baterija": "Do 20 h",
            "Povezivanje": "Bluetooth 5.0",
            "Težina": "385 g",
        },
        variants=[
            variant("APMAX-SR", "69990.00", 7, Boja="Srebrna"),
        ],
        images=[
            demo_photo("apple-airpods-max-foto-1", 101, "mobile-accessories/apple-airpods-max-silver/1.webp",
                       "Srebrne AirPods Max slušalice"),
        ],
    ),
    dict(
        name="Beats Flex",
        slug="beats-flex",
        category="slusalice",
        description=(
            "Bubice povezane savitljivim kablom oko vrata, pa ih ne možete izgubiti. Magneti ih drže "
            "zajedno i pauziraju muziku."
        ),
        attributes={
            "Brend": "Beats",
            "Tip": "Bubice, bežične",
            "Poništavanje buke": "Ne",
            "Baterija": "Do 12 h",
            "Povezivanje": "Bluetooth 5.0",
            "Težina": "19 g",
        },
        # Sold out on purpose.
        variants=[
            variant("BFLEX-ZU", "7990.00", 0, Boja="Žuta"),
        ],
        images=[
            demo_photo("beats-flex-foto-1", 107, "mobile-accessories/beats-flex-wireless-earphones/1.webp",
                       "Žute Beats Flex slušalice"),
        ],
    ),

    # --- Audio: zvučnici ---
    dict(
        name="Amazon Echo Plus",
        slug="amazon-echo-plus",
        category="zvucnici",
        description=(
            "Pametni zvučnik sa asistentom Alexa i zvukom koji se širi na sve strane. Upravlja i "
            "pametnim sijalicama i utičnicama."
        ),
        attributes={
            "Brend": "Amazon",
            "Tip": "Kućni pametni zvučnik",
            "Napajanje": "Utičnica",
            "Povezivanje": "Wi-Fi, Bluetooth, Zigbee",
            "Težina": "780 g",
        },
        variants=[
            variant("ECHOPLUS-SI", "13990.00", 9, compare_at_price="16990.00", Boja="Siva"),
        ],
        images=[
            demo_photo("amazon-echo-plus-foto-1", 99, "mobile-accessories/amazon-echo-plus/1.webp",
                       "Sivi zvučnik Amazon Echo Plus"),
            demo_photo("amazon-echo-plus-foto-2", 99, "mobile-accessories/amazon-echo-plus/2.webp",
                       "Amazon Echo Plus, pogled odozgo"),
        ],
    ),
    dict(
        name="Apple HomePod mini",
        slug="apple-homepod-mini",
        category="zvucnici",
        description=(
            "Mali kućni zvučnik koji ispunjava celu sobu. Muziku puštate sa telefona ili glasom, a "
            "dva zvučnika možete spojiti u stereo par."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Kućni pametni zvučnik",
            "Napajanje": "Utičnica, USB-C kabl",
            "Povezivanje": "Wi-Fi, AirPlay, Bluetooth 5.0",
            "Težina": "345 g",
        },
        variants=[
            variant("HPMINI-SI", "14990.00", 11, Boja="Svemirski siva"),
        ],
        images=[
            demo_photo("apple-homepod-mini-foto-1", 103, "mobile-accessories/apple-homepod-mini-cosmic-grey/1.webp",
                       "Tamnosivi HomePod mini"),
        ],
    ),

    # --- Gejming ---
    dict(
        name="Sony DualSense",
        slug="sony-dualsense",
        category="gejming",
        description=(
            "Bežični džojstik za PlayStation 5. Okidači menjaju otpor u zavisnosti od igre, a "
            "precizne vibracije prenose svaki korak i udarac. Radi i sa računarom."
        ),
        attributes={
            "Brend": "Sony",
            "Tip": "Džojstik",
            "Kompatibilnost": "PlayStation 5, PC",
            "Povezivanje": "Bluetooth, USB-C",
        },
        variants=[
            variant("DS-PL", "8990.00", 15, Boja="Kobalt plava"),
            variant("DS-CR", "8990.00", 21, Boja="Ponoćno crna"),
        ],
        images=[
            photo("dualsense-1", "DualSense Wireless Controller Cobalt Blue.jpg", "Sonson2", "CC0",
                  "DualSense džojstik u kobalt plavoj boji"),
            photo("dualsense-2", "Playstation 5 DualSense controller in Midnight Black, 2026-02-07 (front).jpg", "Chris Woodrich", "CC BY-SA 4.0",
                  "DualSense džojstik u ponoćno crnoj boji"),
        ],
    ),
    dict(
        name="Microsoft Xbox Series X",
        slug="microsoft-xbox-series-x",
        category="gejming",
        description=(
            "Najjača Xbox konzola: igre u 4K rezoluciji i do 120 slika u sekundi, uz skoro "
            "trenutno učitavanje. Pokreće i hiljade igara sa starijih Xbox konzola."
        ),
        attributes={
            "Brend": "Microsoft",
            "Tip": "Konzola",
            "Rezolucija": "Do 4K, 120 Hz",
            "RAM": "16 GB",
            "Skladište": "1 TB SSD",
            "Disk": "Ultra HD Blu-ray",
            "Težina": "4,45 kg",
        },
        variants=[variant("XSX-1TB", "69990.00", 10)],
        images=[
            photo("xbox-series-x-2", "Xbox Series X 2 (transparent background).png", "Der. Bellemer", "CC BY 4.0",
                  "Xbox Series X konzola i džojstik, pogled odozgo"),
        ],
    ),

    # --- Pametni satovi ---
    dict(
        name="Apple Watch Series 4",
        slug="apple-watch-series-4",
        category="pametni-satovi",
        description=(
            "Prati puls, trening i aktivnost tokom dana, a obaveštenja sa telefona stižu Vam na ruku. "
            "Narukvica od tkanine je meka i lako se podešava."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "OLED",
            "Baterija": "Do 18 h",
            "Vodootpornost": "50 m",
            "GPS": "Da",
            "Kompatibilnost": "iPhone",
        },
        # The larger size is low in stock on purpose.
        variants=[
            variant("AW4-40-ZL", "24990.00", 8, Boja="Zlatna", Veličina="40 mm"),
            variant("AW4-44-ZL", "27990.00", 2, Boja="Zlatna", Veličina="44 mm"),
        ],
        images=[
            demo_photo("apple-watch-series-4-foto-1", 106, "mobile-accessories/apple-watch-series-4-gold/1.webp",
                       "Zlatni Apple Watch, prednja strana"),
            demo_photo("apple-watch-series-4-foto-2", 106, "mobile-accessories/apple-watch-series-4-gold/2.webp",
                       "Zlatni Apple Watch, pogled iz ugla"),
        ],
    ),
    dict(
        name="Garmin Venu 3",
        slug="garmin-venu-3",
        category="pametni-satovi",
        description=(
            "Pametni sat koji se ne puni svake večeri: baterija traje i do dve nedelje. Detaljno "
            "prati san, oporavak i trening, i radi i sa Androidom i sa iPhone telefonom."
        ),
        attributes={
            "Brend": "Garmin",
            "Ekran": "1,4\" AMOLED",
            "Baterija": "Do 14 dana",
            "Vodootpornost": "50 m",
            "GPS": "Da",
            "Kompatibilnost": "Android, iPhone",
            "Težina": "47 g",
        },
        variants=[variant("VENU3-45", "52990.00", 8, Boja="Crna", Veličina="45 mm")],
        images=[
            photo("garmin-venu-3-1", "Garmin Venu 3 (a).JPG", "C.Stadler/Bwag", "CC BY-SA 4.0",
                  "Garmin Venu 3 sa prikazom vremena"),
            photo("garmin-venu-3-2", "Garmin Venu 3 (b).JPG", "C.Stadler/Bwag", "CC BY-SA 4.0",
                  "Garmin Venu 3 sa prikazom pulsa i koraka"),
        ],
    ),

    # --- Dodatna oprema ---
    dict(
        name="Apple MagSafe baterija",
        slug="apple-magsafe-baterija",
        category="dodatna-oprema",
        description=(
            "Zalepi se magnetom za zadnju stranu telefona i puni ga bez kabla. Za dane kada nema "
            "utičnice u blizini."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Prenosna baterija",
            "Kapacitet": "1460 mAh",
            "Punjenje": "Bežično, MagSafe",
            "Kompatibilnost": "iPhone 12 i noviji",
            "Težina": "115 g",
        },
        variants=[
            variant("MAGSAFE-BAT", "10990.00", 14),
        ],
        images=[
            demo_photo("apple-magsafe-baterija-foto-1", 105, "mobile-accessories/apple-magsafe-battery-pack/2.webp",
                       "MagSafe baterija, strana sa magnetom"),
            demo_photo("apple-magsafe-baterija-foto-2", 105, "mobile-accessories/apple-magsafe-battery-pack/1.webp",
                       "MagSafe baterija, spoljna strana"),
        ],
    ),
    dict(
        name="Apple punjač sa Lightning kablom",
        slug="apple-punjac-sa-lightning-kablom",
        category="dodatna-oprema",
        description=(
            "Komplet punjača i kabla za iPhone i iPad sa Lightning priključkom. Dobar i kao rezerva "
            "za posao ili put."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Punjač",
            "Snaga": "5 W",
            "Povezivanje": "USB-A na Lightning",
            "Dužina kabla": "1 m",
        },
        variants=[
            variant("CHG-LIGHT", "2990.00", 35),
        ],
        images=[
            demo_photo("apple-punjac-sa-lightning-kablom-foto-1", 104, "mobile-accessories/apple-iphone-charger/2.webp",
                       "Beli punjač i Lightning kabl"),
        ],
    ),
    dict(
        name="Podloga za bežično punjenje",
        slug="podloga-za-bezicno-punjenje",
        category="dodatna-oprema",
        description=(
            "Spustite telefon i slušalice na podlogu i pune se u isto vreme. Bez kablova koji se mrse "
            "po stolu."
        ),
        attributes={
            "Tip": "Punjač",
            "Punjenje": "Bežično, Qi",
            "Povezivanje": "USB kabl",
        },
        variants=[
            variant("QI-PAD", "4990.00", 18, compare_at_price="5990.00"),
        ],
        images=[
            demo_photo("podloga-za-bezicno-punjenje-foto-1", 102, "mobile-accessories/apple-airpower-wireless-charger/1.webp",
                       "Bela podloga za bežično punjenje sa kablom"),
        ],
    ),
    dict(
        name="Apple silikonska maska za iPhone 12",
        slug="apple-silikonska-maska-za-iphone-12",
        category="dodatna-oprema",
        description=(
            "Meka na dodir, sa unutrašnjošću od mikrovlakana koja čuva telefon od ogrebotina. Radi sa "
            "MagSafe punjačima."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Maska za telefon",
            "Materijal": "Silikon",
            "Kompatibilnost": "iPhone 12, iPhone 12 Pro",
        },
        variants=[
            variant("CASE12-SLJ", "3990.00", 22, Boja="Šljiva"),
        ],
        images=[
            demo_photo("apple-silikonska-maska-za-iphone-12-foto-1", 108, "mobile-accessories/iphone-12-silicone-case-with-magsafe-plum/1.webp",
                       "Maska za iPhone u boji šljive, spoljna strana"),
            demo_photo("apple-silikonska-maska-za-iphone-12-foto-2", 108, "mobile-accessories/iphone-12-silicone-case-with-magsafe-plum/3.webp",
                       "Maska za iPhone u boji šljive, unutrašnja strana"),
            demo_photo("apple-silikonska-maska-za-iphone-12-foto-3", 108, "mobile-accessories/iphone-12-silicone-case-with-magsafe-plum/2.webp",
                       "Maska za iPhone u boji šljive, pogled iz ugla"),
        ],
    ),
    dict(
        name="Tronožac sa držačem za telefon",
        slug="tronozac-sa-drzacem-za-telefon",
        category="dodatna-oprema",
        description=(
            "Stabilne nožice i podesiv držač za snimanje, video pozive i onlajn predavanja. Sklopi se "
            "i stane u ranac."
        ),
        attributes={
            "Tip": "Tronožac",
            "Kompatibilnost": "Svi telefoni",
        },
        variants=[
            variant("TRIPOD-1", "2490.00", 26),
        ],
        images=[
            demo_photo("tronozac-sa-drzacem-za-telefon-foto-1", 109, "mobile-accessories/monopod/1.webp",
                       "Crni tronožac sa telefonom"),
        ],
    ),
    dict(
        name="Logitech MX Master",
        slug="logitech-mx-master",
        category="dodatna-oprema",
        description=(
            "Miš za ozbiljan rad, oblikovan prema šaci. Brzi točkić prelazi dugačke dokumente u "
            "trenu, a jednim dugmetom prelazite sa jednog računara na drugi."
        ),
        attributes={
            "Brend": "Logitech",
            "Tip": "Miš",
            "Rezolucija senzora": "1.600 DPI",
            "Baterija": "Do 40 dana",
            "Povezivanje": "Bluetooth, USB prijemnik",
            "Težina": "145 g",
        },
        variants=[variant("MXMASTER", "8990.00", 17, compare_at_price="10990.00")],
        images=[
            photo("mx-master-1", "2017 Mysz komputerowa Logitech MX Master.jpg", "Jacek Halicki", "CC BY-SA 4.0",
                  "Miš Logitech MX Master i USB prijemnik"),
        ],
    ),
    dict(
        name="Amazon Kindle Paperwhite",
        slug="amazon-kindle-paperwhite",
        category="dodatna-oprema",
        description=(
            "Čitač sa ekranom koji izgleda kao papir i ne zamara oči. Hiljade knjiga staje u "
            "uređaj lakši od većine romana, a topla svetlost prija pred spavanje."
        ),
        attributes={
            "Brend": "Amazon",
            "Ekran": "6,8\" E Ink, 300 ppi",
            "Baterija": "Do 10 nedelja",
            "Povezivanje": "Wi-Fi, USB-C",
            "Zaštita": "IPX8",
            "Težina": "205 g",
        },
        variants=[
            variant("KPW-8", "18990.00", 3, Memorija="8 GB"),  # low stock on purpose
            variant("KPW-16", "20990.00", 12, Memorija="16 GB"),
        ],
        images=[
            photo("kindle-paperwhite-1", "2023 Amazon Kindle Paperwhite (1).jpg", "Jacek Halicki", "CC BY-SA 4.0",
                  "Kindle Paperwhite u otvorenoj futroli"),
            photo("kindle-paperwhite-2", "2023 Amazon Kindle Paperwhite (3).jpg", "Jacek Halicki", "CC BY-SA 4.0",
                  "Kindle Paperwhite sa prikazom biblioteke"),
        ],
    ),
]
