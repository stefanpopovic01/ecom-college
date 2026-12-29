/**
 * A stand-in for Stripe's API, for the browser tests: the few requests our backend
 * (backend/orders/stripe_api.py) and the card form make, with the payments kept in memory.
 * The card number 4242 4242 4242 4242 is accepted, any other refused.
 */
import { createServer } from "node:http";

const intents = new Map();

function stripeError(status, error) {
  return [status, { error: { type: "invalid_request_error", message: error.code, ...error } }];
}

function answer(method, path, form) {
  if (path === "/") return [200, {}]; // Playwright asks if we're up
  if (method === "POST" && path === "/v1/refunds") {
    const intent = intents.get(form.get("payment_intent"));
    if (intent?.status !== "succeeded") return stripeError(400, { code: "resource_missing" });
    if (intent.refunded) return stripeError(400, { code: "charge_already_refunded" });
    intent.refunded = true;
    return [200, { id: `re_${intent.id}`, object: "refund", status: "succeeded" }];
  }
  if (method === "POST" && path === "/v1/payment_intents") {
    const id = `pi_e2e_${intents.size + 1}`;
    intents.set(id, {
      id,
      object: "payment_intent",
      status: "requires_payment_method",
      amount: Number(form.get("amount")),
      amount_received: 0,
      currency: form.get("currency"),
      client_secret: `${id}_secret_e2e`,
    });
    return [200, intents.get(id)];
  }

  const [, id, action] = path.match(/^\/v1\/payment_intents\/(\w+?)(?:\/(confirm|cancel))?$/) ?? [];
  const intent = intents.get(id);
  if (!intent) return stripeError(404, { code: "resource_missing" });
  if (!action) return [200, intent];
  if (intent.status !== "requires_payment_method") return stripeError(400, { code: "payment_intent_unexpected_state" });
  if (action === "cancel") {
    intent.status = "canceled";
  } else if (form.get("card") === "4242424242424242") {
    intent.status = "succeeded";
    intent.amount_received = intent.amount;
  } else {
    return stripeError(402, { type: "card_error", code: "card_declined", decline_code: "insufficient_funds" });
  }
  return [200, intent];
}

createServer(async (request, response) => {
  let body = "";
  for await (const chunk of request) body += chunk;
  const [status, data] = answer(request.method, request.url, new URLSearchParams(body));
  response.writeHead(status, { "Content-Type": "application/json" }).end(JSON.stringify(data));
}).listen(8003, "localhost");
