import { Link } from "react-router";

import { PANEL_NAME } from "../lib/brand";
import { formatOrderCount } from "../lib/format";

import { Sheet } from "./PackingSlip";
import styles from "./PackingSlip.module.css";
import { useOrdersToPack } from "./queries";

/**
 * Every confirmed order's packing slip, oldest first, each on its own page: the morning's
 * stack for the warehouse, printed at once. Printing changes nothing; each order is still
 * marked "Spakovano" on its own page, with its own fiscal receipt number.
 */
export function PrintAllSlips() {
  const orders = useOrdersToPack();
  const count = orders.data?.length ?? 0;

  return (
    <>
      <title>{`Liste za pakovanje – ${PANEL_NAME}`}</title>
      {/* On screen only: the way back, how many, and the print button. */}
      <div className={styles.toolbar}>
        <Link to="/porudzbine?status=confirmed" className={styles.back}>
          ← Potvrđene porudžbine
        </Link>
        {orders.data && count > 0 && <span className={styles.total}>{formatOrderCount(count)}, od najstarije</span>}
        <button type="button" className="button button-primary" onClick={() => window.print()} disabled={count === 0}>
          Štampaj sve
        </button>
      </div>

      {orders.isPending ? (
        <div className={styles.sheet} aria-busy="true" aria-label="Učitavanje">
          <span className={styles.bone} style={{ width: "40%" }} />
          <span className={styles.bone} style={{ width: "70%" }} />
          <span className={styles.bone} style={{ width: "55%" }} />
        </div>
      ) : orders.isError ? (
        <p className="form-error" role="alert">
          Liste nisu učitane. Osvežite stranicu i pokušajte ponovo.
        </p>
      ) : count === 0 ? (
        <p>Nema potvrđenih porudžbina za pakovanje.</p>
      ) : (
        <div className={styles.stack}>
          {orders.data.map((order) => (
            <Sheet key={order.order_number} order={order} />
          ))}
        </div>
      )}
    </>
  );
}
