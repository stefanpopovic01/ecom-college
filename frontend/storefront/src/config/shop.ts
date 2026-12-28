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
   * The big first screen of the home page. `video` is a Cloudinary public_id; any clip
   * works, it's cropped to fill the screen. Keep it short, slow and without sound.
   */
  hero: {
    video: "site/hero-serum",
    title: "Tehnika koja drži korak sa Vama",
    text: "Telefoni, laptopovi, slušalice i oprema za gejming. Uporedite specifikacije i izaberite ono što Vam zaista treba.",
    primary: { label: "Pogledaj proizvode", href: "/proizvodi" },
    secondary: { label: "Na akciji", href: "/proizvodi?na-akciji=1" },
  },

  /**
   * The home page's "about us" section: a full-width photo (a Cloudinary public_id) with
   * the shop's short story on a card.
   *
   * imagePosition: which part of the photo stays in view when the band crops it, as in CSS
   * object-position ("center 70%" keeps the lower part). Depends on where the subject is.
   */
  about: {
    image: "site/about-bottles",
    imageAlt: "Radni sto sa laptopom, telefonom i slušalicama",
    imagePosition: "60% 72%",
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
    image: "site/faq",
    imageAlt: "Slušalice i pametni sat na radnom stolu",
    imagePosition: "55% center",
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
        answer: "Plaćate pouzećem: iznos porudžbine dajete kuriru kada Vam donese paket.",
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
   * The last section of the home page, just above the footer: a photo under a black veil,
   * a short line and one button. The text sits on the left, so pick a photo whose subject
   * is on the right; imagePosition works as in `about`.
   */
  cta: {
    image: "site/cta",
    imagePosition: "60% center",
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
