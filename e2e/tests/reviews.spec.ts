/** Reviews: a customer writes one, staff approve it, and only then does the shop show it. */
import { PANEL, SHOP } from "../playwright.config";
import { expect, onlyLocalhost, panelAs, PASSWORD, test } from "./fixtures";

const PRODUCT = `${SHOP}/proizvod/bezicne-slusalice`; // in the order seed_e2e has already delivered
const TEXT = "Zvuk je odličan, a baterija traje danima.";

test("a customer's review is shown after support approves it", async ({ page, browser }) => {
  // A guest is asked to log in, and comes back to the reviews.
  await page.goto(PRODUCT);
  const reviews = page.getByRole("region", { name: "Recenzije" });
  await reviews.getByRole("link", { name: "Prijavite se" }).click();
  await page.getByLabel("Email").fill("e2e-kupac@example.com");
  await page.getByLabel("Lozinka", { exact: true }).fill(PASSWORD);
  await page.getByRole("button", { name: "Prijavi se" }).click();
  await expect(page).toHaveURL(`${PRODUCT}#recenzije`);

  // A product they haven't received can't be reviewed.
  await page.goto(`${SHOP}/proizvod/telefon-volt`);
  await expect(reviews.getByText("Recenziju mogu da napišu kupci")).toBeVisible();

  // From the order they received, to the form.
  await page.goto(`${SHOP}/nalog/porudzbine/SR-E2E1`);
  await page.getByRole("link", { name: "Napišite recenziju" }).click();
  await reviews.getByRole("button", { name: "Napišite recenziju" }).click();
  await reviews.getByRole("button", { name: "Pošalji" }).click();
  await expect(reviews.getByText("Izaberite broj zvezdica.")).toBeVisible();
  await reviews.getByRole("radio", { name: "4 od 5, Vrlo dobro" }).check({ force: true });
  await reviews.getByLabel("Vaše iskustvo").fill(TEXT);
  await reviews.getByRole("button", { name: "Pošalji" }).click();
  await expect(reviews.getByText("Recenzija čeka odobrenje")).toBeVisible();

  // Nobody else sees it yet.
  const context = await browser.newContext();
  await onlyLocalhost(context);
  const visitor = await context.newPage();
  await visitor.goto(PRODUCT);
  await expect(visitor.getByText("Ovaj proizvod još nema recenzija.")).toBeVisible();
  await expect(visitor.getByText(TEXT)).toHaveCount(0);

  // Support finds it from the home page and approves it.
  const panel = await panelAs(browser, "e2e-podrska@example.com");
  await panel.goto(PANEL);
  await panel.getByRole("link", { name: "Recenzije, čekaju odobrenje 1" }).click();
  await expect(panel.getByText(TEXT)).toBeVisible();
  await panel.getByRole("button", { name: "Odobri: Petra Test" }).click();
  await expect(panel.getByRole("status")).toHaveText("Recenzija kupca Petra Test je objavljena.");
  await expect(panel.getByText("Nijedna recenzija ne čeka odobrenje.")).toBeVisible();

  // Now everyone does, with the stars on the product and on its card.
  await visitor.reload();
  await expect(visitor.getByRole("listitem").filter({ hasText: TEXT })).toContainText("Petra T.");
  await visitor.goto(`${SHOP}/kategorija/audio`);
  await expect(visitor.getByRole("link", { name: /Bežične slušalice.*Ocena 4,0 od 5/ })).toBeVisible();

  await context.close();
  await panel.context().close();
});
