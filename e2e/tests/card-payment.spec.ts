/**
 * Paying by card, across both apps: the first card is refused, the second works, and when
 * Podrška cancels the order, the money goes back. Stripe is fake on both sides (README.md).
 */
import type { Page } from "@playwright/test";

import { FAKE_STRIPE, SHOP } from "../playwright.config";
import { expect, panelAs, test } from "./fixtures";

/** Runs in the page instead of Stripe's script: plain inputs, and only what CardFields.tsx uses. */
function fakeStripeJs() {
  const placeholders = { cardNumber: "Broj", cardExpiry: "Datum", cardCvc: "Kod" };
  let card = "";

  function create(name: keyof typeof placeholders) {
    const input = document.createElement("input");
    const handlers: Record<string, (event?: object) => void> = {};
    input.placeholder = placeholders[name];
    input.addEventListener("input", () => {
      if (name === "cardNumber") card = input.value.replaceAll(" ", "");
      handlers.change?.({ complete: input.value !== "" });
    });
    return {
      on: (event: string, handler: () => void) => (handlers[event] = handler),
      mount: (box: HTMLElement) => {
        box.append(input);
        handlers.ready?.();
      },
      focus: () => input.focus(),
      destroy: () => input.remove(),
    };
  }

  async function confirmCardPayment(clientSecret: string) {
    const id = clientSecret.split("_secret_")[0];
    const response = await fetch(`https://api.stripe.com/v1/payment_intents/${id}/confirm`, {
      method: "POST",
      body: new URLSearchParams({ card }),
    });
    const data = await response.json();
    return response.ok ? { paymentIntent: data } : { error: data.error };
  }

  const Stripe = () => ({ elements: () => ({ create }), confirmCardPayment });
  Object.assign(window, { Stripe: Object.assign(Stripe, { version: "endive" }) });
}

async function useFakeStripe(page: Page) {
  await page.route("https://js.stripe.com/**", (route) =>
    route.fulfill({ contentType: "text/javascript", body: `(${fakeStripeJs.toString()})()` }),
  );
  // Through Stripe's real address, so the shop's CSP is tested too.
  await page.route("https://api.stripe.com/**", async (route) => {
    const url = route.request().url().replace("https://api.stripe.com", FAKE_STRIPE);
    const answer = await fetch(url, { method: "POST", body: new URLSearchParams(route.request().postData() ?? "") });
    await route.fulfill({
      status: answer.status,
      headers: { "Access-Control-Allow-Origin": "*", "Content-Type": "application/json" },
      body: await answer.text(),
    });
  });
}

async function fillCard(page: Page, number: string) {
  await page.getByPlaceholder("Broj", { exact: true }).fill(number);
  await page.getByPlaceholder("Datum").fill("12/34");
  await page.getByPlaceholder("Kod", { exact: true }).fill("123");
}

test("a refused card can be tried again, and a cancelled order is refunded", async ({ page, browser }) => {
  await useFakeStripe(page);

  // --- The shop: order with a card the bank refuses ---
  await page.goto(`${SHOP}/proizvod/bezicne-slusalice`);
  await page.getByRole("button", { name: "Dodaj u korpu" }).click();
  await page.getByRole("link", { name: "Nastavi na poručivanje" }).click();
  await page.getByLabel("Email").fill("kartica-e2e@example.com");
  await page.getByLabel("Telefon").fill("064 765 4321");
  const address = page.getByRole("group", { name: "Adresa za dostavu" });
  await address.getByLabel("Ime i prezime").fill("Petra Test");
  await address.getByLabel("Ulica i broj").fill("Testna 1");
  await address.getByLabel("Poštanski broj").fill("11000");
  await address.getByLabel("Mesto").fill("Beograd");
  await page.getByLabel("Karticom").check();

  await page.getByRole("button", { name: "Poruči i plati" }).click();
  await expect(page.getByText("Unesite broj kartice.")).toBeVisible(); // nothing is ordered without a card

  await fillCard(page, "4000 0000 0000 9995");
  await page.getByRole("button", { name: "Poruči i plati" }).click();

  // --- The order's page: why, and the same form again ---
  await expect(page.getByRole("heading", { level: 1 })).toHaveText("Porudžbina čeka plaćanje");
  await expect(page.getByText("Na kartici nema dovoljno sredstava.")).toBeVisible();
  await fillCard(page, "4242 4242 4242 4242");
  await page.getByRole("button", { name: /^Plati/ }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Hvala");
  await expect(page.getByText("Plaćeno karticom.")).toBeVisible();
  const orderNumber = (await page.getByText(/^SR-/).first().innerText()).trim();

  // --- The panel: Podrška cancels, the money goes back by itself ---
  const support = await panelAs(browser, "e2e-podrska@example.com");
  await support.getByRole("link", { name: "Porudžbine" }).click();
  await support.getByRole("link", { name: orderNumber }).click();
  await support.getByRole("button", { name: "Otkaži", exact: true }).click();
  const dialog = support.getByRole("dialog");
  await dialog.getByLabel("Razlog").fill("Kupac je odustao.");
  await dialog.getByRole("button", { name: "Otkaži porudžbinu" }).click();
  await expect(support.getByText("Porudžbina je otkazana, a novac je vraćen na karticu.")).toBeVisible();
  await support.context().close();

  await page.reload();
  await expect(page.getByText("Novac je vraćen na karticu.")).toBeVisible();
});
