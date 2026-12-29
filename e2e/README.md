# Browser tests

A few tests that use the shop and the staff panel the way a person does, in a real browser
(Chromium, through Playwright). They check the paths that must never break:

- a guest orders in the shop with cash on delivery, and staff confirm, pack and ship the
  order in the panel (`tests/order.spec.ts`);
- a guest pays by card: the first card is refused, the second works, and cancelling the order
  in the panel sends the money back (`tests/card-payment.spec.ts`);
- each staff role sees only its own panel sections (`tests/panel-roles.spec.ts`).

The backend tests check the rules in detail. These check that the shop, the panel and the
API still work together, which is what usually breaks after upgrading Next, React, Vite or
Django, or after changing CORS, cookies or the CSP. Keep them few: details belong in the
backend tests, which are faster and more exact.

## Running them

Once:

```sh
createdb ecom_college_e2e              # same PostgreSQL server and login as in backend/.env
cd e2e
npm ci
npx playwright install --only-shell chromium
```

Then, from `e2e/`:

```sh
npm test                       # all of them, about a minute and a half
npx playwright test order      # only the files whose name contains "order"
npm run report                 # after a run in CI mode: the HTML report
```

A failed test leaves a screenshot and a trace in `test-results/`. Open the trace with
`npx playwright show-trace test-results/<test>/trace.zip` to step through what happened.

## What a run does

`playwright.config.ts` starts four servers, one after another, and stops them at the end:

| What   | Port | How                                                       |
|--------|------|-----------------------------------------------------------|
| Stripe | 8003 | `fake-stripe.mjs`: payments in memory, nothing leaves this computer |
| Django | 8002 | `migrate`, `createcachetable`, `seed_e2e`, then `runserver` |
| Panel  | 5175 | `vite build` into `e2e/.build/panel`, then `vite preview`  |
| Shop   | 3001 | `next build` into `frontend/storefront/.next-e2e`, then `next start` |

They don't touch the development servers (8000, 5173, 3000), their database or the shop's
own `.next` build.

`seed_e2e` empties the `ecom_college_e2e` database and loads one staff member per role, two products
and a shipping method. It refuses any database whose name doesn't end in `_e2e`. The
accounts and their password are in `backend/core/management/commands/seed_e2e.py`.

The browser may only reach localhost (`tests/fixtures.ts`): nothing goes to Cloudinary,
Google, Stripe or anywhere else, and Django runs with a fake Cloudinary account and prints emails
instead of sending them.

Stripe is fake on both sides: Django talks to `fake-stripe.mjs`, and the browser gets
`fakeStripeJs` from `tests/card-payment.spec.ts` in place of Stripe's script. So these tests
check our side of a card payment. After upgrading either Stripe package, also pay once by
hand with Stripe's test cards (4242 4242 4242 4242).
