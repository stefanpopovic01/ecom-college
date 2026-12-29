"""Mobile phones. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    dict(
        name="Apple iPhone 15",
        slug="apple-iphone-15",
        category="mobilni-telefoni",
        description=(
            "Glavna kamera od 48 megapiksela, Dynamic Island na vrhu ekrana i USB-C priključak, pa "
            "jedan kabl puni i telefon i laptop. Mat staklena leđa ne skupljaju otiske."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "6,1\" OLED, 2556 × 1179",
            "Procesor": "Apple A16 Bionic",
            "RAM": "6 GB",
            "Kamera": "48 MP + 12 MP ultraširoka",
            "Baterija": "Do 20 h video reprodukcije",
            "Povezivanje": "5G, USB-C",
            "Zaštita": "IP68",
            "Težina": "171 g",
        },
        variants=[
            variant("IP15-128-RO", "84990.00", 14, Boja="Roze", Memorija="128 GB"),
            variant("IP15-256-RO", "96990.00", 9, Boja="Roze", Memorija="256 GB"),
            variant("IP15-128-ZE", "84990.00", 11, Boja="Zelena", Memorija="128 GB"),
            variant("IP15-256-ZE", "96990.00", 2, Boja="Zelena", Memorija="256 GB"),
            variant("IP15-128-CR", "84990.00", 18, Boja="Crna", Memorija="128 GB"),
            variant("IP15-256-CR", "96990.00", 12, Boja="Crna", Memorija="256 GB"),
        ],
        images=photos(
            "apple-iphone-15",
            "Roze iPhone 15, zadnja strana",
            "iPhone 15, prednja strana",
            "Zeleni iPhone 15, zadnja strana",
            "Crni iPhone 15, zadnja strana",
        ),
        color_photos={"Roze": 1, "Zelena": 3, "Crna": 4},
    ),
    dict(
        name="Apple iPhone 14 Pro",
        slug="apple-iphone-14-pro",
        category="mobilni-telefoni",
        description=(
            "Ekran koji ostaje uključen i kada telefon miruje, kamera od 48 megapiksela i trostruki "
            "optički zum. Okvir od nerđajućeg čelika deluje čvrsto i skupoceno."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "6,1\" OLED, 2556 × 1179, 120 Hz",
            "Procesor": "Apple A16 Bionic",
            "RAM": "6 GB",
            "Kamera": "48 MP + 12 MP ultraširoka + 12 MP telefoto",
            "Baterija": "Do 23 h video reprodukcije",
            "Povezivanje": "5G, Lightning",
            "Zaštita": "IP68",
            "Težina": "206 g",
        },
        variants=[
            variant("IP14P-128-LJ", "94990.00", 7, compare_at_price="104990.00", Boja="Tamnoljubičasta", Memorija="128 GB"),
            variant("IP14P-256-LJ", "104990.00", 5, compare_at_price="114990.00", Boja="Tamnoljubičasta", Memorija="256 GB"),
            variant("IP14P-128-CR", "94990.00", 9, compare_at_price="104990.00", Boja="Svemirski crna", Memorija="128 GB"),
            variant("IP14P-256-CR", "104990.00", 0, compare_at_price="114990.00", Boja="Svemirski crna", Memorija="256 GB"),
        ],
        images=photos(
            "apple-iphone-14-pro",
            "Tamnoljubičasti iPhone 14 Pro, prednja strana",
            "Crni iPhone 14 Pro, zadnja strana",
            "iPhone 14 Pro, prednja strana",
        ),
        color_photos={"Tamnoljubičasta": 1, "Svemirski crna": 2},
    ),
    dict(
        name="Apple iPhone 14",
        slug="apple-iphone-14",
        category="mobilni-telefoni",
        description=(
            "Pouzdan telefon koji lepo snima i po mraku, a stabilizacija smiruje snimke u pokretu. "
            "Baterija bez problema izdrži ceo dan."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "6,1\" OLED, 2532 × 1170",
            "Procesor": "Apple A15 Bionic",
            "RAM": "6 GB",
            "Kamera": "12 MP + 12 MP ultraširoka",
            "Baterija": "Do 20 h video reprodukcije",
            "Povezivanje": "5G, Lightning",
            "Zaštita": "IP68",
            "Težina": "172 g",
        },
        variants=[
            variant("IP14-128-CV", "69990.00", 10, Boja="Crvena", Memorija="128 GB"),
            variant("IP14-256-CV", "79990.00", 6, Boja="Crvena", Memorija="256 GB"),
        ],
        images=photos(
            "apple-iphone-14",
            "Crveni iPhone 14, zadnja strana",
        ),
    ),
    dict(
        name="Apple iPhone 11",
        slug="apple-iphone-11",
        category="mobilni-telefoni",
        description=(
            "Dve kamere, noćni režim i procesor koji je i danas dovoljno brz za sve aplikacije. "
            "Odličan izbor za prvi iPhone."
        ),
        attributes={
            "Brend": "Apple",
            "Ekran": "6,1\" IPS, 1792 × 828",
            "Procesor": "Apple A13 Bionic",
            "RAM": "4 GB",
            "Kamera": "12 MP + 12 MP ultraširoka",
            "Baterija": "Do 17 h video reprodukcije",
            "Zaštita": "IP68",
            "Težina": "194 g",
        },
        variants=[
            variant("IP11-64-CV", "37990.00", 13, compare_at_price="42990.00", Boja="Crvena", Memorija="64 GB"),
            variant("IP11-128-CV", "41990.00", 8, compare_at_price="46990.00", Boja="Crvena", Memorija="128 GB"),
        ],
        images=photos(
            "apple-iphone-11",
            "Crveni iPhone 11, zadnja strana",
        ),
    ),
    dict(
        name="Samsung Galaxy S23 Ultra",
        slug="samsung-galaxy-s23-ultra",
        category="mobilni-telefoni",
        description=(
            "Kamera od 200 megapiksela, desetostruki optički zum i S Pen olovka u samom telefonu. Za "
            "sve koji od telefona traže najviše."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "6,8\" AMOLED, 3088 × 1440, 120 Hz",
            "Procesor": "Snapdragon 8 Gen 2",
            "Kamera": "200 MP + 12 MP ultraširoka + 10 MP + 10 MP telefoto",
            "Baterija": "5000 mAh",
            "Punjenje": "45 W, bežično",
            "Povezivanje": "5G, USB-C",
            "Zaštita": "IP68",
            "Težina": "234 g",
        },
        variants=[
            variant("S23U-8-256-LA", "99990.00", 8, Boja="Lavanda", RAM="8 GB", Memorija="256 GB"),
            variant("S23U-12-512-LA", "114990.00", 5, Boja="Lavanda", RAM="12 GB", Memorija="512 GB"),
            variant("S23U-8-256-CR", "99990.00", 12, Boja="Fantomska crna", RAM="8 GB", Memorija="256 GB"),
            variant("S23U-12-512-CR", "114990.00", 3, Boja="Fantomska crna", RAM="12 GB", Memorija="512 GB"),
        ],
        images=photos(
            "samsung-galaxy-s23-ultra",
            "Galaxy S23 Ultra u boji lavande sa S Pen olovkom",
            "Galaxy S23 Ultra u boji lavande, zadnja strana",
            "Crni Galaxy S23 Ultra, zadnja strana",
            "Crni Galaxy S23 Ultra, prednja strana",
        ),
        color_photos={"Lavanda": 1, "Fantomska crna": 3},
    ),
    dict(
        name="Samsung Galaxy S7 edge",
        slug="samsung-galaxy-s7",
        category="mobilni-telefoni",
        description=(
            "Ekran koji se preliva preko ivica i telo od stakla i metala. Povoljan telefon za pozive, "
            "poruke i društvene mreže."
        ),
        attributes={
            "Brend": "Samsung",
            "Ekran": "5,5\" AMOLED, 2560 × 1440",
            "Procesor": "Exynos 8890",
            "RAM": "4 GB",
            "Kamera": "12 MP",
            "Baterija": "3600 mAh",
            "Zaštita": "IP68",
            "Težina": "157 g",
        },
        variants=[
            variant("S7E-32-CR", "14990.00", 6, compare_at_price="17990.00", Boja="Crna", Memorija="32 GB"),
        ],
        images=photos(
            "samsung-galaxy-s7",
            "Crni Galaxy S7 edge, prednja i zadnja strana",
            "Crni Galaxy S7 edge, zadnja strana",
            "Galaxy S7 edge, prednja strana",
        ),
    ),
    dict(
        name="Google Pixel 8",
        slug="google-pixel-8",
        category="mobilni-telefoni",
        description=(
            "Kompaktan telefon sa jednom od najboljih kamera u klasi i pametnim alatima za obradu "
            "slika. Sedam godina ažuriranja znači da dugo ostaje kao nov."
        ),
        attributes={
            "Brend": "Google",
            "Ekran": "6,2\" OLED, 2400 × 1080, 120 Hz",
            "Procesor": "Google Tensor G3",
            "RAM": "8 GB",
            "Kamera": "50 MP + 12 MP ultraširoka",
            "Baterija": "4575 mAh",
            "Punjenje": "27 W, bežično",
            "Povezivanje": "5G, USB-C",
            "Zaštita": "IP68",
            "Težina": "187 g",
        },
        variants=[
            variant("PX8-128-RO", "64990.00", 9, Boja="Roze", Memorija="128 GB"),
            variant("PX8-256-RO", "71990.00", 6, Boja="Roze", Memorija="256 GB"),
        ],
        images=photos(
            "google-pixel-8",
            "Roze Google Pixel 8, zadnja strana",
            "Google Pixel 8, prednja strana",
            "Roze Google Pixel 8, pogled iz ugla",
        ),
    ),
    dict(
        name="Google Pixel 6",
        slug="google-pixel-6",
        category="mobilni-telefoni",
        description=(
            "Prepoznatljiva traka sa kamerama, čist Android i veliki senzor koji odlično hvata "
            "svetlost. Mnogo telefona za ovu cenu."
        ),
        attributes={
            "Brend": "Google",
            "Ekran": "6,4\" OLED, 2400 × 1080, 90 Hz",
            "Procesor": "Google Tensor",
            "RAM": "8 GB",
            "Kamera": "50 MP + 12 MP ultraširoka",
            "Baterija": "4614 mAh",
            "Povezivanje": "5G, USB-C",
            "Zaštita": "IP68",
            "Težina": "207 g",
        },
        variants=[
            variant("PX6-128-ZE", "39990.00", 7, compare_at_price="46990.00", Boja="Zelena", Memorija="128 GB"),
            variant("PX6-256-ZE", "44990.00", 4, compare_at_price="51990.00", Boja="Zelena", Memorija="256 GB"),
        ],
        images=photos(
            "google-pixel-6",
            "Zeleni Google Pixel 6, zadnja strana",
            "Zeleni Google Pixel 6, pogled iz ugla",
        ),
    ),
    dict(
        name="Fairphone 5",
        slug="fairphone-5",
        category="mobilni-telefoni",
        description=(
            "Telefon koji možete sami da popravite: baterija, ekran i kamere menjaju se običnim "
            "odvrtačem. Napravljen je od recikliranih materijala i dobija ažuriranja osam godina."
        ),
        attributes={
            "Brend": "Fairphone",
            "Ekran": "6,46\" OLED, 2700 × 1224, 90 Hz",
            "Procesor": "Qualcomm QCM6490",
            "RAM": "8 GB",
            "Kamera": "50 MP + 50 MP ultraširoka",
            "Baterija": "4200 mAh, zamenjiva",
            "Povezivanje": "5G, USB-C",
            "Zaštita": "IP55",
            "Težina": "212 g",
        },
        variants=[
            variant("FP5-256-PL", "79990.00", 6, Boja="Nebesko plava", Memorija="256 GB"),
        ],
        images=photos(
            "fairphone-5",
            "Plavi Fairphone 5, prednja i zadnja strana",
        ),
    ),
    dict(
        name="Fairphone 4",
        slug="fairphone-4",
        category="mobilni-telefoni",
        description=(
            "Modularan telefon koji je napravljen da traje. Delovi se menjaju za nekoliko minuta, bez "
            "servisa i bez lepka."
        ),
        attributes={
            "Brend": "Fairphone",
            "Ekran": "6,3\" IPS, 2340 × 1080",
            "Procesor": "Snapdragon 750G",
            "Kamera": "48 MP + 48 MP ultraširoka",
            "Baterija": "3905 mAh, zamenjiva",
            "Povezivanje": "5G, USB-C",
            "Zaštita": "IP54",
            "Težina": "225 g",
        },
        variants=[
            variant("FP4-6-128-ZE", "49990.00", 8, Boja="Zelena", RAM="6 GB", Memorija="128 GB"),
            variant("FP4-8-256-ZE", "57990.00", 5, Boja="Zelena", RAM="8 GB", Memorija="256 GB"),
            variant("FP4-6-128-SI", "49990.00", 10, Boja="Siva", RAM="6 GB", Memorija="128 GB"),
            variant("FP4-8-256-SI", "57990.00", 7, Boja="Siva", RAM="8 GB", Memorija="256 GB"),
        ],
        images=photos(
            "fairphone-4",
            "Zeleni Fairphone 4, prednja i zadnja strana",
            "Zeleni Fairphone 4 sa tačkicama, pogled iz ugla",
            "Sivi Fairphone 4, prednja i zadnja strana",
            "Sivi Fairphone 4, pogled iz ugla",
        ),
        color_photos={"Zelena": 1, "Siva": 3},
    ),
    dict(
        name="Realme X",
        slug="realme-x",
        category="mobilni-telefoni",
        description=(
            "Prednja kamera izlazi iz vrha telefona samo kada je potrebna, pa je ekran čist, bez "
            "ureza i rupa."
        ),
        attributes={
            "Brend": "Realme",
            "Ekran": "6,53\" AMOLED, 2340 × 1080",
            "Procesor": "Snapdragon 710",
            "Kamera": "48 MP + 5 MP",
            "Baterija": "3765 mAh",
            "Punjenje": "20 W",
            "Težina": "191 g",
        },
        variants=[
            variant("RX-4-128", "21990.00", 9, Boja="Plavo-ljubičasta", RAM="4 GB", Memorija="128 GB"),
            variant("RX-8-128", "24990.00", 6, Boja="Plavo-ljubičasta", RAM="8 GB", Memorija="128 GB"),
        ],
        images=photos(
            "realme-x",
            "Plavo-ljubičasti Realme X, prednja i zadnja strana",
            "Plavo-ljubičasti Realme X, zadnja strana",
            "Realme X, prednja strana sa izvučenom kamerom",
        ),
    ),
    dict(
        name="Vivo V9",
        slug="vivo-v9",
        category="mobilni-telefoni",
        description=(
            "Veliki ekran, elegantna zlatna leđa i dvostruka kamera za portrete sa zamućenom "
            "pozadinom."
        ),
        attributes={
            "Brend": "Vivo",
            "Ekran": "6,3\" IPS, 2280 × 1080",
            "Procesor": "Snapdragon 626",
            "RAM": "4 GB",
            "Kamera": "16 MP + 5 MP",
            "Baterija": "3260 mAh",
            "Težina": "150 g",
        },
        variants=[
            variant("VV9-64", "15990.00", 10, Boja="Zlatna", Memorija="64 GB"),
        ],
        images=photos(
            "vivo-v9",
            "Zlatni Vivo V9, zadnja strana",
            "Vivo V9, prednja strana",
            "Vivo V9, ekran i leđa",
        ),
    ),
    dict(
        name="Oppo A57",
        slug="oppo-a57",
        category="mobilni-telefoni",
        description=(
            "Jednostavan i lagan telefon za svaki dan, sa čitačem otiska na prednjoj strani. Dobar "
            "izbor za roditelje ili kao rezervni telefon."
        ),
        attributes={
            "Brend": "Oppo",
            "Ekran": "5,2\" IPS, 1280 × 720",
            "Procesor": "Snapdragon 435",
            "RAM": "3 GB",
            "Kamera": "13 MP",
            "Baterija": "2900 mAh",
            "Težina": "147 g",
        },
        variants=[
            variant("OPA57-32", "10990.00", 15, compare_at_price="12990.00", Boja="Zlatna", Memorija="32 GB"),
        ],
        images=photos(
            "oppo-a57",
            "Zlatni Oppo A57, prednja i zadnja strana",
            "Zlatni Oppo A57, zadnja strana",
            "Oppo A57, prednja strana",
        ),
    ),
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
        images=photos(
            "apple-iphone-13-pro",
            "Plavi iPhone 13 Pro, prednja i zadnja strana",
            "iPhone 13 Pro, prednja strana",
        ),
        color_photos={"Plava": 1},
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
        images=photos(
            "apple-iphone-x",
            "Sivi iPhone X, zadnja strana",
            "iPhone X, prednja strana",
            "Sivi iPhone X, prednja i zadnja strana",
        ),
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
        images=photos(
            "samsung-galaxy-s10-plus",
            "Crni Galaxy S10+, zadnja strana",
            "Galaxy S10+, prednja strana",
            "Crni Galaxy S10+, prednja i zadnja strana",
        ),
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
        images=photos(
            "samsung-galaxy-s8",
            "Crni Galaxy S8, zadnja strana",
            "Galaxy S8, prednja strana",
            "Crni Galaxy S8, prednja i zadnja strana",
        ),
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
        images=photos(
            "oppo-f19-pro-plus",
            "Crni Oppo F19 Pro+, prednja i zadnja strana",
            "Crni Oppo F19 Pro+, zadnja strana",
            "Oppo F19 Pro+, prednja strana",
        ),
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
        images=photos(
            "oppo-k1",
            "Plavo-ljubičasti Oppo K1, zadnja strana",
            "Oppo K1, prednja strana",
            "Plavo-ljubičasti Oppo K1, pogled iz ugla",
        ),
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
        images=photos(
            "realme-c35",
            "Zeleni Realme C35, prednja i zadnja strana",
            "Zeleni Realme C35, zadnja strana",
            "Realme C35, prednja strana",
        ),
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
        images=photos(
            "realme-xt",
            "Plavi Realme XT, zadnja strana",
            "Realme XT, prednja strana",
        ),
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
        images=photos(
            "vivo-s1",
            "Svetloplavi Vivo S1, zadnja strana",
            "Vivo S1, prednja strana",
            "Svetloplavi Vivo S1, prednja i zadnja strana",
        ),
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
        images=photos(
            "vivo-x21",
            "Crveni Vivo X21, prednja i zadnja strana",
            "Crveni Vivo X21, zadnja strana",
            "Vivo X21, prednja strana",
        ),
    ),
]
