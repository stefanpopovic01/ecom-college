"""Headphones and speakers. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    # --- slusalice ---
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
            variant("APMAX-SI", "69990.00", 9, Boja="Svemirski siva"),
        ],
        images=photos(
            "apple-airpods-max",
            "Srebrne AirPods Max slušalice",
            "Svemirski sive AirPods Max slušalice",
            "Svemirski sive AirPods Max slušalice, spoljna strana",
            "Svemirski sive AirPods Max slušalice, jastučići",
        ),
        color_photos={"Srebrna": 1, "Svemirski siva": 2},
    ),
    dict(
        name="Apple AirPods Pro",
        slug="apple-airpods-pro",
        category="slusalice",
        description=(
            "Bubice koje jednim pritiskom utišaju ceo autobus, a drugim propuste zvuk okoline. Tri "
            "veličine umetaka u kutiji."
        ),
        attributes={
            "Brend": "Apple",
            "Tip": "Bubice, bežične",
            "Poništavanje buke": "Da",
            "Baterija": "Do 4,5 h, do 24 h sa futrolom",
            "Povezivanje": "Bluetooth 5.0",
            "Zaštita": "IPX4",
            "Težina": "5,4 g po bubici",
        },
        variants=[
            variant("APPRO", "26990.00", 22, compare_at_price="31990.00", Boja="Bela"),
        ],
        images=photos(
            "apple-airpods-pro",
            "Bele AirPods Pro bubice u otvorenoj futroli",
        ),
    ),
    dict(
        name="Samsung Galaxy Buds2 Pro",
        slug="samsung-galaxy-buds2-pro",
        category="slusalice",
        description=(
            "Male bubice sa bogatim zvukom i pametnim poništavanjem buke, koje se samo stiša kada "
            "počnete da pričate."
        ),
        attributes={
            "Brend": "Samsung",
            "Tip": "Bubice, bežične",
            "Poništavanje buke": "Da",
            "Baterija": "Do 5 h, do 18 h sa futrolom",
            "Povezivanje": "Bluetooth 5.3",
            "Zaštita": "IPX7",
            "Težina": "5,5 g po bubici",
        },
        variants=[
            variant("BUDS2P-LJ", "17990.00", 13, Boja="Ljubičasta"),
            variant("BUDS2P-GR", "17990.00", 20, Boja="Grafit"),
        ],
        images=photos(
            "samsung-galaxy-buds2-pro",
            "Ljubičaste Galaxy Buds2 Pro u otvorenoj futroli",
            "Futrola slušalica Galaxy Buds2 Pro u boji grafita",
        ),
        color_photos={"Ljubičasta": 1, "Grafit": 2},
    ),
    dict(
        name="Bose QuietComfort 25",
        slug="bose-quietcomfort-25",
        category="slusalice",
        description=(
            "Legendarno poništavanje buke za avion, voz i bučnu kancelariju. Sklapaju se u tvrdu "
            "futrolu, a rade i kada se baterija isprazni."
        ),
        attributes={
            "Brend": "Bose",
            "Tip": "Preko ušiju, žične",
            "Poništavanje buke": "Da",
            "Baterija": "1 × AAA, do 35 h",
            "Povezivanje": "3,5 mm",
            "Dužina kabla": "1,4 m",
            "Težina": "196 g",
        },
        variants=[
            variant("QC25-CR", "19990.00", 8, compare_at_price="24990.00", Boja="Crna"),
        ],
        images=photos(
            "bose-quietcomfort-25",
            "Crne Bose QuietComfort 25 slušalice",
            "Bose QuietComfort 25 slušalice sa futrolom i kablom",
        ),
    ),
    dict(
        name="Umi W9",
        slug="umi-w9",
        category="slusalice",
        description=(
            "Bežične bubice sa futrolom koja ih puni preko četiri puta. Otporne su na vodu, pa "
            "podnose i jak pljusak."
        ),
        attributes={
            "Brend": "Umi",
            "Tip": "Bubice, bežične",
            "Poništavanje buke": "Ne",
            "Baterija": "Do 38 h sa futrolom",
            "Povezivanje": "Bluetooth 5.0",
            "Zaštita": "IPX7",
        },
        variants=[
            variant("UMIW9-CR", "4990.00", 26, Boja="Crna"),
        ],
        images=photos(
            "umi-w9",
            "Crne Umi W9 bubice iznad futrole",
        ),
    ),
    dict(
        name="Umi W5s",
        slug="umi-w5s",
        category="slusalice",
        description=(
            "Bubice u futroli od brušenog metala, upadljive i na stolu i u ruci. Uključuju se čim "
            "otvorite poklopac."
        ),
        attributes={
            "Brend": "Umi",
            "Tip": "Bubice, bežične",
            "Poništavanje buke": "Ne",
            "Baterija": "Do 6 h, do 24 h sa futrolom",
            "Povezivanje": "Bluetooth 5.0",
            "Zaštita": "IPX7",
        },
        variants=[
            variant("UMIW5S-PL", "3990.00", 15, compare_at_price="4990.00", Boja="Plava"),
            variant("UMIW5S-ZL", "3990.00", 4, compare_at_price="4990.00", Boja="Zlatna"),
        ],
        images=photos(
            "umi-w5s",
            "Umi W5s bubice u plavoj futroli",
            "Umi W5s bubice u zlatnoj futroli",
        ),
        color_photos={"Plava": 1, "Zlatna": 2},
    ),
    dict(
        name="Amazon Basics studijske slušalice",
        slug="amazon-basics-studijske-slusalice",
        category="slusalice",
        description=(
            "Zatvorene slušalice za snimanje, montažu i pažljivo slušanje. Školjke se okreću za 90 "
            "stepeni, pa možete da slušate i na jedno uho."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Preko ušiju, žične",
            "Poništavanje buke": "Ne",
            "Povezivanje": "3,5 mm, adapter 6,3 mm",
            "Dužina kabla": "3 m",
        },
        variants=[
            variant("AB-STUDIO", "5990.00", 12, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-studijske-slusalice",
            "Crne studijske slušalice, pogled iz ugla",
            "Crne studijske slušalice, pogled spreda",
            "Crne studijske slušalice, jastučići",
        ),
    ),
    dict(
        name="Amazon Basics lagane slušalice",
        slug="amazon-basics-lagane-slusalice",
        category="slusalice",
        description=(
            "Male slušalice za muziku, onlajn nastavu i put. Sklapaju se i zauzimaju malo mesta u "
            "rancu."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Na ušima, žične",
            "Poništavanje buke": "Ne",
            "Povezivanje": "3,5 mm",
        },
        variants=[
            variant("AB-ONEAR", "1490.00", 40, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-lagane-slusalice",
            "Crne lagane slušalice, pogled iz ugla",
            "Crne lagane slušalice, pogled spreda",
        ),
    ),
    dict(
        name="Amazon Basics bežične slušalice za TV",
        slug="amazon-basics-bezicne-slusalice-za-tv",
        category="slusalice",
        description=(
            "Gledajte film do kasno, a da ne probudite nikoga. Odlažu se na stalak koji ih usput i "
            "puni."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Preko ušiju, bežične",
            "Poništavanje buke": "Ne",
            "Povezivanje": "Radio signal, 3,5 mm i činč na stalku",
            "Punjenje": "Stalak za punjenje",
        },
        variants=[
            variant("AB-RFTV", "7990.00", 7, compare_at_price="9490.00", Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-bezicne-slusalice-za-tv",
            "Crne bežične slušalice na stalku za punjenje",
            "Crne bežične slušalice za TV, pogled spreda",
        ),
    ),
    dict(
        name="Amazon Basics sportske bubice",
        slug="amazon-basics-sportske-bubice",
        category="slusalice",
        description=(
            "Kukice iza uha drže bubice na mestu i kada trčite. Komande su na kablu, nadohvat ruke."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Bubice, bežične sa kablom oko vrata",
            "Poništavanje buke": "Ne",
            "Povezivanje": "Bluetooth",
        },
        variants=[
            variant("AB-FIT-ZE", "2490.00", 0, Boja="Crno-zelena"),
        ],
        images=photos(
            "amazon-basics-sportske-bubice",
            "Crno-zelene sportske bubice",
            "Sportska bubica sa kukicom izbliza",
        ),
    ),
    dict(
        name="Amazon Basics bubice sa mikrofonom",
        slug="amazon-basics-bubice-sa-mikrofonom",
        category="slusalice",
        description=(
            "Šarene bubice sa mikrofonom i tasterom za pozive i muziku. Jeftine, a dobre da uvek "
            "stoje u torbi."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Bubice, žične",
            "Poništavanje buke": "Ne",
            "Povezivanje": "3,5 mm",
            "Dužina kabla": "1,18 m",
        },
        variants=[
            variant("AB-INEAR-CV", "990.00", 45, Boja="Crvena"),
            variant("AB-INEAR-ZE", "990.00", 33, Boja="Zelena"),
        ],
        images=photos(
            "amazon-basics-bubice-sa-mikrofonom",
            "Crvene bubice sa mikrofonom",
            "Crvene bubice izbliza",
            "Zelene bubice sa mikrofonom",
            "Zelene bubice izbliza",
        ),
        color_photos={"Crvena": 1, "Zelena": 3},
    ),
    dict(
        name="Amazon Basics bubice sa ravnim kablom",
        slug="amazon-basics-bubice-sa-ravnim-kablom",
        category="slusalice",
        description=(
            "Ravan kabl se ne mrsi u džepu. Meki silikonski umeci dobro prigušuju buku oko Vas."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Bubice, žične",
            "Poništavanje buke": "Ne",
            "Povezivanje": "3,5 mm",
            "Dužina kabla": "1,2 m",
        },
        variants=[
            variant("AB-FLAT-RO", "1290.00", 21, Boja="Roze"),
            variant("AB-FLAT-CR", "1290.00", 36, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-bubice-sa-ravnim-kablom",
            "Roze bubice sa ravnim kablom",
            "Crne bubice sa ravnim kablom",
        ),
        color_photos={"Roze": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics dečije slušalice",
        slug="amazon-basics-decije-slusalice",
        category="slusalice",
        description=(
            "Jačina zvuka je ograničena na 85 decibela da bi čuvala dečiji sluh. Lagane su, vesele i "
            "podešavaju se kako dete raste."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Na ušima, žične",
            "Poništavanje buke": "Ne",
            "Povezivanje": "3,5 mm",
            "Zaštita": "Ograničenje jačine na 85 dB",
        },
        variants=[
            variant("AB-KIDS-PZ", "1690.00", 18, Boja="Plavo-zelena"),
            variant("AB-KIDS-RN", "1690.00", 14, Boja="Roze-narandžasta"),
        ],
        images=photos(
            "amazon-basics-decije-slusalice",
            "Plavo-zelene dečije slušalice, pogled iz ugla",
            "Plavo-zelene dečije slušalice, pogled spreda",
            "Roze-narandžaste dečije slušalice, pogled iz ugla",
            "Roze-narandžaste dečije slušalice, pogled spreda",
        ),
        color_photos={"Plavo-zelena": 1, "Roze-narandžasta": 3},
    ),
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
        images=photos(
            "apple-airpods-3",
            "AirPods bubice u otvorenoj futroli",
            "AirPods bubice izbliza",
        ),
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
        images=photos(
            "beats-flex",
            "Žute Beats Flex slušalice",
        ),
    ),

    # --- zvucnici ---
    dict(
        name="Bose SoundLink Micro",
        slug="bose-soundlink-micro",
        category="zvucnici",
        description=(
            "Zvučnik veličine dlana sa iznenađujuće jakim basom. Silikonska traka ga drži na rancu, "
            "biciklu ili šatoru."
        ),
        attributes={
            "Brend": "Bose",
            "Tip": "Prenosni zvučnik",
            "Baterija": "Do 6 h",
            "Povezivanje": "Bluetooth",
            "Zaštita": "IPX7",
            "Težina": "290 g",
        },
        variants=[
            variant("SLM-PL", "11990.00", 10, Boja="Ponoćno plava"),
            variant("SLM-CR", "11990.00", 14, Boja="Crna"),
            variant("SLM-NA", "11990.00", 6, Boja="Narandžasta"),
        ],
        images=photos(
            "bose-soundlink-micro",
            "Plavi Bose SoundLink Micro, prednja strana",
            "Crni Bose SoundLink Micro, prednja strana",
            "Narandžasti Bose SoundLink Micro, prednja strana",
            "Plavi Bose SoundLink Micro, traka na zadnjoj strani",
            "Narandžasti Bose SoundLink Micro, traka na zadnjoj strani",
            "Bose SoundLink Micro, pogled sa strane",
        ),
        color_photos={"Ponoćno plava": 1, "Crna": 2, "Narandžasta": 3},
    ),
    dict(
        name="Bose SoundLink Mini",
        slug="bose-soundlink-mini",
        category="zvucnici",
        description=(
            "Aluminijumsko kućište i pun zvuk koji lako ispuni dnevnu sobu. Klasik među prenosnim "
            "zvučnicima."
        ),
        attributes={
            "Brend": "Bose",
            "Tip": "Prenosni zvučnik",
            "Baterija": "Do 7 h",
            "Povezivanje": "Bluetooth, 3,5 mm",
            "Materijal": "Aluminijum",
            "Težina": "670 g",
        },
        variants=[
            variant("SLMINI-SR", "15990.00", 5, compare_at_price="18990.00", Boja="Srebrna"),
        ],
        images=photos(
            "bose-soundlink-mini",
            "Srebrni Bose SoundLink Mini, pogled iz ugla",
        ),
    ),
    dict(
        name="Amazon Basics retro zvučnik",
        slug="amazon-basics-retro-zvucnik",
        category="zvucnici",
        description=(
            "Kućište u boji drveta, zlatna mrežica i pravi točkići za jačinu, bas i visoke tonove. "
            "Lep komad nameštaja koji i odlično svira."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kućni zvučnik",
            "Snaga": "40 W",
            "Napajanje": "Utičnica",
            "Povezivanje": "Bluetooth, 3,5 mm",
        },
        variants=[
            variant("AB-RETRO", "12990.00", 7, Boja="Braon"),
        ],
        images=photos(
            "amazon-basics-retro-zvucnik",
            "Retro zvučnik sa zlatnom mrežicom, pogled iz ugla",
            "Retro zvučnik, pogled spreda",
            "Retro zvučnik, zadnja strana",
        ),
    ),
    dict(
        name="Amazon Basics zvučnici za policu",
        slug="amazon-basics-zvucnici-za-policu",
        category="zvucnici",
        description=(
            "Par aktivnih zvučnika kojima ne treba pojačalo. Povežite televizor, gramofon ili računar "
            "i uživajte u pravom stereo zvuku."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kućni zvučnici, par",
            "Snaga": "40 W",
            "Napajanje": "Utičnica",
            "Povezivanje": "Činč, 3,5 mm",
        },
        variants=[
            variant("AB-SHELF", "13990.00", 6, compare_at_price="15990.00", Boja="Crno-braon"),
        ],
        images=photos(
            "amazon-basics-zvucnici-za-policu",
            "Zvučnici za policu, jedan bez mrežice",
            "Zvučnici za policu sa mrežicama",
            "Zvučnici za policu, priključci na zadnjoj strani",
        ),
    ),
    dict(
        name="Amazon Basics Micro zvučnik",
        slug="amazon-basics-micro-zvucnik",
        category="zvucnici",
        description=(
            "Okrugao zvučnik koji staje u džep i svira do 10 sati. U kutiji su kabl i torbica za "
            "nošenje."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosni zvučnik",
            "Snaga": "3 W",
            "Baterija": "Do 10 h",
            "Povezivanje": "Bluetooth, 3,5 mm",
        },
        variants=[
            variant("AB-MICRO-PL", "2490.00", 16, Boja="Plava"),
            variant("AB-MICRO-CV", "2490.00", 13, Boja="Crvena"),
            variant("AB-MICRO-CR", "2490.00", 28, Boja="Crna"),
            variant("AB-MICRO-BE", "2490.00", 9, Boja="Bela"),
            variant("AB-MICRO-SI", "2490.00", 0, Boja="Siva"),
        ],
        images=photos(
            "amazon-basics-micro-zvucnik",
            "Plavi Micro zvučnik",
            "Crveni Micro zvučnik",
            "Crni Micro zvučnik",
            "Beli Micro zvučnik",
            "Sivi Micro zvučnik",
            "Plavi Micro zvučnik, pogled odozgo",
        ),
        color_photos={"Plava": 1, "Crvena": 2, "Crna": 3, "Bela": 4, "Siva": 5},
    ),
    dict(
        name="Amazon Basics Mini zvučnik",
        slug="amazon-basics-mini-zvucnik",
        category="zvucnici",
        description=(
            "Četvrtast, čvrst i dovoljno mali za radni sto ili plažu. Tasteri na vrhu služe za jačinu "
            "i javljanje na poziv."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosni zvučnik",
            "Povezivanje": "Bluetooth, 3,5 mm",
            "Punjenje": "Micro USB",
        },
        variants=[
            variant("AB-MINI-CV", "1990.00", 17, compare_at_price="2490.00", Boja="Crvena"),
            variant("AB-MINI-PL", "1990.00", 22, compare_at_price="2490.00", Boja="Plava"),
            variant("AB-MINI-SI", "1990.00", 15, compare_at_price="2490.00", Boja="Siva"),
        ],
        images=photos(
            "amazon-basics-mini-zvucnik",
            "Crveni Mini zvučnik",
            "Plavi Mini zvučnik",
            "Sivi Mini zvučnik",
        ),
        color_photos={"Crvena": 1, "Plava": 2, "Siva": 3},
    ),
    dict(
        name="Amazon Basics bežični zvučnik 2 × 3 W",
        slug="amazon-basics-bezicni-zvucnik-6w",
        category="zvucnici",
        description=(
            "Dva zvučnika u jednom kućištu za jači i širi zvuk. Ugrađeni mikrofon služi za razgovore "
            "bez telefona u ruci."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosni zvučnik",
            "Snaga": "2 × 3 W",
            "Povezivanje": "Bluetooth, 3,5 mm",
            "Punjenje": "Micro USB",
        },
        variants=[
            variant("AB-DUAL-CV", "2990.00", 11, Boja="Crvena"),
            variant("AB-DUAL-CR", "2990.00", 24, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-bezicni-zvucnik-6w",
            "Crveni bežični zvučnik",
            "Crni bežični zvučnik",
        ),
        color_photos={"Crvena": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics vodootporni zvučnik 5 W",
        slug="amazon-basics-vodootporni-zvucnik-5w",
        category="zvucnici",
        description=(
            "Zaobljeno kućište otporno na prskanje, za bazen, terasu i izlete. Dovoljno lagan da ide "
            "svuda sa Vama."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosni zvučnik",
            "Snaga": "5 W",
            "Povezivanje": "Bluetooth",
            "Zaštita": "IPX5",
        },
        variants=[
            variant("AB-OUT5-PL", "3490.00", 14, Boja="Plava"),
            variant("AB-OUT5-CR", "3490.00", 19, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-vodootporni-zvucnik-5w",
            "Plavi vodootporni zvučnik",
            "Crni vodootporni zvučnik",
            "Plavi vodootporni zvučnik, tasteri",
            "Crni vodootporni zvučnik, tasteri",
        ),
        color_photos={"Plava": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics vodootporni zvučnik 15 W",
        slug="amazon-basics-vodootporni-zvucnik-15w",
        category="zvucnici",
        description=(
            "Za kampovanje i gradilište: ojačane ivice, ručka za nošenje i dovoljno snage za otvoren "
            "prostor."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosni zvučnik",
            "Snaga": "15 W",
            "Povezivanje": "Bluetooth",
            "Zaštita": "IPX5",
        },
        variants=[
            variant("AB-OUT15-CV", "5490.00", 9, compare_at_price="6490.00", Boja="Crvena"),
        ],
        images=photos(
            "amazon-basics-vodootporni-zvucnik-15w",
            "Crveni vodootporni zvučnik sa ručkom",
            "Crveni vodootporni zvučnik, pogled odozgo",
        ),
    ),
    dict(
        name="Amazon Basics zvučnik za tuš",
        slug="amazon-basics-zvucnik-za-tus",
        category="zvucnici",
        description=(
            "Vakuum držač ga čvrsto drži na pločicama, a voda mu ne smeta. Na poziv se javljate "
            "jednim dodirom."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosni zvučnik",
            "Snaga": "5 W",
            "Baterija": "Do 4 h",
            "Povezivanje": "Bluetooth 4.2",
            "Punjenje": "Micro USB",
        },
        variants=[
            variant("AB-SHOWER-PL", "2290.00", 18, Boja="Plava"),
            variant("AB-SHOWER-CR", "2290.00", 12, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-zvucnik-za-tus",
            "Plavi zvučnik za tuš",
            "Crni zvučnik za tuš",
            "Plavi zvučnik za tuš, zadnja strana",
            "Crni zvučnik za tuš, zadnja strana",
        ),
        color_photos={"Plava": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics zvučnici za računar",
        slug="amazon-basics-zvucnici-za-racunar",
        category="zvucnici",
        description=(
            "Par zvučnika za radni sto sa jednim točkićem za sve. Priključak za slušalice je na "
            "prednjoj strani, pa ne morate iza računara."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Zvučnici za računar, par",
            "Snaga": "10 W",
            "Napajanje": "Utičnica",
            "Povezivanje": "3,5 mm",
        },
        variants=[
            variant("AB-PCSPK", "2990.00", 20, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-zvucnici-za-racunar",
            "Crni zvučnici za računar",
            "Zvučnik sa točkićem za jačinu",
            "Zvučnici za računar, zadnja strana",
        ),
    ),
    dict(
        name="Mighty Rock 6110",
        slug="mighty-rock-6110",
        category="zvucnici",
        description=(
            "Izduženi zvučnik koji može da stoji uspravno ili da leži. Baterija traje celu žurku, a "
            "pogodan je i za put."
        ),
        attributes={
            "Brend": "Mighty Rock",
            "Tip": "Prenosni zvučnik",
            "Snaga": "16 W",
            "Baterija": "Do 12 h",
            "Povezivanje": "Bluetooth, 3,5 mm",
        },
        variants=[
            variant("MR6110", "5990.00", 11, Boja="Crna"),
        ],
        images=photos(
            "mighty-rock-6110",
            "Crni zvučnik Mighty Rock 6110",
        ),
    ),
    dict(
        name="Mighty Rock Touch",
        slug="mighty-rock-touch",
        category="zvucnici",
        description=(
            "Tasteri na dodir svetle samo kada su potrebni, a telefon se povezuje prislanjanjem uz "
            "zvučnik."
        ),
        attributes={
            "Brend": "Mighty Rock",
            "Tip": "Prenosni zvučnik",
            "Povezivanje": "Bluetooth, NFC, 3,5 mm",
        },
        variants=[
            variant("MRTOUCH", "6490.00", 3, Boja="Crna"),
        ],
        images=photos(
            "mighty-rock-touch",
            "Crni zvučnik Mighty Rock Touch",
        ),
    ),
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
        images=photos(
            "amazon-echo-plus",
            "Sivi zvučnik Amazon Echo Plus",
            "Amazon Echo Plus, pogled odozgo",
        ),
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
        images=photos(
            "apple-homepod-mini",
            "Tamnosivi HomePod mini",
        ),
    ),
]
