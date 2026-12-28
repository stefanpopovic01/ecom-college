import { shop } from "@/config/shop";

import { BOLT_PATH } from "./bolt";
import styles from "./Logo.module.css";

/**
 * The wordmark: an amber lightning bolt and the shop's name. The name is real text (set in
 * the brand font), so it stays sharp, is read by screen readers and changes with shop.ts.
 */
export function Logo() {
  return (
    <span className={styles.logo}>
      <svg className={styles.bolt} viewBox="0 0 20 28" aria-hidden="true" focusable="false">
        <path d={BOLT_PATH} fill="var(--color-decor)" stroke="var(--color-decor)" strokeWidth="1.5" strokeLinejoin="round" />
      </svg>
      <span className={styles.name}>{shop.name.toLowerCase()}</span>
    </span>
  );
}
