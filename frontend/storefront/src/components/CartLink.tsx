"use client";

import { useCart } from "./CartProvider";
import styles from "./CartLink.module.css";

/**
 * The cart button: a shopping cart with the item count beside it. Nothing changes until the
 * cart has loaded, so it never flashes a 0. It opens the cart drawer; there's no cart page.
 */
export function CartLink() {
  const { cart, openDrawer } = useCart();
  const count = cart?.item_count ?? 0;

  return (
    <button
      type="button"
      className={styles.cart}
      aria-haspopup="dialog"
      aria-label={count > 0 ? `Korpa, broj proizvoda: ${count}` : "Korpa"}
      onClick={openDrawer}
    >
      <svg
        className={styles.icon}
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        strokeWidth="1.7"
        strokeLinecap="round"
        strokeLinejoin="round"
        aria-hidden="true"
        focusable="false"
      >
        <path d="M2 3h2.6l2.6 12.2h11.3L21 7H5.5" />
        <circle cx="8.6" cy="19.5" r="1.5" />
        <circle cx="17.2" cy="19.5" r="1.5" />
      </svg>
      {count > 0 && (
        // key: a new count is a new element, so the small pop plays again
        <span key={count} className={styles.count} aria-hidden="true">
          {count}
        </span>
      )}
    </button>
  );
}
