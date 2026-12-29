"""Laptops. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    dict(
        name="Apple MacBook Air 13\" M1",
        slug="apple-macbook-air-m1",
        category="laptopovi",
        description=(
            "Tanak laptop bez ventilatora: potpuno je tih, a baterija traje ceo dan. Savršen za "
            "fakultet, posao i putovanja."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "13,3\" IPS, 2560 × 1600",
            "Procesor": "Apple M1",
            "Grafika": "Integrisana",
            "Baterija": "Do 18 h",
            "Operativni sistem": "macOS",
            "Povezivanje": "2 × USB-C, Wi-Fi 6",
            "Težina": "1,29 kg",
        },
        variants=[
            variant("MBA13-8-256-SI", "94990.00", 12, compare_at_price="104990.00", Boja="Svemirski siva", RAM="8 GB", Memorija="256 GB"),
            variant("MBA13-16-512-SI", "124990.00", 5, compare_at_price="134990.00", Boja="Svemirski siva", RAM="16 GB", Memorija="512 GB"),
            variant("MBA13-8-256-SR", "94990.00", 9, compare_at_price="104990.00", Boja="Srebrna", RAM="8 GB", Memorija="256 GB"),
            variant("MBA13-16-512-SR", "124990.00", 0, compare_at_price="134990.00", Boja="Srebrna", RAM="16 GB", Memorija="512 GB"),
        ],
        images=photos(
            "apple-macbook-air-m1",
            "Svemirski sivi MacBook Air, pogled spreda",
            "MacBook Air sa isključenim ekranom, pogled spreda",
            "Srebrni MacBook Air, pogled iz ugla",
        ),
        color_photos={"Svemirski siva": 1, "Srebrna": 3},
    ),
    dict(
        name="HP EliteBook 840 G8",
        slug="hp-elitebook-840-g8",
        category="laptopovi",
        description=(
            "Poslovni laptop od aluminijuma sa odličnom tastaturom i čitačem otiska prsta. Memorija i "
            "disk lako se nadograđuju."
        ),
        attributes={
            "Brend": "HP",
            "Ekran": "14\" IPS, 1920 × 1080",
            "Procesor": "Intel Core i5-1135G7",
            "Grafika": "Integrisana",
            "Baterija": "53 Wh",
            "Operativni sistem": "Windows 11 Pro",
            "Povezivanje": "2 × Thunderbolt 4, 2 × USB-A, HDMI",
            "Težina": "1,32 kg",
        },
        variants=[
            variant("EB840G8-8-256", "84990.00", 9, RAM="8 GB", Memorija="256 GB"),
            variant("EB840G8-16-512", "97990.00", 7, RAM="16 GB", Memorija="512 GB"),
        ],
        images=photos(
            "hp-elitebook-840-g8",
            "Srebrni HP EliteBook 840 G8, pogled spreda",
        ),
    ),
    dict(
        name="HP EliteBook 840 G4",
        slug="hp-elitebook-840-g4",
        category="laptopovi",
        description=(
            "Proveren poslovni laptop po pristupačnoj ceni. Brz SSD disk, čvrsto kućište i dovoljno "
            "priključaka za svaki dan u kancelariji."
        ),
        attributes={
            "Brend": "HP",
            "Ekran": "14\" IPS, 1920 × 1080",
            "Procesor": "Intel Core i5-7300U",
            "Grafika": "Integrisana",
            "Baterija": "51 Wh",
            "Operativni sistem": "Windows 10 Pro",
            "Povezivanje": "USB-C, 2 × USB-A, DisplayPort",
            "Težina": "1,48 kg",
        },
        variants=[
            variant("EB840G4-8-256", "39990.00", 11, compare_at_price="46990.00", RAM="8 GB", Memorija="256 GB"),
            variant("EB840G4-16-512", "47990.00", 6, compare_at_price="54990.00", RAM="16 GB", Memorija="512 GB"),
        ],
        images=photos(
            "hp-elitebook-840-g4",
            "HP EliteBook 840 G4, pogled iz ugla",
        ),
    ),
    dict(
        name="Asus ROG Strix G15",
        slug="asus-rog-strix-g15",
        category="laptopovi",
        description=(
            "Gejming laptop sa snažnim AMD procesorom i grafikom, brzim ekranom i hlađenjem koje se "
            "ne predaje ni posle nekoliko sati igranja."
        ),
        attributes={
            "Brend": "Asus",
            "Ekran": "15,6\" IPS, 1920 × 1080, 300 Hz",
            "Procesor": "AMD Ryzen 9 5900HX",
            "Grafika": "AMD Radeon RX 6800M",
            "Baterija": "90 Wh",
            "Operativni sistem": "Windows 11",
            "Povezivanje": "USB-C, 3 × USB-A, HDMI 2.0b, LAN",
            "Težina": "2,5 kg",
        },
        variants=[
            variant("ROGG15-16-512", "159990.00", 5, RAM="16 GB", Memorija="512 GB"),
            variant("ROGG15-32-1TB", "184990.00", 4, RAM="32 GB", Memorija="1 TB"),
        ],
        images=photos(
            "asus-rog-strix-g15",
            "Crni Asus ROG Strix G15 sa crvenim detaljem, pogled iz ugla",
        ),
    ),
    dict(
        name="Asus ZenBook 14 OLED",
        slug="asus-zenbook-14",
        category="laptopovi",
        description=(
            "Lagan laptop sa OLED ekranom živih boja i dubokom crnom. Tačped se jednim dodirom "
            "pretvara u numeričku tastaturu."
        ),
        attributes={
            "Brend": "Asus",
            "Ekran": "14\" OLED, 2880 × 1800, 90 Hz",
            "Procesor": "AMD Ryzen 7 5825U",
            "Grafika": "Integrisana",
            "Baterija": "75 Wh",
            "Operativni sistem": "Windows 11",
            "Povezivanje": "2 × USB-C, USB-A, HDMI",
            "Težina": "1,39 kg",
        },
        variants=[
            variant("ZB14-16-512", "109990.00", 8, RAM="16 GB", Memorija="512 GB"),
            variant("ZB14-16-1TB", "119990.00", 6, RAM="16 GB", Memorija="1 TB"),
        ],
        images=photos(
            "asus-zenbook-14",
            "Plavi Asus ZenBook 14, pogled iz ugla",
            "Plavi Asus ZenBook 14, otvoren",
            "Plavi Asus ZenBook 14, poklopac",
        ),
    ),
    dict(
        name="Lenovo Yoga 2 Pro",
        slug="lenovo-yoga-2-pro",
        category="laptopovi",
        description=(
            "Ekran se okreće za ceo krug, pa se laptop pretvara u tablet ili stalak za filmove. Oštar "
            "prikaz u kompaktnom kućištu."
        ),
        attributes={
            "Brend": "Lenovo",
            "Ekran": "13,3\" IPS, 3200 × 1800, na dodir",
            "Procesor": "Intel Core i7-4500U",
            "Grafika": "Integrisana",
            "Baterija": "Do 9 h",
            "Operativni sistem": "Windows 10",
            "Težina": "1,39 kg",
        },
        variants=[
            variant("YOGA2P-8-256", "34990.00", 3, compare_at_price="41990.00", RAM="8 GB", Memorija="256 GB"),
        ],
        images=photos(
            "lenovo-yoga-2-pro",
            "Srebrno-sivi Lenovo Yoga 2 Pro, pogled otpozadi",
        ),
    ),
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
        images=photos(
            "apple-macbook-pro-14-m1-pro",
            "MacBook Pro od 14 inča, pogled spreda",
            "MacBook Pro od 14 inča, pogled sa desne strane",
        ),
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
        images=photos(
            "asus-zenbook-pro-duo-15",
            "Asus ZenBook sa dva ekrana, pogled spreda",
            "Asus ZenBook sa dva ekrana, pogled sa leve strane",
            "Asus ZenBook sa dva ekrana, pogled sa desne strane",
        ),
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
        images=photos(
            "huawei-matebook-x-pro",
            "Huawei MateBook X Pro, pogled spreda",
            "Huawei MateBook X Pro, pogled sa leve strane",
            "Huawei MateBook X Pro, pogled sa desne strane",
        ),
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
        images=photos(
            "lenovo-yoga-920",
            "Srebrni Lenovo Yoga 920, pogled spreda",
            "Srebrni Lenovo Yoga 920, pogled sa leve strane",
            "Srebrni Lenovo Yoga 920, pogled sa desne strane",
        ),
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
        images=photos(
            "dell-xps-13-9300",
            "Dell XPS 13, pogled spreda",
            "Dell XPS 13, pogled sa leve strane",
            "Dell XPS 13, pogled sa desne strane",
        ),
    ),
]
