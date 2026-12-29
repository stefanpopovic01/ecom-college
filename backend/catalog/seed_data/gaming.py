"""Consoles, controllers and gaming gear. The format is described in the package's __init__.py."""
from .helpers import photos, variant

PRODUCTS = [
    # --- konzole ---
    dict(
        name="Sony PlayStation 5",
        slug="sony-playstation-5",
        category="konzole",
        description=(
            "Igre se učitavaju za nekoliko sekundi, a džojstik prenosi svaki udarac i teren pod "
            "nogama. Čita i diskove, pa možete da pozajmite igru od druga."
        ),
        attributes={
            "Brend": "Sony",
            "Tip": "Konzola",
            "Rezolucija": "Do 4K, 120 Hz",
            "RAM": "16 GB",
            "Skladište": "825 GB SSD",
            "Disk": "Ultra HD Blu-ray",
            "Težina": "4,5 kg",
        },
        variants=[
            variant("PS5-DISC", "69990.00", 8),
        ],
        images=photos(
            "sony-playstation-5",
            "PlayStation 5 konzola i beli DualSense džojstik",
        ),
    ),
    dict(
        name="Sony PlayStation 5 Digital Edition",
        slug="sony-playstation-5-digital",
        category="konzole",
        description=(
            "Ista snaga kao PlayStation 5, ali bez čitača diskova. Za igrače koji sve igre preuzimaju "
            "sa interneta."
        ),
        attributes={
            "Brend": "Sony",
            "Tip": "Konzola",
            "Rezolucija": "Do 4K, 120 Hz",
            "RAM": "16 GB",
            "Skladište": "825 GB SSD",
            "Disk": "Nema",
            "Težina": "3,9 kg",
        },
        variants=[
            variant("PS5-DIG", "57990.00", 11, compare_at_price="62990.00"),
        ],
        images=photos(
            "sony-playstation-5-digital",
            "PlayStation 5 Digital Edition i beli DualSense džojstik",
        ),
    ),
    dict(
        name="Microsoft Xbox Series X",
        slug="microsoft-xbox-series-x",
        category="konzole",
        description=(
            "Najjača Xbox konzola: igre u 4K rezoluciji i do 120 slika u sekundi, uz skoro trenutno "
            "učitavanje. Pokreće i hiljade igara sa starijih Xbox konzola."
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
        variants=[
            variant("XSX-1TB", "69990.00", 10),
        ],
        images=photos(
            "microsoft-xbox-series-x",
            "Xbox Series X konzola i džojstik",
            "Xbox Series X konzola i džojstik, pogled odozgo",
        ),
    ),
    dict(
        name="Microsoft Xbox Series S",
        slug="microsoft-xbox-series-s",
        category="konzole",
        description=(
            "Najmanji Xbox za najmanje novca. Idealan uz pretplatu Game Pass i televizor u sobi."
        ),
        attributes={
            "Brend": "Microsoft",
            "Tip": "Konzola",
            "Rezolucija": "Do 1440p, 120 Hz",
            "RAM": "10 GB",
            "Skladište": "512 GB SSD",
            "Disk": "Nema",
            "Težina": "1,93 kg",
        },
        variants=[
            variant("XSS-512", "37990.00", 14, compare_at_price="41990.00"),
        ],
        images=photos(
            "microsoft-xbox-series-s",
            "Beli Xbox Series S i džojstik",
        ),
    ),
    dict(
        name="Nintendo Switch OLED",
        slug="nintendo-switch-oled",
        category="konzole",
        description=(
            "Igrajte na televizoru ili ponesite konzolu sa sobom. OLED ekran ima žive boje, a čvrst "
            "stalak drži konzolu na stolu."
        ),
        attributes={
            "Brend": "Nintendo",
            "Tip": "Prenosna konzola",
            "Ekran": "7\" OLED, 1280 × 720",
            "Rezolucija": "Do 1080p na televizoru",
            "Skladište": "64 GB",
            "Baterija": "Do 9 h",
            "Povezivanje": "Wi-Fi, Bluetooth, LAN na postolju",
            "Težina": "420 g",
        },
        variants=[
            variant("NSW-OLED-BE", "44990.00", 12, Boja="Bela"),
            variant("NSW-OLED-CV", "46990.00", 4, Boja="Crvena"),
        ],
        images=photos(
            "nintendo-switch-oled",
            "Beli Nintendo Switch OLED, prednja strana",
            "Beli Nintendo Switch OLED u postolju",
            "Crveni Nintendo Switch OLED, zadnja strana",
        ),
        color_photos={"Bela": 1, "Crvena": 3},
    ),
    dict(
        name="Nintendo Switch Lite",
        slug="nintendo-switch-lite",
        category="konzole",
        description=(
            "Manji i lakši Switch, napravljen samo za igranje u ruci. Odličan za put i kao prvi "
            "poklon mladom igraču."
        ),
        attributes={
            "Brend": "Nintendo",
            "Tip": "Prenosna konzola",
            "Ekran": "5,5\" IPS, 1280 × 720",
            "Skladište": "32 GB",
            "Baterija": "Do 7 h",
            "Povezivanje": "Wi-Fi, Bluetooth",
            "Težina": "275 g",
        },
        variants=[
            variant("NSW-LITE-SI", "26990.00", 9, Boja="Siva"),
        ],
        images=photos(
            "nintendo-switch-lite",
            "Sivi Nintendo Switch Lite, prednja strana",
            "Sivi Nintendo Switch Lite, zadnja strana",
        ),
    ),
    dict(
        name="Valve Steam Deck",
        slug="valve-steam-deck",
        category="konzole",
        description=(
            "Cela Steam biblioteka u rukama. Uz postolje se povezuje na monitor i radi kao običan "
            "računar."
        ),
        attributes={
            "Brend": "Valve",
            "Tip": "Prenosna konzola",
            "Ekran": "7\" IPS, 1280 × 800, na dodir",
            "Procesor": "AMD Zen 2, 4 jezgra",
            "RAM": "16 GB",
            "Baterija": "Do 8 h",
            "Operativni sistem": "SteamOS",
            "Povezivanje": "USB-C, Wi-Fi, Bluetooth",
            "Težina": "669 g",
        },
        variants=[
            variant("SDECK-256", "54990.00", 7, Memorija="256 GB"),
            variant("SDECK-512", "64990.00", 5, Memorija="512 GB"),
        ],
        images=photos(
            "valve-steam-deck",
            "Steam Deck, pogled iz ugla",
            "Steam Deck sa uključenim ekranom",
            "Steam Deck, prednja strana",
        ),
    ),
    dict(
        name="Asus ROG Ally",
        slug="asus-rog-ally",
        category="konzole",
        description=(
            "Windows računar u obliku konzole, sa brzim ekranom od 120 Hz. Pokreće igre sa svih "
            "platformi, od Steama do Game Passa."
        ),
        attributes={
            "Brend": "Asus",
            "Tip": "Prenosna konzola",
            "Ekran": "7\" IPS, 1920 × 1080, 120 Hz",
            "Procesor": "AMD Ryzen Z1 Extreme",
            "RAM": "16 GB",
            "Skladište": "512 GB SSD",
            "Baterija": "40 Wh",
            "Operativni sistem": "Windows 11",
            "Težina": "608 g",
        },
        variants=[
            variant("ROGALLY-512", "74990.00", 6, compare_at_price="84990.00"),
        ],
        images=photos(
            "asus-rog-ally",
            "Beli Asus ROG Ally sa pokrenutom igrom",
        ),
    ),
    dict(
        name="Meta Quest 2",
        slug="meta-quest-2",
        category="konzole",
        description=(
            "Naočare za virtuelnu stvarnost kojima ne treba ni računar ni kabl. Igre, fitnes i "
            "virtuelna putovanja iz dnevne sobe."
        ),
        attributes={
            "Brend": "Meta",
            "Tip": "Naočare za virtuelnu stvarnost",
            "Ekran": "IPS, 1832 × 1920 po oku",
            "Procesor": "Snapdragon XR2",
            "RAM": "6 GB",
            "Baterija": "Do 3 h",
            "Povezivanje": "Wi-Fi 6, USB-C",
            "Težina": "503 g",
        },
        variants=[
            variant("MQ2-128", "32990.00", 9, Memorija="128 GB"),
            variant("MQ2-256", "38990.00", 5, Memorija="256 GB"),
        ],
        images=photos(
            "meta-quest-2",
            "Bele Meta Quest 2 naočare, pogled iz ugla",
            "Meta Quest 2 naočare, pogled spreda",
            "Meta Quest 2 naočare, pogled sa strane",
            "Meta Quest 2 naočare, prednja ploča",
            "Kontroler za Meta Quest 2",
        ),
    ),

    # --- dzojstici-i-dodaci ---
    dict(
        name="Sony DualSense",
        slug="sony-dualsense",
        category="dzojstici-i-dodaci",
        description=(
            "Bežični džojstik za PlayStation 5. Okidači menjaju otpor u zavisnosti od igre, a "
            "precizne vibracije prenose svaki korak i udarac. Radi i sa računarom."
        ),
        attributes={
            "Brend": "Sony",
            "Tip": "Džojstik",
            "Baterija": "Do 12 h",
            "Povezivanje": "Bluetooth, USB-C",
            "Kompatibilnost": "PlayStation 5, PC",
            "Težina": "280 g",
        },
        variants=[
            variant("DS-BE", "8490.00", 32, Boja="Bela"),
            variant("DS-CR", "8990.00", 21, Boja="Ponoćno crna"),
            variant("DS-PL", "9490.00", 15, Boja="Kobalt plava"),
            variant("DS-SR", "9990.00", 2, Boja="Hrom biserna"),
        ],
        images=photos(
            "sony-dualsense",
            "Beli DualSense džojstik",
            "DualSense džojstik u ponoćno crnoj boji",
            "DualSense džojstik u kobalt plavoj boji",
            "DualSense džojstik u hrom bisernoj boji",
            "Crni DualSense džojstik, zadnja strana",
        ),
        color_photos={"Bela": 1, "Ponoćno crna": 2, "Kobalt plava": 3, "Hrom biserna": 4},
    ),
    dict(
        name="Amazon Basics žični džojstik za Xbox",
        slug="xbox-zicani-dzojstik",
        category="dzojstici-i-dodaci",
        description=(
            "Džojstik sa zvaničnom Xbox licencom i dugačkim kablom, pa nema punjenja ni kašnjenja. "
            "Radi i na računaru."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Džojstik",
            "Povezivanje": "USB, 3,5 mm za slušalice",
            "Dužina kabla": "3 m",
            "Kompatibilnost": "Xbox One, Windows",
        },
        variants=[
            variant("AB-XBC-CR", "3990.00", 25, Boja="Crna"),
            variant("AB-XBC-BE", "3990.00", 16, Boja="Bela"),
        ],
        images=photos(
            "xbox-zicani-dzojstik",
            "Crni džojstik za Xbox",
            "Beli džojstik za Xbox",
            "Crni džojstik za Xbox, pogled iz ugla",
            "Beli džojstik za Xbox, pogled iz ugla",
            "Crni džojstik za Xbox, zadnja strana",
        ),
        color_photos={"Crna": 1, "Bela": 2},
    ),
    dict(
        name="Logitech G923",
        slug="logitech-g923",
        category="dzojstici-i-dodaci",
        description=(
            "Volan i pedale koji prenose svaku neravninu staze. Koža na volanu, metalne pedale i "
            "osećaj pravog automobila."
        ),
        attributes={
            "Brend": "Logitech",
            "Tip": "Volan sa pedalama",
            "Povezivanje": "USB",
            "Kompatibilnost": "PlayStation 5, PlayStation 4, PC",
            "Materijal": "Koža, metal",
            "Težina": "2,25 kg volan, 3,1 kg pedale",
        },
        variants=[
            variant("G923-PS", "44990.00", 5, compare_at_price="49990.00"),
        ],
        images=photos(
            "logitech-g923",
            "Logitech G923 volan, pogled spreda",
            "Logitech G923 pedale",
        ),
    ),
    dict(
        name="Amazon Basics stanica za punjenje Xbox džojstika",
        slug="stanica-za-punjenje-xbox-dzojstika",
        category="dzojstici-i-dodaci",
        description=(
            "Odložite džojstik na stalak i sledeći put Vas čeka pun. U kutiji su baterija i poklopci."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stanica za punjenje",
            "Povezivanje": "USB",
            "Kompatibilnost": "Xbox One, Xbox One S, Xbox One X",
        },
        variants=[
            variant("AB-XBDOCK", "2990.00", 12, Boja="Crna"),
        ],
        images=photos(
            "stanica-za-punjenje-xbox-dzojstika",
            "Stalak za punjenje Xbox džojstika sa baterijom i kablom",
        ),
    ),
    dict(
        name="Amazon Basics držači za Joy-Con",
        slug="drzaci-za-joy-con",
        category="dzojstici-i-dodaci",
        description=(
            "Pretvaraju male Joy-Con kontrolere u udobne džojstike za dva igrača. Pakovanje sadrži "
            "dva držača i gumene kapice."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Držač za kontroler",
            "Kompatibilnost": "Nintendo Switch",
            "Materijal": "Plastika",
        },
        variants=[
            variant("AB-JOY-PL", "1290.00", 30, Boja="Plava"),
            variant("AB-JOY-CV", "1290.00", 27, Boja="Crvena"),
        ],
        images=photos(
            "drzaci-za-joy-con",
            "Plavi držači za Joy-Con",
            "Crveni držači za Joy-Con",
            "Plavi držač za Joy-Con, pogled iz ugla",
            "Crveni držač za Joy-Con, zadnja strana",
        ),
        color_photos={"Plava": 1, "Crvena": 2},
    ),
    dict(
        name="Amazon Basics stanica za punjenje Joy-Con",
        slug="stanica-za-punjenje-joy-con",
        category="dzojstici-i-dodaci",
        description=(
            "Puni četiri Joy-Con kontrolera u isto vreme. Lampice pokazuju koji je spreman za igru."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stanica za punjenje",
            "Punjenje": "4 kontrolera za oko 4 h",
            "Povezivanje": "USB-A",
            "Dužina kabla": "0,8 m",
            "Kompatibilnost": "Nintendo Switch",
        },
        variants=[
            variant("AB-JOYDOCK", "2490.00", 13, Boja="Crna"),
        ],
        images=photos(
            "stanica-za-punjenje-joy-con",
            "Stanica sa četiri Joy-Con kontrolera",
            "Prazna stanica za punjenje sa kablom",
        ),
    ),
    dict(
        name="Amazon Basics stalak za Nintendo Switch",
        slug="stalak-za-nintendo-switch",
        category="dzojstici-i-dodaci",
        description=(
            "Sklopivi stalak sa tri nagiba. Kabl za punjenje prolazi kroz otvor, pa igrate i dok se "
            "konzola puni."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stalak",
            "Kompatibilnost": "Nintendo Switch",
            "Materijal": "Plastika",
        },
        variants=[
            variant("AB-SWSTAND", "990.00", 34, Boja="Crna"),
        ],
        images=photos(
            "stalak-za-nintendo-switch",
            "Crni stalak za Nintendo Switch",
            "Crni stalak za Nintendo Switch, rasklopljen",
        ),
    ),

    # --- gejming-oprema ---
    dict(
        name="Amazon Basics Pro gejming slušalice",
        slug="amazon-basics-pro-gejming-slusalice",
        category="gejming-oprema",
        description=(
            "Meki jastučići, prošivena traka preko glave i mikrofon koji se podiže kada nije "
            "potreban. Rade sa konzolama, računarom i telefonom."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming slušalice",
            "Povezivanje": "3,5 mm",
            "Kompatibilnost": "PlayStation, Xbox, Nintendo Switch, PC",
        },
        variants=[
            variant("AB-PROHS-CV", "4990.00", 14, Boja="Crvena"),
            variant("AB-PROHS-LJ", "4990.00", 8, Boja="Ljubičasta"),
            variant("AB-PROHS-CR", "4990.00", 23, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-pro-gejming-slusalice",
            "Crno-crvene Pro gejming slušalice",
            "Crno-ljubičaste Pro gejming slušalice",
            "Crne Pro gejming slušalice",
            "Crno-ljubičaste Pro gejming slušalice, pogled spreda",
            "Crne Pro gejming slušalice, pogled spreda",
        ),
        color_photos={"Crvena": 1, "Ljubičasta": 2, "Crna": 3},
    ),
    dict(
        name="Amazon Basics gejming slušalice",
        slug="amazon-basics-gejming-slusalice",
        category="gejming-oprema",
        description=(
            "Lagane slušalice sa velikim školjkama i savitljivim mikrofonom. Jačinu i mikrofon "
            "kontrolišete na kablu."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming slušalice",
            "Povezivanje": "3,5 mm",
            "Kompatibilnost": "PlayStation, Xbox, Nintendo Switch, PC",
        },
        variants=[
            variant("AB-GHS-ZE", "3490.00", 17, compare_at_price="4290.00", Boja="Zelena"),
            variant("AB-GHS-PL", "3490.00", 12, compare_at_price="4290.00", Boja="Plava"),
        ],
        images=photos(
            "amazon-basics-gejming-slusalice",
            "Crno-zelene gejming slušalice",
            "Crno-plave gejming slušalice",
            "Gejming slušalice, jastučići",
        ),
        color_photos={"Zelena": 1, "Plava": 2},
    ),
    dict(
        name="Amazon Basics slušalice za Nintendo Switch",
        slug="amazon-basics-slusalice-za-switch",
        category="gejming-oprema",
        description=(
            "Šarene kao Joy-Con kontroleri i lagane za duga putovanja. Mikrofon se skida jednim "
            "potezom."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming slušalice",
            "Povezivanje": "3,5 mm",
            "Kompatibilnost": "Nintendo Switch, Xbox One, PlayStation 4",
        },
        variants=[
            variant("AB-SWHS-PL", "2490.00", 15, Boja="Plava"),
            variant("AB-SWHS-CV", "2490.00", 19, Boja="Crvena"),
        ],
        images=photos(
            "amazon-basics-slusalice-za-switch",
            "Plave slušalice za Nintendo Switch",
            "Crvene slušalice za Nintendo Switch",
            "Crvene slušalice za Nintendo Switch, pogled sa strane",
        ),
        color_photos={"Plava": 1, "Crvena": 2},
    ),
    dict(
        name="Amazon Basics USB gejming slušalice",
        slug="amazon-basics-usb-gejming-slusalice",
        category="gejming-oprema",
        description=(
            "Povezuju se jednim USB kablom, bez podešavanja. Udobne su i za duge partije i za radne "
            "sastanke."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming slušalice",
            "Povezivanje": "USB-A",
            "Kompatibilnost": "PC",
        },
        variants=[
            variant("AB-USBHS", "4490.00", 10, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-usb-gejming-slusalice",
            "Crne USB gejming slušalice",
            "Crne USB gejming slušalice, jastučići",
            "Crne USB gejming slušalice sa podignutim mikrofonom",
        ),
    ),
    dict(
        name="Amazon Basics slušalica za razgovor",
        slug="amazon-basics-chat-slusalica",
        category="gejming-oprema",
        description=(
            "Slušalica za jedno uho: čujete saigrače, a i dalje čujete sobu oko sebe. Priključuje se "
            "direktno u džojstik."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming slušalica, za jedno uho",
            "Povezivanje": "3,5 mm",
            "Dužina kabla": "1,2 m",
            "Kompatibilnost": "PlayStation 4",
        },
        variants=[
            variant("AB-CHAT-CR", "1490.00", 22, Boja="Crna"),
            variant("AB-CHAT-CV", "1490.00", 0, Boja="Crvena"),
        ],
        images=photos(
            "amazon-basics-chat-slusalica",
            "Crna slušalica za razgovor",
            "Crvena slušalica za razgovor",
            "Crna slušalica za razgovor, pogled sa strane",
            "Crvena slušalica za razgovor, pogled sa strane",
        ),
        color_photos={"Crna": 1, "Crvena": 2},
    ),
    dict(
        name="Amazon Basics RGB mehanička tastatura",
        slug="amazon-basics-rgb-mehanicka-tastatura",
        category="gejming-oprema",
        description=(
            "Mehanički tasteri sa jasnim klikom, osvetljenje u svim bojama i naslon za zglobove. "
            "Svaki taster može da dobije svoju komandu."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Mehanička tastatura",
            "Osvetljenje": "RGB",
            "Povezivanje": "USB",
        },
        variants=[
            variant("AB-RGBKB", "8990.00", 9, compare_at_price="10990.00", Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-rgb-mehanicka-tastatura",
            "RGB mehanička tastatura sa osvetljenjem",
            "Mehanička tastatura, pogled iz ugla",
            "Mehanička tastatura sa kablom",
        ),
    ),
    dict(
        name="Amazon Basics gejming tastatura",
        slug="amazon-basics-gejming-tastatura",
        category="gejming-oprema",
        description=(
            "Pet posebnih tastera za makroe i osvetljenje koje menja boju. Prepoznaje 19 tastera "
            "pritisnutih u isto vreme."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Membranska tastatura",
            "Osvetljenje": "Više boja",
            "Povezivanje": "USB",
        },
        variants=[
            variant("AB-GKB", "4990.00", 16, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-gejming-tastatura",
            "Gejming tastatura sa plavim osvetljenjem",
            "Gejming tastatura sa crvenim osvetljenjem",
        ),
    ),
    dict(
        name="Aula Excalibur",
        slug="aula-excalibur",
        category="gejming-oprema",
        description=(
            "Mala mehanička tastatura za jednu ruku. Zauzima malo mesta, pa miš ima celu podlogu za "
            "sebe."
        ),
        attributes={
            "Brend": "Aula",
            "Tip": "Mehanička tastatura za jednu ruku",
            "Osvetljenje": "RGB",
            "Povezivanje": "USB",
        },
        variants=[
            variant("AULA-EXC", "5990.00", 6, Boja="Crna"),
        ],
        images=photos(
            "aula-excalibur",
            "Aula Excalibur tastatura, pogled iz ugla",
            "Aula Excalibur tastatura sa naslonom za ruku",
        ),
    ),
    dict(
        name="Logitech G613",
        slug="logitech-g613",
        category="gejming-oprema",
        description=(
            "Bežična mehanička tastatura bez kašnjenja i sa šest tastera za makroe. Dve obične "
            "baterije traju godinu i po dana."
        ),
        attributes={
            "Brend": "Logitech",
            "Tip": "Mehanička tastatura",
            "Osvetljenje": "Nema",
            "Baterija": "2 × AA, do 18 meseci",
            "Povezivanje": "USB prijemnik, Bluetooth",
            "Težina": "1,41 kg",
        },
        variants=[
            variant("G613", "12990.00", 7, Boja="Tamnosiva"),
        ],
        images=photos(
            "logitech-g613",
            "Logitech G613 bežična tastatura",
        ),
    ),
    dict(
        name="Razer BlackWidow Ultimate",
        slug="razer-blackwidow-ultimate",
        category="gejming-oprema",
        description=(
            "Mehanička tastatura sa zelenim osvetljenjem i prepoznatljivim Razer prekidačima. "
            "Izdržljiva, brza i glasna na pravi način."
        ),
        attributes={
            "Brend": "Razer",
            "Tip": "Mehanička tastatura",
            "Osvetljenje": "Zeleno",
            "Povezivanje": "USB",
            "Težina": "1,5 kg",
        },
        variants=[
            variant("RZ-BWU", "11990.00", 8, compare_at_price="13990.00", Boja="Crna"),
        ],
        images=photos(
            "razer-blackwidow-ultimate",
            "Razer BlackWidow Ultimate sa zelenim osvetljenjem",
        ),
    ),
    dict(
        name="Razer Ornata Chroma",
        slug="razer-ornata-chroma",
        category="gejming-oprema",
        description=(
            "Meki tasteri sa mehaničkim klikom. Spaja udobnost obične i brzinu mehaničke tastature."
        ),
        attributes={
            "Brend": "Razer",
            "Tip": "Mehaničko-membranska tastatura",
            "Osvetljenje": "RGB",
            "Povezivanje": "USB",
            "Dužina kabla": "2 m",
        },
        variants=[
            variant("RZ-ORN", "9490.00", 10, Boja="Crna"),
        ],
        images=photos(
            "razer-ornata-chroma",
            "Razer Ornata Chroma, pogled odozgo",
        ),
    ),
    dict(
        name="Razer DeathStalker",
        slug="razer-deathstalker",
        category="gejming-oprema",
        description=(
            "Tanka tastatura sa niskim tasterima, kao na laptopu. Tiha je, pa ne smeta ni kasno "
            "uveče."
        ),
        attributes={
            "Brend": "Razer",
            "Tip": "Membranska tastatura",
            "Osvetljenje": "Zeleno",
            "Povezivanje": "USB",
        },
        variants=[
            variant("RZ-DST", "6990.00", 3, compare_at_price="8490.00", Boja="Crna"),
        ],
        images=photos(
            "razer-deathstalker",
            "Razer DeathStalker, pogled iz ugla",
        ),
    ),
    dict(
        name="Razer DeathAdder Elite",
        slug="razer-deathadder-elite",
        category="gejming-oprema",
        description=(
            "Jedan od najprodavanijih gejming miševa na svetu. Oblik prija skoro svakoj ruci, a "
            "senzor ne promašuje."
        ),
        attributes={
            "Brend": "Razer",
            "Tip": "Gejming miš",
            "Rezolucija senzora": "16.000 DPI",
            "Osvetljenje": "RGB",
            "Povezivanje": "USB",
            "Dužina kabla": "2,1 m",
            "Težina": "105 g",
        },
        variants=[
            variant("RZ-DAE", "5990.00", 24, Boja="Crna"),
        ],
        images=photos(
            "razer-deathadder-elite",
            "Razer DeathAdder Elite, pogled iz ugla",
            "Razer DeathAdder Elite, pogled odozgo",
            "Razer DeathAdder Elite, donja strana",
        ),
    ),
    dict(
        name="Amazon Basics gejming miš 12.000 DPI",
        slug="amazon-basics-gejming-mis-12000",
        category="gejming-oprema",
        description=(
            "Devet tastera koje podešavate po želji i tegovi kojima birate težinu miša. Prekidači "
            "izdrže 50 miliona klikova."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming miš",
            "Rezolucija senzora": "12.000 DPI",
            "Osvetljenje": "RGB",
            "Povezivanje": "USB",
        },
        variants=[
            variant("AB-GM12", "3990.00", 13, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-gejming-mis-12000",
            "Gejming miš 12.000 DPI, pogled odozgo",
            "Gejming miš 12.000 DPI sa kablom",
            "Gejming miš 12.000 DPI, donja strana",
        ),
    ),
    dict(
        name="Amazon Basics gejming miš 3.200 DPI",
        slug="amazon-basics-gejming-mis-3200",
        category="gejming-oprema",
        description=(
            "Povoljan miš za početak, sa osvetljenjem u sedam boja. Brzinu menjate tasterom iza "
            "točkića."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Gejming miš",
            "Rezolucija senzora": "3.200 DPI",
            "Osvetljenje": "7 boja",
            "Povezivanje": "USB",
        },
        variants=[
            variant("AB-GM3", "1990.00", 29, compare_at_price="2490.00", Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-gejming-mis-3200",
            "Gejming miš 3.200 DPI, pogled iz ugla",
            "Gejming miš 3.200 DPI, pogled odozgo",
            "Gejming miš 3.200 DPI u sedam boja osvetljenja",
        ),
    ),
    dict(
        name="Amazon Basics gejming mikrofon",
        slug="amazon-basics-gejming-mikrofon",
        category="gejming-oprema",
        description=(
            "Savitljiv vrat dovodi mikrofon tačno ispred Vas. Priključite ga na USB i odmah radi."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Stoni mikrofon",
            "Povezivanje": "USB",
            "Kompatibilnost": "PC, Mac",
        },
        variants=[
            variant("AB-GMIC-CV", "2990.00", 11, Boja="Crvena"),
            variant("AB-GMIC-PL", "2990.00", 14, Boja="Plava"),
            variant("AB-GMIC-ZE", "2990.00", 9, Boja="Zelena"),
        ],
        images=photos(
            "amazon-basics-gejming-mikrofon",
            "Gejming mikrofon sa crvenim detaljima",
            "Gejming mikrofon sa plavim detaljima",
            "Gejming mikrofon sa zelenim detaljima",
        ),
        color_photos={"Crvena": 1, "Plava": 2, "Zelena": 3},
    ),
    dict(
        name="Amazon Basics LED podloga za miš",
        slug="amazon-basics-led-podloga",
        category="gejming-oprema",
        description=(
            "Tvrda podloga sa svetlećom ivicom: sedam boja i tri efekta, bez ikakvog programa."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Podloga za miš",
            "Dimenzije": "35 × 25 cm",
            "Osvetljenje": "7 boja",
            "Povezivanje": "USB",
        },
        variants=[
            variant("AB-LEDPAD", "2990.00", 15, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-led-podloga",
            "LED podloga za miš sa zelenim svetlom",
            "LED podloga za miš sa kablom",
            "LED podloga za miš sa crvenim svetlom",
        ),
    ),
    dict(
        name="Amazon Basics podloga za miš XXL",
        slug="amazon-basics-podloga-xxl",
        category="gejming-oprema",
        description=(
            "Velika platnena podloga koja se ne pomera, a pere se u mašini."
        ),
        attributes={
            "Brend": "Amazon Basics",
            "Tip": "Podloga za miš",
            "Dimenzije": "45 × 40 cm",
            "Materijal": "Tkanina, guma",
        },
        variants=[
            variant("AB-PADXXL", "1290.00", 41, Boja="Crna"),
        ],
        images=photos(
            "amazon-basics-podloga-xxl",
            "Crna XXL podloga za miš",
            "Crna XXL podloga za miš, savijena",
        ),
    ),
]
