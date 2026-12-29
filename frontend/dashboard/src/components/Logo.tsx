import { SHOP_NAME } from "../lib/brand";

import styles from "./Logo.module.css";

/**
 * The shop's logo (storefront: components/Logo.tsx, the bolt in components/bolt.ts), with
 * "panel" after it so nobody mistakes the panel for the shop.
 */
export function Logo() {
  return (
    <span className={styles.logo}>
      <svg className={styles.bolt} viewBox="0 0 20 28" aria-hidden="true" focusable="false">
        <path
          d="M12 1.5 3 16h6l-1.5 10.5L17 11.5h-6.2Z"
          fill="var(--color-brand)"
          stroke="var(--color-brand)"
          strokeWidth="1.5"
          strokeLinejoin="round"
        />
      </svg>
      <span className={styles.name}>{SHOP_NAME.toLowerCase()}</span> <span className={styles.panel}>panel</span>
    </span>
  );
}
