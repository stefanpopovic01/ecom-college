/**
 * What every test shares: the browser may only talk to the test servers on localhost, and
 * staff log in to the panel the way a person does.
 */
import { test as base, type Browser, type BrowserContext, type Page, expect } from "@playwright/test";

import { PANEL } from "../playwright.config";

/** The seed_e2e password (backend/core/management/commands/seed_e2e.py). */
export const PASSWORD = "e2e-test-password";

/**
 * Anything outside localhost is refused: Cloudinary (no test may upload to or read from the
 * client's account), Google's sign-in script, and anything else a page might reach for. A
 * test then never depends on, or sends anything to, another site.
 */
export async function onlyLocalhost(context: BrowserContext) {
  await context.route(
    (url) => url.hostname !== "localhost",
    (route) => route.abort(),
  );
}

export const test = base.extend({
  context: async ({ context }, use) => {
    await onlyLocalhost(context);
    await use(context);
  },
});

export { expect };

/**
 * A separate browser (its own cookies) logged in to the panel as this staff member. Separate,
 * because the shop and the panel are both on localhost and would otherwise share login cookies.
 */
export async function panelAs(browser: Browser, email: string): Promise<Page> {
  const context = await browser.newContext();
  await onlyLocalhost(context);
  const page = await context.newPage();
  await page.goto(`${PANEL}/prijava`);
  await page.getByLabel("Email").fill(email);
  await page.getByLabel("Lozinka", { exact: true }).fill(PASSWORD);
  await page.getByRole("button", { name: "Prijavi se" }).click();
  await expect(page.getByRole("navigation", { name: "Glavni meni" })).toBeVisible();
  return page;
}
