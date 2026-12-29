/**
 * Everything that belongs to one shop rather than to the code: name, wording, contact and
 * company details. A new client means editing this file and src/app/theme.css; components
 * read from here and never hardcode a shop's details.
 *
 * The company details below are invented, for building and showing the shop. Serbian law
 * requires the seller's real details on a webshop, so they must be replaced before launch.
 * The PIB and registration number deliberately fail their check digits, so they can't
 * belong to a real company.
 */
export const shop = {
  name: "Voltaža",
  /** One sentence, used for search results and link previews. */
  description: "Telefoni, laptopovi, audio i gejming oprema, sa jasnim specifikacijama i dostavom u celoj Srbiji.",
  /** The footer's short line about the brand. */
  tagline: "Tehnika sa jasnim specifikacijama, bez sitnih slova.",
  locale: "sr-RS",
  currency: "RSD",

  /**
   * The home page's banner: one product per slide, in this order.
   *
   * title:  the page's main heading, only for screen readers and search engines
   * image:  a Cloudinary public_id. The photo needs a transparent background: it stands
   *         on stripes, so a white one would show as a box
   * zoom:   1 = as is; more when the photo has a lot of empty space around the product
   *
   * The links are typed by hand: when a product leaves the shop, change its slide too.
   */
  hero: {
    title: "Tehnika koja drži korak sa Vama",
    allProducts: { label: "Svi proizvodi", href: "/proizvodi" }, // the second button, the same on every slide
    slides: [
      {
        lead: "Snaga za ozbiljan posao",
        title: "MacBook Pro 14\"",
        text: "M1 Pro čip, mini LED ekran od 120 Hz i baterija koja izdrži ceo radni dan.",
        image: "products/seed-apple-macbook-pro-14-m1-pro-foto-1",
        zoom: 1.25,
        primary: { label: "Pogledaj MacBook", href: "/proizvod/apple-macbook-pro-14-m1-pro" },
      },
      {
        lead: "Samo Vi i muzika",
        title: "AirPods Max",
        text: "Poništavanje buke, bogat zvuk i do 20 sati slušanja sa jednim punjenjem.",
        image: "products/seed-apple-airpods-max-foto-1",
        zoom: 1.1,
        primary: { label: "Pogledaj AirPods Max", href: "/proizvod/apple-airpods-max" },
      },
      {
        lead: "Svaki kadar je važan",
        title: "iPhone 13 Pro",
        text: "Tri kamere sa trostrukim optičkim zumom i ekran koji je uvek gladak.",
        image: "products/seed-apple-iphone-13-pro-foto-1",
        zoom: 1.1,
        primary: { label: "Pogledaj iPhone", href: "/proizvod/apple-iphone-13-pro" },
      },
    ],
  },

  /**
   * The home page's "about us" banner: the shop's short story beside a photo (a Cloudinary
   * public_id). The photo needs its subject on the right and an empty, light left side,
   * because the text starts there.
   */
  about: {
    image: "site/about-devices",
    imageAlt: "Laptop, tablet, telefoni, pametni sat, slušalice, zvučnik i džojstik",
    title: "O nama",
    text: [
      "Voltaža je nastala iz jednostavne ideje: kupovina tehnike ne mora da bude komplikovana. Zato biramo proverene uređaje i uz svaki jasno navodimo specifikacije, bez sitnih slova i velikih obećanja.",
      "Bilo da tražite telefon, laptop ili slušalice, na jednom mestu vidite šta uređaj nudi i koliko košta. Ako niste sigurni šta Vam odgovara, pišite nam i pomoći ćemo Vam da izaberete.",
    ],
  },

  /**
   * The home page's FAQ: a photo beside the questions. The answers about delivery prices
   * repeat what the shipping methods in the admin say: change them together.
   */
  faq: {
    title: "Česta pitanja",
    image: "site/faq-box-glow",
    imageAlt: "Otvorena crna kutija, a ispred nje slušalice i telefon",
    imagePosition: "50% 58%",
    items: [
      {
        question: "Koliko košta dostava?",
        answer:
          "Dostava na adresu kurirskom službom košta 450 dinara, a za porudžbine od 5.000 dinara je besplatna. Porudžbinu možete i lično da preuzmete u Beogradu, bez troškova dostave.",
      },
      {
        question: "Koliko brzo stiže porudžbina?",
        answer:
          "Porudžbine primljene radnim danom do 12 časova šaljemo istog dana. Kurir ih najčešće donosi sledećeg radnog dana, a najkasnije za dva do tri radna dana.",
      },
      {
        question: "Kako se plaća?",
        answer: "Pouzećem, kada Vam kurir donese paket, ili odmah karticom pri poručivanju.",
      },
      {
        question: "Kako da pratim porudžbinu?",
        answer:
          "Čim pošaljemo paket, stiže Vam mejl sa brojem pošiljke i linkom ka porudžbini, gde u svakom trenutku vidite dokle je stigla.",
      },
      {
        question: "Mogu li da vratim proizvod?",
        answer:
          "Imate 14 dana od prijema paketa da odustanete od kupovine, bez navođenja razloga. Uređaj možete da otpakujete i pregledate, ali treba da ga vratite nekorišćenog, sa svom opremom i u originalnom pakovanju. Slušalice koje se stavljaju u uho ne možemo da primimo nazad ako je zaštitni pečat otvoren. Pišite nam i poslaćemo Vam uputstvo za povrat, a novac vraćamo najkasnije 14 dana od Vašeg zahteva.",
      },
      {
        question: "Kako da izaberem pravi uređaj?",
        answer:
          "Na stranici svakog proizvoda su njegove glavne specifikacije. Ako i dalje ne znate šta da izaberete, napišite nam za šta Vam uređaj treba i koliki Vam je budžet, i predložićemo Vam nekoliko modela.",
      },
      {
        question: "Šta ako uređaj ne radi kako treba?",
        answer:
          "Reklamaciju možete da prijavite u roku od dve godine od prijema. Pošaljite nam mejl sa brojem porudžbine i opisom problema, a odgovor dobijate najkasnije za 8 dana.",
      },
      {
        question: "Da li dobijam fiskalni račun?",
        answer: "Da, fiskalni račun dobijate uz svaku porudžbinu. Sačuvajte ga zbog eventualne reklamacije.",
      },
    ],
  },

  /**
   * The last section of the home page, just above the footer: a dark photo,
   * a short line and one button. The text sits on the left, so pick a photo whose subject
   * is on the right; imagePosition: which part of it stays in view
   * when it's cropped, as in CSS object-position (the same in `faq`).
   */
  cta: {
    image: "site/cta-devices",
    imagePosition: "80% 40%",
    title: "Vreme je za nešto novo?",
    text: "Pogledajte celu ponudu, uporedite specifikacije i pronađite uređaj koji odgovara Vašim potrebama i budžetu.",
    button: { label: "Pogledaj proizvode", href: "/proizvodi" },
  },

  /**
   * The page with every product (/proizvodi). With "Na akciji" ticked (where the home
   * page's sale row leads) it takes the sale heading instead.
   */
  allProducts: {
    title: "Svi proizvodi",
    text: "Cela ponuda na jednom mestu. Suzite izbor po kategoriji ili ceni.",
    saleTitle: "Na akciji",
    saleText: "Snižene cene, dok traju zalihe.",
  },

  /**
   * The order of the choices on a product page, by the option names used in the admin.
   * The database doesn't keep the order they were typed in. Others come after these.
   */
  optionOrder: ["Boja", "Veličina", "Dužina", "RAM", "Memorija"] as string[],

  /** The option you can see in a photo: one photo of a color serves all its sizes. */
  photoOption: "Boja",

  /**
   * The table of specifications on a product page: its heading, and the order of the rows,
   * by the names used in the admin. As above, others come after these.
   */
  specifications: {
    title: "Specifikacije",
    order: [
      "Brend",
      "Tip",
      "Ekran",
      "Rezolucija",
      "Procesor",
      "Grafika",
      "RAM",
      "Skladište",
      "Disk",
      "Kamera",
      "Operativni sistem",
      "Rezolucija senzora",
      "Osvetljenje",
      "Poništavanje buke",
      "Baterija",
      "Kapacitet",
      "Snaga",
      "Punjenje",
      "Napajanje",
      "Priključci",
      "Brzina",
      "Povezivanje",
      "Dužina kabla",
      "GPS",
      "Kompatibilnost",
      "Zaštita",
      "Vodootpornost",
      "Dimenzije",
      "Zapremina",
      "Materijal",
      "Težina",
    ] as string[],
  },

  contact: {
    // .example never belongs to anyone, so mail can't reach a stranger.
    email: "kontakt@voltaza.example",
  },

  company: {
    legalName: "Voltaža d.o.o.",
    city: "Beograd",
    pib: "112847309",
    registrationNumber: "21874658",
  },
} as const;
