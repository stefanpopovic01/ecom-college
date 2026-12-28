import type { ReactNode } from "react";

import styles from "./Disclosure.module.css";

/**
 * A heading that opens to show more, like the FAQ's questions. A native <details>, so it
 * opens with a click, Enter or Space, works without JavaScript, and the browser's find-in-page searches inside closed panels too.
 * Put several under each other; each draws the line below itself.
 */
export function Disclosure({ title, children }: { title: string; children: ReactNode }) {
  return (
    <details className={styles.item}>
      <summary className={styles.title}>
        {title}
        <span className={styles.icon} aria-hidden="true" />
      </summary>
      <div className={styles.content}>{children}</div>
    </details>
  );
}
