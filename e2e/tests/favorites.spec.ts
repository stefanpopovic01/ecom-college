/** Favorites: a guest is asked to log in first, then the heart, the header and the page agree. */
import { SHOP } from "../playwright.config";
import { expect, PASSWORD, test } from "./fixtures";

test("a guest clicks a heart, logs in, and finds the product in favorites", async ({ page }) => {
  await page.goto(`${SHOP}/kategorija/audio`);
  await page.getByRole("button", { name: "Omiljeno: Bežične slušalice" }).click();

  await expect(page.getByRole("heading", { level: 1, name: "Prijava" })).toBeVisible();
  await page.getByLabel("Email").fill("e2e-kupac@example.com");
  await page.getByLabel("Lozinka", { exact: true }).fill(PASSWORD);
  await page.getByRole("button", { name: "Prijavi se" }).click();

  // Back on the category page, with the heart they clicked already filled.
  await expect(page).toHaveURL(`${SHOP}/kategorija/audio`);
  await expect(page.getByRole("button", { name: "Omiljeno: Bežične slušalice" })).toHaveAttribute("aria-pressed", "true");

  // A second product, from its own page.
  await page.goto(`${SHOP}/proizvod/telefon-volt`);
  const phoneHeart = page.getByRole("button", { name: "Omiljeno: Telefon Volt" });
  await expect(page.getByRole("link", { name: "Omiljeno, broj proizvoda: 1" })).toBeVisible();
  await phoneHeart.click();
  await expect(phoneHeart).toHaveAttribute("aria-pressed", "true");

  await page.getByRole("link", { name: "Omiljeno, broj proizvoda: 2" }).click();
  await expect(page.getByRole("heading", { level: 1, name: "Omiljeno" })).toBeVisible();
  const cards = page.getByRole("main").getByRole("heading", { level: 3 });
  await expect(cards).toHaveText(["Telefon Volt", "Bežične slušalice"]); // last saved first

  // Removed here, it's gone after a reload too.
  await page.getByRole("button", { name: "Omiljeno: Telefon Volt" }).click();
  await expect(cards).toHaveText(["Bežične slušalice"]);
  await expect(page.getByRole("link", { name: "Omiljeno, broj proizvoda: 1" })).toBeVisible();
  await page.reload();
  await expect(cards).toHaveText(["Bežične slušalice"]);
});
