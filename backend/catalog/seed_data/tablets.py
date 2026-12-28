"""Tablets and e-readers. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    dict(
        name="Apple iPad Pro 13\" M4",
        slug="apple-ipad-pro-m4",
        category="tableti",
        description=(
            "Najtanji iPad do sada, sa OLED ekranom i čipom koji bez muke obrađuje 4K video. Uz "
            "tastaturu menja laptop, a uz olovku blok za crtanje."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "13\" OLED, 2752 × 2064, 120 Hz",
            "Procesor": "Apple M4",
            "RAM": "8 GB",
            "Kamera": "12 MP",
            "Baterija": "Do 10 h",
            "Povezivanje": "Thunderbolt, Wi-Fi 6E",
            "Težina": "579 g",
        },
        variants=[
            variant("IPADP13-256", "174990.00", 6, Memorija="256 GB"),
            variant("IPADP13-512", "199990.00", 4, Memorija="512 GB"),
        ],
        images=photos(
            "apple-ipad-pro-m4",
            "iPad Pro od 13 inča sa crvenom pozadinom",
            "iPad Pro od 13 inča sa plavom pozadinom",
        ),
    ),
    dict(
        name="Apple iPad Air 11\" M2",
        slug="apple-ipad-air-m2",
        category="tableti",
        description=(
            "Snaga M2 čipa u laganom tabletu. Radi sa olovkom Apple Pencil Pro i dovoljno je brz za "
            "montažu, crtanje i igre."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "11\" IPS, 2360 × 1640",
            "Procesor": "Apple M2",
            "RAM": "8 GB",
            "Kamera": "12 MP",
            "Baterija": "Do 10 h",
            "Povezivanje": "USB-C, Wi-Fi 6E",
            "Težina": "462 g",
        },
        variants=[
            variant("IPADA11-128", "79990.00", 11, Memorija="128 GB"),
            variant("IPADA11-256", "91990.00", 7, Memorija="256 GB"),
        ],
        images=photos(
            "apple-ipad-air-m2",
            "iPad Air od 11 inča sa tirkiznom pozadinom",
            "iPad Air od 11 inča sa svetlom pozadinom",
        ),
    ),
    dict(
        name="Apple iPad 10. generacije",
        slug="apple-ipad-10",
        category="tableti",
        description=(
            "Veseo tablet za celu porodicu: crtani, domaći zadaci, recepti i video pozivi. Kamera je "
            "na dužoj ivici, pa Vas na pozivu prikazuje pravo."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "10,9\" IPS, 2360 × 1640",
            "Procesor": "Apple A14 Bionic",
            "RAM": "4 GB",
            "Kamera": "12 MP",
            "Baterija": "Do 10 h",
            "Povezivanje": "USB-C, Wi-Fi 6",
            "Težina": "477 g",
        },
        variants=[
            variant("IPAD10-64", "46990.00", 14, compare_at_price="51990.00", Boja="Roze", Memorija="64 GB"),
            variant("IPAD10-256", "62990.00", 6, compare_at_price="67990.00", Boja="Roze", Memorija="256 GB"),
        ],
        images=photos(
            "apple-ipad-10",
            "Roze iPad 10. generacije, zadnja strana",
        ),
    ),
    dict(
        name="Apple iPad mini 7",
        slug="apple-ipad-mini-7",
        category="tableti",
        description=(
            "Mali tablet sa velikom snagom. Čip A17 Pro pokreće zahtevne igre, a uređaj i dalje staje "
            "u jaknu ili manju torbu."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "8,3\" IPS, 2266 × 1488",
            "Procesor": "Apple A17 Pro",
            "RAM": "8 GB",
            "Kamera": "12 MP",
            "Baterija": "Do 10 h",
            "Povezivanje": "USB-C, Wi-Fi 6E",
            "Težina": "293 g",
        },
        variants=[
            variant("IPADM7-128", "69990.00", 9, Memorija="128 GB"),
            variant("IPADM7-256", "81990.00", 5, Memorija="256 GB"),
        ],
        images=photos(
            "apple-ipad-mini-7",
            "iPad mini sa tirkiznom pozadinom",
            "iPad mini sa sivom pozadinom",
        ),
    ),
    dict(
        name="Samsung Galaxy Tab S10+",
        slug="samsung-galaxy-tab-s10-plus",
        category="tableti",
        description=(
            "AMOLED ekran sa slojem protiv odsjaja, S Pen u kutiji i zaštita od vode. Napravljen za "
            "beleške, crtanje i rad u dva prozora."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "12,4\" AMOLED, 2800 × 1752, 120 Hz",
            "Procesor": "MediaTek Dimensity 9300+",
            "RAM": "12 GB",
            "Kamera": "13 MP + 8 MP ultraširoka",
            "Baterija": "10090 mAh",
            "Punjenje": "45 W",
            "Zaštita": "IP68",
            "Težina": "571 g",
        },
        variants=[
            variant("TABS10P-256", "129990.00", 6, Boja="Siva", Memorija="256 GB"),
            variant("TABS10P-512", "144990.00", 4, Boja="Siva", Memorija="512 GB"),
        ],
        images=photos(
            "samsung-galaxy-tab-s10-plus",
            "Sivi Galaxy Tab S10+ sa S Pen olovkom, zadnja strana",
            "Galaxy Tab S10+, prednja strana",
        ),
    ),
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
        images=photos(
            "apple-ipad-mini-2021",
            "iPad mini, prednja strana",
            "iPad mini, zadnja strana",
            "iPad mini, pogled iz ugla",
        ),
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
        images=photos(
            "samsung-galaxy-tab-s8-plus",
            "Galaxy Tab S8+ sa S Pen olovkom",
            "Galaxy Tab S8+, zadnja strana",
            "Galaxy Tab S8+, pogled iz ugla",
        ),
    ),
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
        images=photos(
            "samsung-galaxy-tab-s-10-5",
            "Beli Galaxy Tab S, prednja strana",
            "Beli Galaxy Tab S, zadnja strana",
            "Beli Galaxy Tab S, pogled iz ugla",
        ),
    ),
    dict(
        name="Amazon Kindle Paperwhite",
        slug="amazon-kindle-paperwhite",
        category="tableti",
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
        images=photos(
            "amazon-kindle-paperwhite",
            "Kindle Paperwhite u otvorenoj futroli",
            "Kindle Paperwhite sa prikazom biblioteke",
        ),
    ),
]
