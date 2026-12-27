# E-commerce project review

Reviewed on 2026-12-27 against [the project decisions](decisions.md). The findings below come from code inspection and local checks. The failure scenarios have not been reproduced in a running shop.

## Status

Checked against the code on 2026-12-28.

| Finding | Status |
|---|---|
| 1. Editing a shipping method changes existing orders | **Fixed** |
| 2. Deleting a photo breaks another image | **Fixed**, including a case the review missed |
| 3. Only the grand total is compared | Left as is, on purpose |
| 4. The open-order limit isn't strict | Left as is, already an accepted limitation |
| Before launch | Still to do, at deployment |

Tests after the fixes: 957 passed (10 new). Ruff, the API schema check and the panel's TypeScript and lint checks pass.

## Code findings

### 1. Editing a shipping method can change fulfillment for existing orders

**High priority.** Checkout saves the method name, but order processing reads the current `requires_address` flag to decide whether an order is for pickup. Staff can edit that flag. An unfulfilled delivery order could switch to the pickup workflow, or a pickup order could require shipping despite having no delivery address.

Save the fulfillment type on the order at checkout, or prevent changing it once the method has been used. Verify that editing a method leaves existing orders' available actions unchanged.

See [order creation and pickup detection](../backend/orders/services.py#L285) at lines 285–286 and 393–394, and [staff shipping fields](../backend/shipping/serializers.py#L25).

**Status: fixed.** The finding was right, but it's medium priority rather than high: only an administrator can edit a shipping method. The API now refuses to change `requires_address` once any order uses the method (400 on that field), and the panel shows under the checkbox: "Metoda već ima porudžbine, pa ovo ne može da se promeni. Dodajte novu metodu, a ovu isključite." Every other field can still change, and the flag can still change on a method with no orders. The Django admin follows the same rule: for a method with orders the field is read-only. Both places ask `ShippingMethod.has_orders()`. We chose this over storing the flag on each order, which needs a migration and a backfill for the same protection. See `StaffShippingMethodSerializer.validate` `get_readonly_fields` in `shipping/admin.py`, and five new tests in `shipping/tests/test_shipping.py` (three for the API, two for the admin).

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

Production builds, database concurrency tests, browser flows, live integrations and dependency vulnerability checks were not run. Production readiness remains unverified.
