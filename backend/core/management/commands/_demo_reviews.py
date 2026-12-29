"""What the invented customers of seed_demo say. Texts avoid "kupio/kupila", so any name can sign them."""

# By stars. Used for any product.
ANY = {
    5: ["Stiglo za dva dana, sve kao na slici. Preporuka!",
        "Odličan odnos cene i kvaliteta, bez ijedne zamerke.",
        "Radi savršeno već nekoliko nedelja. Pakovanje uredno, dostava brza.",
        "Tačno ono što je trebalo. Sve pohvale i za prodavnicu.",
        "Kvalitet izrade je iznad očekivanja, deluje kao mnogo skuplji proizvod.",
        "Kupljeno za poklon i slavljenik je oduševljen.",
        "Posle dužeg traženja, ovo je bio pravi izbor. Vredi svaki dinar.",
        "Sve ispravno i originalno zapakovano, garancija overena. Svaka čast."],
    4: ["Veoma dobar proizvod, samo je kutija stigla malo ulubljena.",
        "Zadovoljstvo je veliko, jedino bi uputstvo na srpskom dobro došlo.",
        "Radi kako treba. Zvezdica manje jer je dostava kasnila jedan dan.",
        "Dobar kvalitet za ovu cenu, sitnice mogu bolje.",
        "Ispunjava očekivanja. Boja je malo tamnija nego na slici, ali ne smeta.",
        "Solidno i pouzdano, preporučujem za svakodnevnu upotrebu."],
    3: ["Korektno za te pare, ali ništa posebno.",
        "Radi, ali su očekivanja bila malo veća posle čitanja opisa.",
        "U redu je za povremenu upotrebu, za ozbiljnije potrebe uzmite jači model."],
    2: ["Radi, ali izrada deluje jeftino. Za ovu cenu se može naći bolje.",
        "Nije ono što se očekivalo iz opisa. Povraćaj je bar prošao bez problema."],
    1: ["Prestalo da radi posle nedelju dana. Reklamacija je u toku."],
}

# Good words that only fit one category (its slug, or the slug of the one above).
BY_CATEGORY = {
    "mobilni-telefoni": ["Baterija bez problema izdrži ceo dan, a kamera je odlična i uveče.",
                         "Ekran je prelep, a telefon brz i posle svih ažuriranja.",
                         "Prelazak sa starog telefona gotov za pola sata. Sve radi glatko."],
    "laptopovi": ["Tih je, brz i ne greje se ni posle celog dana rada.",
                  "Odličan za fakultet i posao, a dovoljno lagan za svaki dan u rancu.",
                  "Pali se za par sekundi, tastatura je veoma prijatna za kucanje."],
    "tableti": ["Savršen za gledanje serija i beleške na predavanjima.",
                "Deca ga koriste za školu, baterija traje danima."],
    "pametni-satovi": ["Precizno meri korake i san, a obaveštenja stižu na vreme.",
                       "Udoban je i preko noći, a baterija traje duže nego što piše."],
    "slusalice": ["Zvuk je čist, a bas dubok bez preterivanja. Udobne i posle više sati.",
                  "U prevozu se spoljna buka skoro i ne čuje. Preporuka za svakodnevnu vožnju."],
    "zvucnici": ["Iznenađujuće jak zvuk za ovu veličinu, dovoljno i za društvo u dvorištu.",
                 "Povezuje se iz prve, a muzika zvuči puno i na maloj jačini."],
    "gejming": ["Posle prvih nekoliko sati igranja, nema nazad na staru opremu.",
                "Nikakvog kašnjenja, sve reaguje odmah. Za igru odlično.",
                "Izrada čvrsta i leži dobro u ruci i posle celog vikenda igranja."],
    "misevi-i-tastature": ["Tiho i precizno, idealno za kancelariju.", "Prijatno pod prstima, posao ide brže."],
    "punjaci-i-baterije": ["Puni brzo i ne greje se. Stalno je u torbi."],
    "torbe-i-stalci": ["Čvrsto i uredno napravljeno, tačno kao na slikama. U stalnoj upotrebi."],
    "memorija-i-povezivanje": ["Brzine su kao što je navedeno, prenos velikih fajlova gotov za tren."],
    "kamere-i-mikrofoni": ["Slika oštra, zvuk čist. Kolege su odmah primetile razliku na sastancima."],
}

# What staff turn down: (stars, text).
REJECTED = [
    (1, "Kada stiže moja porudžbina? Zovem već dva dana, javite se!!!"),
    (5, "Isti ovakav prodajem povoljnije, poruka u inbox za cenu i slike."),
    (1, "Kurir je bio neljubazan, a prodavnica nema veze sa životom, sramota!"),
    (3, "test test test 123"),
]
