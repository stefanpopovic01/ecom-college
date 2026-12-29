"""Smart watches and fitness bands. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    dict(
        name="Apple Watch Ultra",
        slug="apple-watch-ultra",
        category="pametni-satovi",
        description=(
            "Najizdržljiviji Apple Watch, sa kućištem od titanijuma i veoma svetlim ekranom. Za "
            "planinarenje, ronjenje i duge trke."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "OLED, 2000 nita",
            "Baterija": "Do 36 h",
            "Materijal": "Titanijum",
            "Vodootpornost": "100 m",
            "GPS": "Da, dvofrekventni",
            "Kompatibilnost": "iPhone",
            "Težina": "61 g",
        },
        variants=[
            variant("AWU-49", "89990.00", 6, Boja="Titanijum", Veličina="49 mm"),
        ],
        images=photos(
            "apple-watch-ultra",
            "Apple Watch Ultra od titanijuma, prednja strana",
        ),
    ),
    dict(
        name="Apple Watch Nike Series 3",
        slug="apple-watch-nike",
        category="pametni-satovi",
        description=(
            "Lagan sat za trčanje sa narukvicom koja propušta vazduh. Meri puls, tempo i razdaljinu i "
            "bez telefona u džepu."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "OLED",
            "Baterija": "Do 18 h",
            "Vodootpornost": "50 m",
            "GPS": "Da",
            "Kompatibilnost": "iPhone",
            "Težina": "32 g",
        },
        variants=[
            variant("AWN3-38", "17990.00", 7, compare_at_price="21990.00", Boja="Crna", Veličina="38 mm"),
            variant("AWN3-42", "19990.00", 5, compare_at_price="23990.00", Boja="Crna", Veličina="42 mm"),
        ],
        images=photos(
            "apple-watch-nike",
            "Crni Apple Watch Nike sa sportskom narukvicom",
        ),
    ),
    dict(
        name="Garmin Forerunner 35",
        slug="garmin-forerunner-35",
        category="pametni-satovi",
        description=(
            "Jednostavan sat za trkače: GPS, puls sa zgloba i ekran koji se odlično vidi na suncu."
        ),
        attributes={
            "Brend": "Garmin",
            "Ekran": "0,93\" × 0,93\", 128 × 128",
            "Baterija": "Do 9 dana, do 13 h sa GPS-om",
            "Vodootpornost": "50 m",
            "GPS": "Da",
            "Kompatibilnost": "Android, iPhone",
            "Težina": "37 g",
        },
        variants=[
            variant("FR35-ZE", "14990.00", 9, Boja="Neon zelena"),
        ],
        images=photos(
            "garmin-forerunner-35",
            "Neon zeleni Garmin Forerunner 35",
        ),
    ),
    dict(
        name="Xiaomi Mi Smart Band 4",
        slug="xiaomi-mi-smart-band-4",
        category="pametni-satovi",
        description=(
            "Narukvica koja broji korake, prati san i prikazuje poruke, a puni se samo dva puta "
            "mesečno."
        ),
        attributes={
            "Brend": "Xiaomi",
            "Ekran": "0,95\" AMOLED, 240 × 120",
            "Baterija": "Do 20 dana",
            "Vodootpornost": "50 m",
            "GPS": "Preko telefona",
            "Povezivanje": "Bluetooth 5.0",
            "Kompatibilnost": "Android, iPhone",
            "Težina": "22 g",
        },
        variants=[
            variant("MIB4-PL", "3490.00", 24, compare_at_price="4290.00", Boja="Plava"),
            variant("MIB4-LJ", "3490.00", 17, compare_at_price="4290.00", Boja="Ljubičasta"),
            variant("MIB4-CR", "3490.00", 38, compare_at_price="4290.00", Boja="Crna"),
        ],
        images=photos(
            "xiaomi-mi-smart-band-4",
            "Plava narukvica Mi Smart Band 4",
            "Ljubičasta narukvica Mi Smart Band 4",
            "Crna narukvica Mi Smart Band 4, ekran",
        ),
        color_photos={"Plava": 1, "Ljubičasta": 2, "Crna": 3},
    ),
    dict(
        name="Samsung Galaxy Fit2",
        slug="samsung-galaxy-fit2",
        category="pametni-satovi",
        description=(
            "Tanka i lagana narukvica koju brzo zaboravite na ruci. Sama prepoznaje šetnju, trčanje i "
            "plivanje."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "1,1\" AMOLED, 294 × 126",
            "Baterija": "Do 15 dana",
            "Vodootpornost": "50 m",
            "GPS": "Preko telefona",
            "Povezivanje": "Bluetooth 5.1",
            "Kompatibilnost": "Android, iPhone",
            "Težina": "21 g",
        },
        variants=[
            variant("FIT2-CR", "4990.00", 19, Boja="Crna"),
        ],
        images=photos(
            "samsung-galaxy-fit2",
            "Crna narukvica Samsung Galaxy Fit2",
        ),
    ),
    dict(
        name="Amazfit Stratos 3",
        slug="amazfit-stratos-3",
        category="pametni-satovi",
        description=(
            "Sportski sat sa 19 vrsta treninga, ugrađenim GPS-om i mestom za muziku, pa telefon može "
            "da ostane kod kuće."
        ),
        attributes={
            "Brend": "Amazfit",
            "Ekran": "1,34\", 320 × 320",
            "Baterija": "Do 14 dana",
            "Vodootpornost": "50 m",
            "GPS": "Da",
            "Povezivanje": "Bluetooth, Wi-Fi",
            "Kompatibilnost": "Android, iPhone",
            "Težina": "60 g",
        },
        variants=[
            variant("STRATOS3", "15990.00", 8, compare_at_price="19990.00", Boja="Crna", Veličina="49 mm"),
        ],
        images=photos(
            "amazfit-stratos-3",
            "Crni Amazfit Stratos 3, prednja strana",
            "Amazfit Stratos 3 sa otvorenom narukvicom",
        ),
    ),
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
        images=photos(
            "apple-watch-series-4",
            "Zlatni Apple Watch, prednja strana",
            "Zlatni Apple Watch, pogled iz ugla",
        ),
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
        images=photos(
            "garmin-venu-3",
            "Garmin Venu 3 sa prikazom vremena",
            "Garmin Venu 3 sa prikazom pulsa i koraka",
        ),
    ),
]
