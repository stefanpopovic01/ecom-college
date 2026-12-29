/**
 * Paying by card. The card number goes from the browser straight to Stripe and never to us:
 * the fields in CardFields are small frames from Stripe's own site. Our API decides whether
 * an order is paid, by asking Stripe; what the browser thinks only picks the message.
 */
import type { StripeError } from "@stripe/stripe-js";
import { loadStripe } from "@stripe/stripe-js/pure";

import { browserApi } from "@/lib/api/browser";
import type { components } from "@/lib/api/schema";

const publishableKey = process.env.NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY;

/** Without a key the shop takes cash on delivery only. */
export const cardPayments = Boolean(publishableKey);

let stripe: ReturnType<typeof loadStripe> | null = null;

/** Stripe's script, loaded the first time a card form is shown, once per visit. */
export function getStripe() {
  if (!publishableKey) return Promise.resolve(null);
  if (!stripe) {
    // No fraud signals: with them, Stripe follows the visitor through the shop and sets cookies.
    loadStripe.setLoadParameters({ advancedFraudSignals: false });
    // Stripe has no Serbian. All visible text is ours; this one is only read by screen readers.
    stripe = loadStripe(publishableKey, { locale: "hr" }).catch(() => {
      stripe = null; // blocked or offline: the next form tries again
      return null;
    });
  }
  return stripe;
}

/** Who asks about an order's payment: a guest by their token, a customer by the order's number. */
export type OrderKey = { token: string } | { orderNumber: string };

export type PaymentState = components["schemas"]["PaymentState"];

/** Our API's answer, after it asked Stripe. null: nobody could be reached. */
export async function askPayment(key: OrderKey): Promise<PaymentState | null> {
  try {
    const { data } =
      "token" in key
        ? await browserApi.POST("/api/orders/guest/payment/", { params: { header: { "X-Order-Token": key.token } } })
        : await browserApi.POST("/api/orders/{order_number}/payment/", {
            params: { path: { order_number: key.orderNumber } },
          });
    return data ?? null;
  } catch {
    return null;
  }
}

export const PAYMENT_FAILED = "Plaćanje nije uspelo. Pokušajte ponovo.";

/** Why a payment didn't go through. Stripe's own messages aren't in Serbian. */
export function cardErrorMessage(error: Pick<StripeError, "code" | "decline_code">) {
  switch (error.decline_code ?? error.code) {
    case "insufficient_funds":
      return "Na kartici nema dovoljno sredstava. Pokušajte drugom karticom.";
    case "expired_card":
      return "Kartica je istekla. Pokušajte drugom karticom.";
    case "incorrect_cvc":
    case "invalid_cvc":
      return "Sigurnosni kod nije ispravan. Proverite ga pa pokušajte ponovo.";
    case "incorrect_number":
    case "invalid_number":
      return "Broj kartice nije ispravan. Proverite ga pa pokušajte ponovo.";
    case "payment_intent_authentication_failure":
      return "Banka nije potvrdila da ste to Vi. Pokušajte ponovo ili koristite drugu karticu.";
  }
  if (error.code === "card_declined") {
    return "Banka je odbila karticu. Pokušajte drugom karticom ili pozovite svoju banku.";
  }
  return PAYMENT_FAILED;
}

/** A mistake in one field, while typing or when it's left. */
export function cardFieldMessage(code: string) {
  switch (code) {
    case "incomplete_number":
      return "Unesite ceo broj kartice.";
    case "invalid_number":
      return "Broj kartice nije ispravan.";
    case "incomplete_expiry":
      return "Unesite mesec i godinu.";
    case "invalid_expiry_month_past":
    case "invalid_expiry_year_past":
      return "Kartica je istekla.";
    case "invalid_expiry_year":
      return "Godina nije ispravna.";
    case "incomplete_cvc":
      return "Unesite ceo kod.";
    default:
      return "Proverite ovo polje.";
  }
}

// Checkout pays, then opens the order's page. If the card was refused, that page says why:
// the reason waits here, by order number. Lost on reload, when it's no longer news.
const problems = new Map<string, string>();

export function rememberProblem(orderNumber: string, message: string) {
  problems.set(orderNumber, message);
}

export function rememberedProblem(orderNumber: string) {
  return problems.get(orderNumber) ?? null;
}
