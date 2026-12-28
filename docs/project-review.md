# E-commerce project review

First reviewed on 2026-12-27 against [the project decisions](decisions.md). The final review on 2026-12-28 included isolated PostgreSQL and Chromium tests at commit `581824e`.

## Status

Checked against the code on 2026-12-28.

| Finding | Status |
|---|---|
| 1. Editing a shipping method changes existing orders | **Fixed** |
| 2. Deleting a photo breaks another image | **Fixed**, including a case the review missed |
| 3. Only the grand total is compared | Left as is, on purpose |
| 4. The open-order limit isn't strict | Left as is, already an accepted limitation |
| 5. Expired access cookie can split a customer's cart | **Fixed** |
| 6. Failed logout can leave a session active | **Fixed** |
| 7. Dashboard logout leaves the staff interface visible in other tabs | **Fixed** |
| 8. Cart removal can race with checkout or quantity changes | **Fixed** |
| 9. Guest items can merge into a converted cart | **Fixed**, including the replacement cart |
| 10. Courier totals can misstate outstanding payouts | **Fixed** |
| 11. Large cart totals can exceed monetary field limits | Low priority, serializer failure reproduced |
| 12. Temporary refresh failure ends a valid session | **Fixed**, in the panel and the shop |
| 13. Database locale affects Serbian category uniqueness | Development database checked; production check in the deployment notes |
| Before launch | Still to do, at deployment |

Tests after the fixes: 968 passed (21 new); the browser tests pass too. Ruff, the API schema check and the panel's TypeScript and lint checks pass.

## Code findings

### 1. Editing a shipping method can change fulfillment for existing orders

**High priority.** Checkout saves the method name, but order processing reads the current `requires_address` flag to decide whether an order is for pickup. Staff can edit that flag. An unfulfilled delivery order could switch to the pickup workflow, or a pickup order could require shipping despite having no delivery address.

Save the fulfillment type on the order at checkout, or prevent changing it once the method has been used. Verify that editing a method leaves existing orders' available actions unchanged.

See [order creation and pickup detection](../backend/orders/services.py#L285) at lines 285–286 and 393–394, and [staff shipping fields](../backend/shipping/serializers.py#L25).

**Status: fixed.** The finding was right, but it's medium priority rather than high: only an administrator can edit a shipping method. The API now refuses to change `requires_address` once any order uses the method (400 on that field), and the panel shows under the checkbox: "Metoda već ima porudžbine, pa ovo ne može da se promeni. Dodajte novu metodu, a ovu isključite." Every other field can still change, and the flag can still change on a method with no orders. The Django admin follows the same rule: for a method with orders the field is read-only. Both places ask `ShippingMethod.has_orders()`. We chose this over storing the flag on each order, which needs a migration and a backfill for the same protection. See `StaffShippingMethodSerializer.validate`, `get_readonly_fields` in `shipping/admin.py` and five new tests in `shipping/tests/test_shipping.py` (three for the API, two for the admin).

### 2. Deleting one photo can break another product's image

**Medium priority.** Multiple records can reference the same Cloudinary public ID. Removing one product image schedules deletion of the underlying file without checking for other references. This can happen within a single shop even with separate Cloudinary accounts for each client.

Enforce exclusive ownership or delete the file only after the last reference is removed. Include category images in the check. Verify with two products referencing the same test asset.

See [image attachment](../backend/catalog/staff_serializers.py#L462), [deletion](../backend/catalog/staff_views.py#L382) and [image fields](../backend/catalog/models.py#L20).

**Status: fixed.** Two products sharing one photo is unlikely, because the panel uploads a new file every time. But the review missed the common case: past orders keep the product's main photo as their thumbnail, with the same `public_id`. Deleting or replacing a product photo deleted the file and broke that thumbnail on every past order. Before deleting a file, the delete now checks order items, other product photos and category pictures, and keeps the file if any of them still uses it. Product and category rows don't always store the bare `public_id` (a row saved again is written back as `image/upload/products/abc`), so they're compared by the parsed `public_id`. The trade-off: photos of products that were ever ordered stay in Cloudinary for good, which the order history needs. See `_file_still_used` in `catalog/staff_views.py` and four new tests in `catalog/tests/test_staff_images.py`.

### 3. Checkout can accept a changed price breakdown

**Business decision.** Checkout compares only the grand total against the customer's preview. If the subtotal rises by 200 RSD and shipping falls by 200 RSD, checkout can proceed with a different breakdown. The customer still pays the total they approved.

If the entire breakdown must match, compare the submitted quote with the recalculated components and request confirmation when they differ. Test with offsetting changes.

See [storefront submission](../frontend/storefront/src/components/Checkout.tsx#L172) and [backend comparison](../backend/orders/services.py#L270).

**Status: left as is.** The customer pays exactly the total they approved, and every amount on the order is calculated by the server. For the breakdown to change while the total stays the same, two prices would have to change by the same amount between the preview and the order. The rare case isn't worth an extra confirmation step at checkout.

### 4. Concurrent checkouts can exceed the open-order limit

**Known limitation.** Two different carts can pass the same open-order check before either order commits. This matters if the shop relies on a strict limit for cash-on-delivery orders.

Decide whether occasional overruns are acceptable. If the limit must be strict, coordinate concurrent checks for the same customer identifiers and test two carts competing for the last allowed order.

See [open-order check](../backend/orders/services.py#L176).

**Status: left as is.** This was already decided and is written in the docstring of `_check_open_orders`: the limit is there to stop a script placing hundreds of fake cash-on-delivery orders, not to be exact. Two checkouts at the very same moment ending one order over the limit is harmless. A strict limit would need a lock per email and phone, which is more code for no real gain.

## Before launch

- **Replace demo seller details.** [Storefront configuration](../frontend/storefront/src/config/shop.ts#L1) identifies the company information as fictional and the registration identifiers as deliberately invalid. Verify the published footer and legal pages.
- **Verify production settings.** Django's local deployment check failed because the default mail backend is development-only. Warnings included insecure cookie settings, localhost storefront and dashboard URLs, and the default admin path. These findings apply to the local environment. Run `python manage.py check --deploy` with production settings and verify email delivery, HTTPS links and secure cookies. The custom admin path is a separate hardening measure.
- **Check deployment order.** The storefront build fetches data from the API. Verify that the production API is reachable from the build environment before deploying the storefront.
- **Check email latency.** Order emails run after commit but within the checkout request. Slow mail delivery can delay confirmation after the order is saved. Measure response time with a slow test mail backend and consider background delivery.

The last two items are documented operational dependencies in [deployment notes](decisions.md#deployment-notes).

**Status: still to do, at deployment.** All four are right, and none of them is a code change now:

- The seller details in `shop.ts` must be replaced with the client's real ones before launch.
- `check --deploy` fails locally because the local `.env` is for development. It will be run with production settings during deployment.
- The build order and the email delay are already in the deployment notes. With a normal SMTP provider the confirmation email adds under a second to checkout, so a background queue isn't worth it yet. If checkout gets slow because of email, that's the time to add one.

## Verification scope

Django's standard system check and both frontend application TypeScript checks passed. The local Django deployment check failed as described above.

The final run passed all 967 backend tests, including concurrency tests, and all five existing Playwright tests. Both frontends built with test settings and passed type and lint checks. Django found no missing migrations. The two additional browser checks described in findings 7 and 12 were temporary. Live integrations, production settings and dependency vulnerabilities remain unverified.

## Follow-up review — 2026-12-28

Findings 5–10 began with code inspection. The status notes record subsequent checks. For finding 11, only the decimal serialization failure was reproduced locally.

### 5. An expired access cookie can split a customer's cart

**Investigate before launch.** The browser drops the access cookie after 10 minutes. The refresh cookie lasts 14 days. The storefront refreshes on HTTP 401, but the cart endpoint accepts anonymous requests. After an idle period, adding an item can create a guest cart while the page still shows the customer as signed in. Their original items remain in the account cart.

When a login hint exists, resolve the session before sending a cart request that could succeed anonymously. Verify by leaving a signed-in tab idle past access expiry, then adding another item. Both items should appear in the same account cart.

See [cookie lifetime](../backend/accounts/cookies.py), [browser refresh logic](../frontend/storefront/src/lib/api/browser.ts#L78), [cart provider](../frontend/storefront/src/components/CartProvider.tsx#L39) and [cart selection](../backend/cart/services.py#L76).

**Status: fixed.** Confirmed, and it reached checkout too: a customer who spent more than 10 minutes on the checkout form got `cart_not_found` when ordering, and the page then showed an empty cart. The fix is on the API instead of the storefront: the access cookie now lives as long as the refresh cookie (14 days), while the token inside still expires after 10 minutes. The browser keeps sending the expired token, the API answers 401, and the refresh that both frontends already do on a 401 renews the login and repeats the request. No frontend change was needed. Nobody stays logged in for longer: an expired token is refused like any other, and logout clears both cookies. See `set_auth_cookies` in `accounts/cookies.py` and three new tests in `accounts/tests/test_auth_cookies.py` (an expired cookie on the cart, checkout and the preview answers 401 and starts no guest cart).

### 6. Failed logout can leave a session active

**Investigate before launch.** Both applications clear local login state even if the logout request fails. If the request never reaches the API, the browser may retain valid cookies. On a shared computer, reloading the dashboard after reconnecting could restore the previous staff session.

Hide sensitive data immediately, show when sign-out is unconfirmed and offer a retry. Test both applications by disconnecting before logout, reconnecting and checking that a successful retry ends the session across a reload.

See [dashboard logout](../frontend/dashboard/src/auth/StaffProvider.tsx#L38) and [storefront logout](../frontend/storefront/src/components/AccountProvider.tsx#L97).

**Status: fixed.** Confirmed; both apps did it on purpose, assuming the cookies would expire soon, but the refresh cookie lasts 14 days. Now `logOut` in both apps returns whether the API ended the session, and forgets the login only then. Without an answer the person stays logged in, and "Odjava nije uspela. Proverite vezu i pokušajte ponovo." appears under the button: on the shop's account page, in the panel's sidebar (scrolled into view, since the sidebar can be taller than the window) and on the panel's "no access" screen. We chose not to hide the page meanwhile, as the review suggested: it would look logged out while the session goes on. After an account deletion the shop forgets the login without waiting (`forgetLogin`), because the deletion's answer already cleared the cookies. Checked in a real browser with the logout request blocked, then let through: the message shows, a reload is still logged in, and the retry logs out for good in both apps. That check was a throwaway test and isn't kept.

### 7. Dashboard logout can leave customer data visible in other tabs

Logging out clears the current tab's query cache. Another dashboard tab can continue showing previously loaded orders and customer details until it checks authentication again. This concerns data already on screen.

Broadcast logout to other dashboard tabs and clear each tab's staff state and cache. Open an order in one tab, sign out in another and verify the first tab hides the order without a reload.

See [dashboard staff state](../frontend/dashboard/src/auth/StaffProvider.tsx) and [storefront tab synchronization](../frontend/storefront/src/components/AccountProvider.tsx#L74).

**Confirmed in Chromium.** Interrupting logout displayed a warning and retry succeeded. The second tab still showed the staff menu after 1.5 seconds. Reloading it required login. The test verified stale interface state only. It did not check whether an open customer record remained visible.

**Status: fixed.** A successful logout now sends a message on a `BroadcastChannel`, and every other panel tab clears its query cache and shows the login page without a reload, the same path the panel already took when the client found the login gone mid-session. The message carries no data; the cookies are already cleared for all tabs. A logout that fails (no answer) sends nothing, so the other tabs stay as logged in as the session really is. Logging in isn't broadcast: a tab left on the login page shows nothing private. Checked in Chromium with a throwaway test: the second tab, open on the orders list, switched to the login page by itself after logout in the first; the same test fails with the old code. See `otherTabs` and `logOut` in `frontend/dashboard/src/auth/StaffProvider.tsx`.

### 8. Cart removal can race with checkout or quantity changes

Removal deletes the item without locking the cart or checking that it is still active. Checkout may already have read the item when removal reports success. A quantity update can also try to save an item that another request has deleted.

Lock the active cart before removal and re-read the item under that lock for both removal and quantity updates. Test concurrent deletion against checkout and against a quantity update. A stale operation should receive a clear response without a server error.

See [cart mutations](../backend/cart/services.py#L126), [item lookup](../backend/cart/views.py#L63) and [checkout](../backend/orders/services.py#L251).

**Status: fixed.** Both cases were confirmed. Removal now takes the cart lock and checks the cart is still active, like adding and quantity changes already did: if checkout ordered the cart while it waited, it's refused with `cart_not_active` (400). A quantity change reads its line again under the lock and answers 404 if another tab removed it, instead of a 500. The storefront already reloads the cart on both answers, so it needed no change. Removing a line that's already gone succeeds. See `remove_item` and `set_quantity` in `cart/services.py`, the two views in `cart/views.py`, and four new tests in `cart/tests/test_cart.py` (three fail with the old code; the fourth guards the "already gone" case). The removal endpoint's 400 is now in the API schema, and both frontends' types are regenerated.

### 9. Guest items can merge into a converted cart

The merge selects an active customer cart before locking it and discards the freshly locked row. If checkout converts that cart while the merge waits, guest items can be written to the converted cart. The merge then closes the guest cart, leaving those items out of the active cart.

Recheck the destination status under lock. If it changed, obtain an active destination before closing the guest cart. Test a merge that waits for checkout to commit and verify the guest items remain available exactly once.

See [guest cart merge](../backend/cart/services.py#L155).

**Status: fixed.** Confirmed. The merge now keeps the row it locks and checks its status: if checkout converted the cart while the merge waited, the guest items go into a new active cart (`get_or_create`, as at the start of the merge). The guest cart is closed only after that, so the items are available exactly once. See `merge_guest_cart` in `cart/services.py` and a new test in `cart/tests/test_cart_concurrency.py`: one thread holds the customer's cart lock and converts it while the merge waits. It fails with the old code (the items land in the ordered cart).

**Remaining risk for finding 9 — low priority, unconfirmed.** If checkout converted the original cart, [the fallback lookup](../backend/cart/services.py#L175) can return a replacement cart another request already created. The merge does not explicitly lock that existing row before copying items. A second checkout could convert it during the merge. Lock and recheck the replacement before writing. Extend the concurrency test to cover a replacement created by another request and verify each guest item appears exactly once across active carts and orders.

**Status: fixed.** Real, though it needs two checkouts and a new cart from another tab during one login. The merge now locks the replacement cart and checks its status as it does for the first one, in a loop: if that one was ordered too, it takes the next active cart. Each round needs a checkout the customer placed, so the loop ends. A second thread test in `cart/tests/test_cart_concurrency.py` holds the replacement's lock in a second checkout while the merge reaches it (a wrapper around `get_or_create` fixes the timing). It fails with the old code: the guest items landed in the second ordered cart.

### 10. Courier totals can misstate outstanding payouts

The dashboard's **Kod kurira** figure includes unpaid, shipped or delivered cash-on-delivery orders. Two cases can distort the total.

- A collected pickup awaiting payment confirmation counts as money with a courier.
- A delivered order returned before the courier pays out disappears from the figure even though the payment can still be pending.

Exclude pickups and account for pending courier payouts after delivery returns. Test both cases alongside a parcel returned undelivered, where the courier collected no cash.

See [dashboard figure](../frontend/dashboard/src/home/OrderFigures.tsx#L39), [statistics filter](../backend/orders/stats.py#L25) and [payment eligibility](../backend/orders/services.py#L437).

**Status: fixed.** Both cases were confirmed. "Kod kurira" now counts the same orders "Označi kao plaćeno" accepts (`_can_be_marked_paid`), minus pickup: cash on delivery, sent by courier, not marked paid, and either shipped, delivered, or returned after delivery with the payout still pending. A parcel returned undelivered drops out by itself, because its payment is marked failed when it comes back. The pending payment is checked with `Exists` instead of a join, so an order with more than one payment row is never counted twice. Still one query. See `WITH_COURIERS` in `orders/stats.py` and two new tests in `orders/tests/test_staff_orders_api.py`, which fail with the old filter.

### 11. Large cart totals can exceed monetary field limits

**Low priority.** Unit prices and totals both allow ten digits including two decimal places. Ten items at 10,000,000.00 RSD each yield 100,000,000.00 RSD, above the 99,999,999.99 RSD maximum. A DRF decimal field with these settings raised `decimal.InvalidOperation` when serializing that total.

Either validate the aggregate limit before accepting cart changes or widen aggregate fields consistently across the API and database. Test the maximum and one cent above it through cart, preview and checkout.

See [unit price](../backend/catalog/models.py#L76), [cart subtotal](../backend/cart/serializers.py#L79), [checkout totals](../backend/orders/serializers.py#L81) and [order money fields](../backend/orders/models.py#L12).

## Final review — 2026-12-28

### 12. A temporary refresh failure can end a valid session

**Medium priority.** In Chromium, the dashboard had a valid refresh cookie. With a simulated HTTP 401 on the staff identity request and HTTP 503 on refresh, the client retried the identity request. A second 401 triggered a real logout, which returned 200 and cleared the refresh cookie. This happened without the user choosing to sign out.

The [dashboard client](../frontend/dashboard/src/lib/api/client.ts#L70) discards the refresh result. The [storefront client](../frontend/storefront/src/lib/api/browser.ts#L68) uses the same logic, though only the dashboard was tested in Chromium.

Preserve the session when refresh encounters a network error, HTTP 429 or a server error. Keep the retry for concurrent refreshes in other tabs. Test both clients with a temporary outage followed by recovery, and separately confirm that revoked credentials still lead to sign-in.

**Status: fixed.** Confirmed, and more likely than a deploy outage alone suggests: the refresh endpoint is throttled per IP, so customers sharing a mobile or office IP could hit the 429 together and all be logged out. Both clients now look at the refresh's answer. Only a 401 leads to the retry, and a second 401 to logout, as before, so another tab's concurrent refresh and revoked credentials work as they did. On a 429 or a server error the client keeps the cookies and returns the refresh's own answer instead of the 401, because both apps read a 401 from "who am I" as logged out: the panel now shows its "can't reach the server" screen, and the shop treats the visitor as a guest for that page but keeps the login hint. With no answer at all the request fails like any offline request. The shop's `loadUser` also clears the login hint only on a 401 now, not on any failed answer. Checked in Chromium with throwaway tests: in the panel, a 503, a 429 and no answer each kept the session, and a reload after recovery showed the panel; a 401 from refresh still logged out and showed the login page. The shop behaved the same for 503 and 401. The 503 checks failed against the old code. See `refreshLogin` and `panelFetch` in the panel's `lib/api/client.ts`, `shopFetch` in the shop's `lib/api/browser.ts`, and `loadUser` in `AccountProvider.tsx`.

### 13. PostgreSQL locale affects Serbian category uniqueness

**Verify before launch.** With PostgreSQL's `C` locale, the [duplicate category test](../backend/catalog/tests/test_staff_categories.py#L127) received HTTP 201 when creating `žene` alongside `Žene` under the same parent. With `en_US.utf8`, the API returned the expected HTTP 400. The [API lookup](../backend/catalog/staff_serializers.py#L71) and [database constraint](../backend/catalog/models.py#L30) both rely on database case conversion.

Check the production database's effective collation and case handling. Run the category test in staging with the same database settings and include pairs using Č, Ć, Š and Đ. Check for existing duplicates before changing how uniqueness is enforced.

**Status: a deployment check, no code change.** Right: the case handling is PostgreSQL's. The development database uses `en_US.UTF-8`, and `SELECT lower('ŽČĆŠĐ')` there returns `žčćšđ`. Only the plain `C` or `POSIX` locale fails; `C.UTF-8` and ICU locales work. The deployment notes in `decisions.md` now have that query as a step, and what to do if it fails: create the database with a UTF-8 or ICU locale before the first migration, since an existing database's locale can't be changed. Doing the lowercasing in Python instead would not help on its own, because the database constraint would still use PostgreSQL's `lower()`.
