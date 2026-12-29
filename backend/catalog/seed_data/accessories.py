"""Everything that goes with a device. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    # --- misevi-i-tastature ---
    dict(
        name="Logitech MX Master 3S",
        slug="logitech-mx-master-3s",
        category="misevi-i-tastature",
        description=(
            "Miš za ozbiljan rad: skoro nečujan klik, točkić koji preleti hiljadu redova u sekundi i "
            "senzor koji radi i na staklu."
        ),
        attributes={
            "Brend": "Logitech",
            "Tip": "Miš, bežični",
            "Rezolucija senzora": "8.000 DPI",
            "Baterija": "Do 70 dana",
            "Punjenje": "USB-C",
            "Povezivanje": "Bluetooth, USB prijemnik",
            "Težina": "141 g",
        },
        variants=[
            variant("MXM3S-GR", "11990.00", 18, compare_at_price="13490.00", Boja="Grafit"),
        ],
        images=photos(
            "logitech-mx-master-3s",
            "Logitech MX Master 3S, pogled iz ugla",
            "Logitech MX Master 3S, bočni točkić",
            "Logitech MX Master 3S, pogled otpozadi",
            "Logitech MX Master 3S, pogled sa strane",
        ),
    ),
    dict(
        name="Amazon Basics ergonomski miš",
        slug="amazon-basics-ergonomski-mis",
        category="misevi-i-tastature",
        description=(
            "Oslonac za palac i oblik koji prati šaku. Pet brzina kursora birate jednim tasterom."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Miš, bežični",
            "Rezolucija senzora": "3.600 DPI",
            "Povezivanje": "USB prijemnik",
        },
        variants=[
            variant("AB-ERGO-CR", "1990.00", 31, Boja="Crna"),
            variant("AB-ERGO-CV", "1990.00", 18, Boja="Crvena"),
            variant("AB-ERGO-SR", "1990.00", 12, Boja="Srebrna"),
        ],
        images=photos(
            "amazon-basics-ergonomski-mis",
            "Crni ergonomski miš",
            "Crveni ergonomski miš",
            "Srebrni ergonomski miš",
            "Crveni ergonomski miš, pogled odozgo",
            "Ergonomski miš, donja strana",
        ),
        color_photos={"Crna": 1, "Crvena": 2, "Srebrna": 3},
    ),
    dict(
        name="Amazon Basics bežični miš",
        slug="amazon-basics-bezicni-mis",
        category="misevi-i-tastature",
        description=(
            "Mali miš za laptop i torbu. Prijemnik se čuva u samom mišu, pa ga nećete izgubiti."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Miš, bežični",
            "Povezivanje": "USB prijemnik",
        },
        variants=[
            variant("AB-WM-PL", "1290.00", 26, Boja="Plava"),
            variant("AB-WM-LJ", "1290.00", 20, Boja="Ljubičasta"),
            variant("AB-WM-SR", "1290.00", 35, Boja="Srebrna"),
        ],
        images=photos(
            "amazon-basics-bezicni-mis",
            "Plavi bežični miš",
            "Ljubičasti bežični miš",
            "Srebrni bežični miš",
            "Plavi bežični miš, pogled odozgo",
            "Ljubičasti bežični miš, pogled odozgo",
        ),
        color_photos={"Plava": 1, "Ljubičasta": 2, "Srebrna": 3},
    ),
    dict(
        name="Amazon Basics miš sa kuglicom",
        slug="amazon-basics-mis-sa-kuglicom",
        category="misevi-i-tastature",
        description=(
            "Kursor pomerate palcem, a ruka miruje. Prija kada zglob boli od običnog miša ili kada na "
            "stolu nema mesta."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Miš sa kuglicom, bežični",
            "Povezivanje": "USB prijemnik",
        },
        variants=[
            variant("AB-TRACK", "3990.00", 8, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-mis-sa-kuglicom",
            "Crni miš sa crvenom kuglicom",
            "Miš sa kuglicom, pogled odozgo",
            "Miš sa kuglicom i USB prijemnikom",
        ),
    ),
    dict(
        name="Amazon Basics vertikalni miš",
        slug="amazon-basics-vertikalni-mis",
        category="misevi-i-tastature",
        description=(
            "Ruka stoji kao pri rukovanju, pa se podlaktica manje zamara. Potrebno je dan ili dva da "
            "se naviknete."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Vertikalni miš, bežični",
            "Povezivanje": "USB prijemnik",
        },
        variants=[
            variant("AB-VERT", "2790.00", 14, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-vertikalni-mis",
            "Crni vertikalni miš sa USB prijemnikom",
            "Vertikalni miš, pogled sa strane",
            "Vertikalni miš, pogled odozgo",
        ),
    ),
    dict(
        name="Amazon Basics bežična tastatura",
        slug="amazon-basics-bezicna-tastatura",
        category="misevi-i-tastature",
        description=(
            "Tihi tasteri i numerički deo u kompaktnom kućištu. Radi čim priključite prijemnik."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Tastatura, bežična",
            "Baterija": "2 × AAA",
            "Povezivanje": "USB prijemnik",
        },
        variants=[
            variant("AB-WKB", "2490.00", 21, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-bezicna-tastatura",
            "Crna bežična tastatura, pogled odozgo",
            "Crna bežična tastatura, pogled iz ugla",
        ),
    ),
    dict(
        name="Amazon Basics tastatura i miš",
        slug="amazon-basics-tastatura-i-mis",
        category="misevi-i-tastature",
        description=(
            "Komplet za kancelariju na jednom USB prijemniku. Deset tastera služi za muziku, jačinu i "
            "internet."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Tastatura i miš, bežični",
            "Povezivanje": "USB prijemnik",
            "Dimenzije": "45,7 × 17,8 cm",
        },
        variants=[
            variant("AB-COMBO", "3490.00", 27, compare_at_price="3990.00", Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-tastatura-i-mis",
            "Crna bežična tastatura i miš",
            "Crni bežični miš iz kompleta",
        ),
    ),
    dict(
        name="Amazon Basics tastatura sa tačpedom",
        slug="amazon-basics-tastatura-sa-tacpedom",
        category="misevi-i-tastature",
        description=(
            "Tastatura i miš u jednom, za televizor i kauč. Tačped razume i pokrete sa dva prsta."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Tastatura sa tačpedom, bežična",
            "Povezivanje": "USB prijemnik",
            "Kompatibilnost": "Smart TV, PC",
        },
        variants=[
            variant("AB-TPKB", "3790.00", 9, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-tastatura-sa-tacpedom",
            "Crna tastatura sa tačpedom, pogled odozgo",
            "Crna tastatura sa tačpedom, pogled iz ugla",
        ),
    ),

    # --- punjaci-i-baterije ---
    dict(
        name="Amazon Basics eksterna baterija 6.700 mAh",
        slug="amazon-basics-eksterna-baterija-6700",
        category="punjaci-i-baterije",
        description=(
            "Dva puna punjenja telefona u metalnom kućištu koje staje u džep. Četiri lampice pokazuju "
            "koliko je ostalo."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosna baterija",
            "Kapacitet": "6.700 mAh",
            "Punjenje": "2 A, USB-A",
            "Težina": "123 g",
        },
        variants=[
            variant("AB-PB67-PL", "2490.00", 23, Boja="Plava"),
            variant("AB-PB67-ZL", "2490.00", 16, Boja="Zlatna"),
            variant("AB-PB67-SR", "2490.00", 29, Boja="Srebrna"),
            variant("AB-PB67-BE", "2490.00", 11, Boja="Bela"),
        ],
        images=photos(
            "amazon-basics-eksterna-baterija-6700",
            "Plava eksterna baterija od 6.700 mAh",
            "Zlatna eksterna baterija od 6.700 mAh",
            "Srebrna eksterna baterija od 6.700 mAh",
            "Bela eksterna baterija od 6.700 mAh",
        ),
        color_photos={"Plava": 1, "Zlatna": 2, "Srebrna": 3, "Bela": 4},
    ),
    dict(
        name="Amazon Basics eksterna baterija 3.350 mAh",
        slug="amazon-basics-eksterna-baterija-3350",
        category="punjaci-i-baterije",
        description=(
            "Staje i u najmanji džep, a dovoljna je za jedno puno punjenje telefona."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Prenosna baterija",
            "Kapacitet": "3.350 mAh",
            "Punjenje": "2 A, USB-A",
            "Težina": "70 g",
        },
        variants=[
            variant("AB-PB33-CV", "1690.00", 19, Boja="Crvena"),
            variant("AB-PB33-PL", "1690.00", 25, Boja="Plava"),
            variant("AB-PB33-CR", "1690.00", 32, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-eksterna-baterija-3350",
            "Crvena eksterna baterija od 3.350 mAh",
            "Plava eksterna baterija od 3.350 mAh",
            "Crna eksterna baterija od 3.350 mAh",
        ),
        color_photos={"Crvena": 1, "Plava": 2, "Crna": 3},
    ),
    dict(
        name="Amazon Basics USB-C punjač 65 W",
        slug="amazon-basics-usb-c-punjac-65w",
        category="punjaci-i-baterije",
        description=(
            "Jedan punjač za laptop, tablet i telefon. Sam prepoznaje uređaj i daje mu tačno onoliko "
            "snage koliko treba."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Punjač",
            "Snaga": "65 W",
            "Priključci": "1 × USB-C",
            "Punjenje": "Power Delivery 3.0",
        },
        variants=[
            variant("AB-CH65", "3990.00", 17, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-usb-c-punjac-65w",
            "Crni USB-C punjač od 65 W",
            "Crni USB-C punjač od 65 W sa evropskim utikačem",
            "USB-C priključak na punjaču",
        ),
    ),
    dict(
        name="Amazon Basics punjač sa 5 priključaka",
        slug="amazon-basics-punjac-sa-5-prikljucaka",
        category="punjaci-i-baterije",
        description=(
            "Puni pet uređaja sa jedne utičnice. Dovoljan za celu porodicu na putovanju."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Punjač",
            "Snaga": "60 W",
            "Priključci": "1 × USB-C, 4 × USB-A",
        },
        variants=[
            variant("AB-CH60", "3490.00", 14, compare_at_price="4290.00", Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-punjac-sa-5-prikljucaka",
            "Crni punjač sa pet USB priključaka",
        ),
    ),
    dict(
        name="Amazon Basics bežični punjač",
        slug="amazon-basics-bezicni-punjac",
        category="punjaci-i-baterije",
        description=(
            "Tanka podloga na koju samo spustite telefon. Lampica javlja da je punjenje počelo."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Punjač",
            "Snaga": "5 W",
            "Punjenje": "Bežično, Qi",
            "Povezivanje": "USB kabl",
        },
        variants=[
            variant("AB-QI", "1990.00", 28, Boja="Bela"),
        ],
        images=photos(
            "amazon-basics-bezicni-punjac",
            "Bela okrugla podloga za bežično punjenje",
        ),
    ),
    dict(
        name="Apple MagSafe baterija",
        slug="apple-magsafe-baterija",
        category="punjaci-i-baterije",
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
        images=photos(
            "apple-magsafe-baterija",
            "MagSafe baterija, strana sa magnetom",
            "MagSafe baterija, spoljna strana",
        ),
    ),
    dict(
        name="Apple punjač sa Lightning kablom",
        slug="apple-punjac-sa-lightning-kablom",
        category="punjaci-i-baterije",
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
        images=photos(
            "apple-punjac-sa-lightning-kablom",
            "Beli punjač i Lightning kabl",
        ),
    ),
    dict(
        name="Podloga za bežično punjenje",
        slug="podloga-za-bezicno-punjenje",
        category="punjaci-i-baterije",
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
        images=photos(
            "podloga-za-bezicno-punjenje",
            "Bela podloga za bežično punjenje sa kablom",
        ),
    ),

    # --- memorija-i-povezivanje ---
    dict(
        name="Amazon Basics USB-C kabl",
        slug="amazon-basics-usb-c-kabl",
        category="memorija-i-povezivanje",
        description=(
            "Pletena obloga koja se ne lomi kod priključka. Puni laptop i telefon i brzo prenosi "
            "fajlove."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kabl",
            "Brzina": "Do 10 Gb/s",
            "Povezivanje": "USB-C na USB-C",
            "Dužina kabla": "0,9 m",
        },
        variants=[
            variant("AB-CC-CV", "1290.00", 34, Boja="Crvena"),
            variant("AB-CC-CR", "1290.00", 52, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-usb-c-kabl",
            "Crveni USB-C kabl",
            "Crveni USB-C kabl, priključci izbliza",
            "Crni USB-C kabl",
        ),
        color_photos={"Crvena": 1, "Crna": 3},
    ),
    dict(
        name="Amazon Basics Lightning kabl",
        slug="amazon-basics-lightning-kabl",
        category="memorija-i-povezivanje",
        description=(
            "Pleteni kabl sa Apple sertifikatom za iPhone i iPad. Traje mnogo duže od običnog."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kabl",
            "Povezivanje": "USB-A na Lightning",
            "Materijal": "Pleteni najlon",
        },
        variants=[
            variant("AB-LGT-RO-1", "1190.00", 30, Boja="Roze", Dužina="0,9 m"),
            variant("AB-LGT-RO-2", "1390.00", 21, Boja="Roze", Dužina="1,8 m"),
            variant("AB-LGT-SR-1", "1190.00", 44, Boja="Srebrna", Dužina="0,9 m"),
            variant("AB-LGT-SR-2", "1390.00", 26, Boja="Srebrna", Dužina="1,8 m"),
        ],
        images=photos(
            "amazon-basics-lightning-kabl",
            "Roze Lightning kabl",
            "Srebrni Lightning kabl",
        ),
        color_photos={"Roze": 1, "Srebrna": 2},
    ),
    dict(
        name="Amazon Basics USB-C na Lightning kabl",
        slug="amazon-basics-usb-c-na-lightning-kabl",
        category="memorija-i-povezivanje",
        description=(
            "Uz punjač od 18 W ili jači puni iPhone do pola za oko 30 minuta."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kabl",
            "Brzina": "Do 480 Mb/s",
            "Povezivanje": "USB-C na Lightning",
            "Materijal": "Pleteni najlon",
        },
        variants=[
            variant("AB-CL-1", "1590.00", 37, Boja="Tamnosiva", Dužina="0,9 m"),
            variant("AB-CL-2", "1890.00", 3, Boja="Tamnosiva", Dužina="1,8 m"),
        ],
        images=photos(
            "amazon-basics-usb-c-na-lightning-kabl",
            "Tamnosivi USB-C na Lightning kabl",
        ),
    ),
    dict(
        name="Amazon Basics USB-C hab",
        slug="amazon-basics-usb-c-hab",
        category="memorija-i-povezivanje",
        description=(
            "Jedan USB-C priključak pretvara u četiri obična USB priključka. Kućište je od "
            "aluminijuma, a na stolu stoji pod uglom."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "USB hab",
            "Priključci": "4 × USB-A 3.1",
            "Brzina": "Do 5 Gb/s",
            "Povezivanje": "USB-C",
            "Materijal": "Aluminijum",
        },
        variants=[
            variant("AB-HUB4-SR", "2490.00", 19, Boja="Srebrna"),
            variant("AB-HUB4-CR", "2490.00", 22, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-usb-c-hab",
            "Srebrni USB-C hab",
            "Crni USB-C hab",
            "Srebrni USB-C hab sa trakama za lepljenje",
            "Crni USB-C hab sa trakama za lepljenje",
        ),
        color_photos={"Srebrna": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics USB hab sa mrežnim priključkom",
        slug="amazon-basics-usb-hab-sa-mreznim-prikljuckom",
        category="memorija-i-povezivanje",
        description=(
            "Vraća laptopu mrežni kabl i tri USB priključka. Bez podešavanja, samo priključite."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "USB hab",
            "Priključci": "3 × USB-A 3.0, 1 × LAN",
            "Brzina": "Do 1 Gb/s mreža, do 5 Gb/s USB",
            "Povezivanje": "USB-A",
            "Materijal": "Aluminijum",
        },
        variants=[
            variant("AB-HUBLAN", "2790.00", 13, Boja="Srebrna"),
        ],
        images=photos(
            "amazon-basics-usb-hab-sa-mreznim-prikljuckom",
            "Srebrni USB hab sa mrežnim priključkom",
        ),
    ),
    dict(
        name="Eono USB memorija",
        slug="eono-usb-memorija",
        category="memorija-i-povezivanje",
        description=(
            "Mala i brza USB memorija sa poklopcem. Veća verzija prima ceo filmski vikend."
        ),
        attributes={
            "Brend": "Eono",
            "Tip": "USB memorija",
            "Povezivanje": "USB 3.0",
        },
        variants=[
            variant("EONO-USB-32", "790.00", 60, Memorija="32 GB"),
            variant("EONO-USB-64", "1190.00", 48, Memorija="64 GB"),
            variant("EONO-USB-128", "1890.00", 25, Memorija="128 GB"),
            variant("EONO-USB-256", "2990.00", 12, Memorija="256 GB"),
        ],
        images=photos(
            "eono-usb-memorija",
            "Crna Eono USB memorija sa poklopcem",
        ),
    ),
    dict(
        name="Eono microSD kartica",
        slug="eono-microsd-kartica",
        category="memorija-i-povezivanje",
        description=(
            "Za telefon, kameru, dron i Nintendo Switch. Snima 4K video bez prekida, a ne plaši se "
            "vode ni pada."
        ),
        attributes={
            "Brend": "Eono",
            "Tip": "Memorijska kartica",
            "Kapacitet": "64 GB",
            "Brzina": "Do 100 MB/s čitanje, U3, V30, A1",
            "Povezivanje": "microSDXC, adapter za SD",
        },
        variants=[
            variant("EONO-SD-64", "1390.00", 43, compare_at_price="1690.00"),
        ],
        images=photos(
            "eono-microsd-kartica",
            "Eono microSD kartica od 64 GB",
            "Eono microSD kartica sa SD adapterom",
        ),
    ),
    dict(
        name="Amazon Basics eksterni DVD uređaj",
        slug="amazon-basics-eksterni-dvd-uredjaj",
        category="memorija-i-povezivanje",
        description=(
            "Za laptopove bez čitača diskova. Napaja se preko USB kabla, pa mu ne treba utičnica."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "DVD uređaj",
            "Brzina": "8× DVD",
            "Napajanje": "USB",
            "Povezivanje": "USB 2.0",
        },
        variants=[
            variant("AB-DVD", "3490.00", 7, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-eksterni-dvd-uredjaj",
            "Crni eksterni DVD uređaj sa kablom",
            "Crni eksterni DVD uređaj, pogled odozgo",
            "Eksterni DVD uređaj, prednja strana",
        ),
    ),
    dict(
        name="TP-Link TL-WR841N",
        slug="tp-link-tl-wr841n",
        category="memorija-i-povezivanje",
        description=(
            "Jednostavan ruter za stan ili manju kancelariju. Podešavanje kroz pregledač traje "
            "nekoliko minuta."
        ),
        attributes={
            "Brend": "TP-Link",
            "Tip": "Ruter",
            "Brzina": "Do 300 Mb/s, 2,4 GHz",
            "Priključci": "4 × LAN, 1 × WAN",
        },
        variants=[
            variant("TLWR841N", "2290.00", 33, Boja="Bela"),
        ],
        images=photos(
            "tp-link-tl-wr841n",
            "Beli TP-Link ruter sa dve antene",
        ),
    ),

    # --- torbe-i-stalci ---
    dict(
        name="Amazon Basics stalak za laptop",
        slug="amazon-basics-stalak-za-laptop",
        category="torbe-i-stalci",
        description=(
            "Podiže ekran u visinu očiju i pušta vazduh ispod laptopa. Izrađen od jednog komada "
            "aluminijuma."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stalak za laptop",
            "Dimenzije": "Podiže ekran za 15,5 cm",
            "Materijal": "Aluminijum",
            "Težina": "2 kg",
        },
        variants=[
            variant("AB-LSTAND", "4490.00", 12, Boja="Srebrna"),
        ],
        images=photos(
            "amazon-basics-stalak-za-laptop",
            "Srebrni stalak za laptop, pogled spreda",
            "Srebrni stalak za laptop, pogled sa strane",
        ),
    ),
    dict(
        name="Amazon Basics stalak za laptop sa ventilatorima",
        slug="amazon-basics-stalak-za-laptop-sa-ventilatorima",
        category="torbe-i-stalci",
        description=(
            "Podesive nožice i dva ventilatora, za krevet, kauč ili sto. Sa strane je i mala podloga "
            "za miš."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stalak za laptop",
            "Napajanje": "USB, ventilatori",
            "Materijal": "Aluminijum",
        },
        variants=[
            variant("AB-LFAN", "4990.00", 6, compare_at_price="5990.00", Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-stalak-za-laptop-sa-ventilatorima",
            "Crni podesivi stalak za laptop sa dva ventilatora",
        ),
    ),
    dict(
        name="Amazon Basics stalak za telefon",
        slug="amazon-basics-stalak-za-telefon",
        category="torbe-i-stalci",
        description=(
            "Metalni stalak za sto, za video pozive i recepte u kuhinji. Kabl za punjenje prolazi "
            "kroz otvor."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stalak za telefon",
            "Materijal": "Aluminijum",
            "Kompatibilnost": "Svi telefoni",
        },
        variants=[
            variant("AB-PSTAND-SR", "1490.00", 27, Boja="Srebrna"),
            variant("AB-PSTAND-CR", "1490.00", 31, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-stalak-za-telefon",
            "Srebrni stalak za telefon",
            "Crni stalak za telefon",
            "Srebrni stalak sa telefonom",
            "Crni stalak sa telefonom",
        ),
        color_photos={"Srebrna": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics futrola za laptop",
        slug="amazon-basics-futrola-za-laptop",
        category="torbe-i-stalci",
        description=(
            "Meka futrola od neoprena koja štiti od ogrebotina i staje u svaku torbu."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Futrola za laptop",
            "Materijal": "Neopren",
        },
        variants=[
            variant("AB-SLV-PL-13", "1790.00", 20, Boja="Plava", Veličina="13,3\""),
            variant("AB-SLV-PL-15", "1990.00", 15, Boja="Plava", Veličina="15,6\""),
            variant("AB-SLV-CR-13", "1790.00", 24, Boja="Crna", Veličina="13,3\""),
            variant("AB-SLV-CR-15", "1990.00", 18, Boja="Crna", Veličina="15,6\""),
        ],
        images=photos(
            "amazon-basics-futrola-za-laptop",
            "Plava futrola za laptop",
            "Crna futrola za laptop",
            "Plava futrola za laptop, zadnja strana",
        ),
        color_photos={"Plava": 1, "Crna": 2},
    ),
    dict(
        name="Solimo Svelte ranac za laptop",
        slug="solimo-ranac-za-laptop",
        category="torbe-i-stalci",
        description=(
            "Tri pregrade, postavljen džep za laptop i materijal koji ne propušta kišu. Dovoljno "
            "mesta za fakultet i vikend."
        ),
        attributes={
            "Brend": "Solimo",
            "Tip": "Ranac za laptop",
            "Zapremina": "27 l",
            "Dimenzije": "31 × 18 × 48 cm",
            "Materijal": "Poliester",
            "Kompatibilnost": "Laptopovi do 15,6\"",
        },
        variants=[
            variant("SOL-SVELTE", "3990.00", 14, compare_at_price="4990.00", Boja="Siva"),
        ],
        images=photos(
            "solimo-ranac-za-laptop",
            "Sivi ranac za laptop sa narandžastim detaljima",
            "Sivi ranac za laptop, pogled spreda",
            "Sivi ranac za laptop, naramenice",
        ),
    ),
    dict(
        name="Amazon Basics sportski ranac za laptop",
        slug="amazon-basics-sportski-ranac-za-laptop",
        category="torbe-i-stalci",
        description=(
            "Velika glavna pregrada, džepovi za flašicu i leđa koja propuštaju vazduh. Od predavanja "
            "pravo na trening."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Ranac za laptop",
            "Materijal": "Poliester",
            "Kompatibilnost": "Laptopovi do 15,6\"",
        },
        variants=[
            variant("AB-SPBAG", "4490.00", 11, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-sportski-ranac-za-laptop",
            "Crni sportski ranac za laptop",
            "Crni sportski ranac za laptop, pogled iz ugla",
            "Crni sportski ranac za laptop, naramenice",
        ),
    ),
    dict(
        name="Apple silikonska maska za iPhone 12",
        slug="apple-silikonska-maska-za-iphone-12",
        category="torbe-i-stalci",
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
        images=photos(
            "apple-silikonska-maska-za-iphone-12",
            "Maska za iPhone u boji šljive, spoljna strana",
            "Maska za iPhone u boji šljive, unutrašnja strana",
            "Maska za iPhone u boji šljive, pogled iz ugla",
        ),
    ),

    # --- kamere-i-mikrofoni ---
    dict(
        name="Selfi štap",
        slug="selfi-stap",
        category="kamere-i-mikrofoni",
        description=(
            "Izvlači se i drži telefon čvrsto, za slike na kojima je cela ekipa. Sklopljen staje u "
            "torbu."
        ),
        attributes={
            "Tip": "Selfi štap",
            "Kompatibilnost": "Svi telefoni",
            "Materijal": "Aluminijum",
        },
        variants=[
            variant("SELFI-1", "1490.00", 38, Boja="Crna"),
        ],
        images=photos(
            "selfi-stap",
            "Crni selfi štap sa telefonom",
        ),
    ),
    dict(
        name="LED prsten sa stalkom",
        slug="led-prsten-sa-stalkom",
        category="kamere-i-mikrofoni",
        description=(
            "Ravnomerno svetlo za video, šminkanje i onlajn nastavu. Držač za telefon je u sredini, a "
            "stalak se podešava po visini."
        ),
        attributes={
            "Tip": "LED svetlo",
            "Napajanje": "USB",
            "Kompatibilnost": "Svi telefoni",
        },
        variants=[
            variant("LEDRING-1", "4990.00", 10, compare_at_price="5990.00", Boja="Crna"),
        ],
        images=photos(
            "led-prsten-sa-stalkom",
            "LED prsten na stalku sa držačem za telefon",
        ),
    ),
    dict(
        name="GoPro HERO13 Black",
        slug="gopro-hero-13-black",
        category="kamere-i-mikrofoni",
        description=(
            "Akciona kamera koja smiruje i najgori teren. Snima u 5,3K rezoluciji, a do 10 metara "
            "ispod vode ne treba joj kućište."
        ),
        attributes={
            "Brend": "GoPro",
            "Tip": "Akciona kamera",
            "Rezolucija": "5,3K na 60 sl/s",
            "Baterija": "1900 mAh",
            "Povezivanje": "Wi-Fi 6, Bluetooth, USB-C",
            "Vodootpornost": "10 m",
            "Težina": "154 g",
        },
        variants=[
            variant("GP13-BK", "49990.00", 8, Boja="Crna"),
        ],
        images=photos(
            "gopro-hero-13-black",
            "GoPro HERO13 Black na stalku, pogled iz ugla",
            "GoPro HERO13 Black na stalku, pogled sa strane",
            "GoPro HERO13 Black, bočna strana sa oznakom modela",
        ),
    ),
    dict(
        name="GoPro HERO10 Black",
        slug="gopro-hero-10-black",
        category="kamere-i-mikrofoni",
        description=(
            "Brz procesor i odlična stabilizacija po nižoj ceni. Mala, čvrsta i spremna za skijanje, "
            "bicikl i more."
        ),
        attributes={
            "Brend": "GoPro",
            "Tip": "Akciona kamera",
            "Rezolucija": "5,3K na 60 sl/s",
            "Baterija": "1720 mAh",
            "Povezivanje": "Wi-Fi, Bluetooth, USB-C",
            "Vodootpornost": "10 m",
            "Težina": "153 g",
        },
        variants=[
            variant("GP10-BK", "32990.00", 5, compare_at_price="37990.00", Boja="Crna"),
        ],
        images=photos(
            "gopro-hero-10-black",
            "GoPro HERO10 Black sa otvorenim poklopcem baterije",
        ),
    ),
    dict(
        name="Amazon Basics studijski mikrofon",
        slug="amazon-basics-studijski-mikrofon",
        category="kamere-i-mikrofoni",
        description=(
            "Četiri načina snimanja za podkast, intervju, pevanje i instrumente. Sebe čujete bez "
            "kašnjenja kroz slušalice."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kondenzatorski mikrofon",
            "Povezivanje": "USB, 3,5 mm za slušalice",
            "Kompatibilnost": "PC, Mac",
        },
        variants=[
            variant("AB-PMIC-CR", "11990.00", 9, Boja="Crna"),
            variant("AB-PMIC-SR", "12990.00", 6, Boja="Srebrna"),
        ],
        images=photos(
            "amazon-basics-studijski-mikrofon",
            "Crni studijski mikrofon",
            "Srebrni studijski mikrofon",
            "Crni studijski mikrofon, pogled sa strane",
            "Srebrni studijski mikrofon, pogled iz ugla",
        ),
        color_photos={"Crna": 1, "Srebrna": 2},
    ),
    dict(
        name="Amazon Basics mini mikrofon",
        slug="amazon-basics-mini-mikrofon",
        category="kamere-i-mikrofoni",
        description=(
            "Mali stoni mikrofon na tronošcu za sastanke, strimovanje i prve podkaste. Zvuk je mnogo "
            "bolji nego iz laptopa."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Kondenzatorski mikrofon",
            "Povezivanje": "USB",
            "Kompatibilnost": "PC, Mac",
        },
        variants=[
            variant("AB-MMIC-BE", "4490.00", 13, Boja="Bela"),
            variant("AB-MMIC-CR", "4490.00", 17, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-mini-mikrofon",
            "Beli mini mikrofon na tronošcu",
            "Crni mini mikrofon na tronošcu",
            "Beli mini mikrofon, pogled sa strane",
            "Crni mini mikrofon, pogled sa strane",
        ),
        color_photos={"Bela": 1, "Crna": 2},
    ),
    dict(
        name="Amazon Basics mikrofon za telefon",
        slug="amazon-basics-mikrofon-za-telefon",
        category="kamere-i-mikrofoni",
        description=(
            "Priključuje se direktno u telefon i čisti zvuk na snimcima. Štipaljka služi i kao "
            "stalak."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Mikrofon za telefon",
            "Povezivanje": "3,5 mm",
            "Kompatibilnost": "Telefoni sa 3,5 mm priključkom",
        },
        variants=[
            variant("AB-LMIC", "1990.00", 16, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-mikrofon-za-telefon",
            "Mikrofon za telefon na štipaljci",
            "Mikrofon za telefon izbliza",
            "Mikrofon za telefon sa zaštitom od vetra",
        ),
    ),
    dict(
        name="Amazon Basics mini tronožac",
        slug="amazon-basics-mini-tronozac",
        category="kamere-i-mikrofoni",
        description=(
            "Lagan tronožac za kameru ili telefon koji sklopljen staje u džep jakne."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Tronožac",
            "Kompatibilnost": "Kamere sa navojem 1/4\"",
            "Materijal": "Aluminijum, guma",
        },
        variants=[
            variant("AB-MTRI", "1290.00", 29, Boja="Crno-srebrna"),
        ],
        images=photos(
            "amazon-basics-mini-tronozac",
            "Mini tronožac, rasklopljen",
            "Mini tronožac, sklopljen",
        ),
    ),
    dict(
        name="Tronožac sa držačem za telefon",
        slug="tronozac-sa-drzacem-za-telefon",
        category="kamere-i-mikrofoni",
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
        images=photos(
            "tronozac-sa-drzacem-za-telefon",
            "Crni tronožac sa telefonom",
        ),
    ),
]
