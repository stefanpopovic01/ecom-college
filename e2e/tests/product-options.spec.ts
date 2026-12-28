/**
 * The choices on a product page: color and storage are separate, but not every combination
 * exists. The test phone (seed_e2e) comes in black with 128 or 256 GB, in blue only with
 * 256 GB, and in red, which is sold out.
 */
import { SHOP } from "../playwright.config";
import { expect, test } from "./fixtures";

test("color and storage are chosen separately and the right variant goes to the cart", async ({ page }) => {
  await page.goto(`${SHOP}/proizvod/telefon-volt`);

  const color = page.getByRole("group", { name: "Boja" });
  const storage = page.getByRole("group", { name: "Memorija" });
  const main = page.getByRole("main");

  await expect(color.getByRole("radio", { name: "Crna" })).toBeChecked();
  await expect(storage.getByRole("radio", { name: "128 GB" })).toBeChecked();
  await expect(color.getByRole("radio", { name: "Crvena" })).toBeDisabled();

  // Blue has no 128 GB: choosing it moves the storage to 256 GB.
  await color.getByText("Plava").click();
  await expect(color.getByRole("radio", { name: "Plava" })).toBeChecked();
  await expect(storage.getByRole("radio", { name: "256 GB" })).toBeChecked();
  await expect(main.getByText(/36\.000/).first()).toBeVisible();

  // And back: 128 GB exists only in black.
  await storage.getByText("128 GB").click();
  await expect(color.getByRole("radio", { name: "Crna" })).toBeChecked();

  // Black has both sizes, so the color stays.
  await storage.getByText("256 GB").click();
  await expect(color.getByRole("radio", { name: "Crna" })).toBeChecked();
  await expect(main.getByText(/35\.000/).first()).toBeVisible();

  await page.getByRole("button", { name: "Dodaj u korpu" }).click();
  await expect(page.getByRole("dialog").getByText("Crna, 256 GB")).toBeVisible();
});

test("the specifications are all visible, in the shop's order", async ({ page }) => {
  await page.goto(`${SHOP}/proizvod/telefon-volt`);

  const specifications = page.getByRole("region", { name: "Specifikacije" });
  await expect(specifications.getByRole("term")).toHaveText(["Brend", "Ekran", "Težina"]);
  await expect(specifications.getByText('6,1" OLED')).toBeVisible();
});
