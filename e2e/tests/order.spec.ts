/**
 * The money path, across both apps: a guest orders in the shop with cash on delivery, then
 * Podrška confirms the order in the panel and Magacin packs and ships it.
 */
import { SHOP } from "../playwright.config";
import { expect, panelAs, test } from "./fixtures";

test("a guest order is placed in the shop and shipped from the panel", async ({ page, browser }) => {
  // --- The shop: find the product, add it to the cart, order as a guest ---
  await page.goto(`${SHOP}/proizvodi`);
  await page
    .getByRole("link", { name: /Bežične slušalice/ })
    .first()
    .click();
  await expect(page.getByRole("heading", { level: 1, name: "Bežične slušalice" })).toBeVisible();

  await page.getByRole("button", { name: "Dodaj u korpu" }).click();
  await page.getByRole("link", { name: "Nastavi na poručivanje" }).click();

  await page.getByLabel("Email").fill("kupac-e2e@example.com");
  await page.getByLabel("Telefon").fill("064 123 4567");
  const address = page.getByRole("group", { name: "Adresa za dostavu" });
  await address.getByLabel("Ime i prezime").fill("Petra Test");
  await address.getByLabel("Ulica i broj").fill("Testna 1");
  await address.getByLabel("Poštanski broj").fill("11000");
  await address.getByLabel("Mesto").fill("Beograd");
  await page.getByRole("button", { name: "Poruči" }).click();

  await expect(page.getByRole("heading", { level: 1 })).toContainText("Hvala");
  const orderNumber = (await page.getByText(/^SR-/).first().innerText()).trim();

  // --- The panel: Podrška confirms ---
  const support = await panelAs(browser, "e2e-podrska@example.com");
  await support.getByRole("link", { name: "Porudžbine" }).click();
  await support.getByRole("link", { name: orderNumber }).click();
  await runAction(support, "Potvrdi", "Porudžbina je potvrđena.");
  await support.context().close();

  // --- The panel: Magacin packs and ships ---
  const warehouse = await panelAs(browser, "e2e-magacin@example.com");
  await warehouse.getByRole("link", { name: "Porudžbine" }).click();
  await warehouse.getByRole("link", { name: orderNumber }).click();
  await runAction(warehouse, "Spakovano", "Porudžbina je spakovana.");
  await runAction(warehouse, "Pošalji", "Porudžbina je poslata.", { "Broj pošiljke": "E2E123456789" });
  await warehouse.context().close();
});

/** Click an order button, fill its dialog, confirm, and wait for the panel's message. */
async function runAction(
  page: import("@playwright/test").Page,
  button: string,
  done: string,
  fields: Record<string, string> = {},
) {
  await page.getByRole("button", { name: button, exact: true }).click();
  const dialog = page.getByRole("dialog");
  for (const [label, value] of Object.entries(fields)) await dialog.getByLabel(label).fill(value);
  await dialog.getByRole("button", { name: button, exact: true }).click();
  await expect(page.getByText(done)).toBeVisible();
}
