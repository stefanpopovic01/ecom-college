import { Link } from "react-router";

import { useCan } from "../auth/staff";
import { useOrderSummary } from "../orders/queries";
import { useReviewSummary } from "../reviews/queries";
import { BlockError } from "./BlockError";

import blocks from "./blocks.module.css";
import styles from "./TodoList.module.css";

// What's waiting for someone, in the order the work happens. Each row opens the order
// list already filtered (the same address the list's own tabs use).
const ROWS = [
  { key: "pending", label: "Nove, čekaju potvrdu", search: "?status=pending" },
  { key: "confirmed", label: "Potvrđene, za pakovanje", search: "?status=confirmed" },
  { key: "packed", label: "Spakovane, za slanje", search: "?status=packed" },
  { key: "missing_receipt", label: "Bez fiskalnog računa", search: "?bez_racuna=1" },
  { key: "refund_due", label: "Za povraćaj novca", search: "?za_povracaj=1" },
] as const;

export function TodoList() {
  const summary = useOrderSummary();
  const seesReviews = useCan()("reviews.view_review");
  // If only this one fails, the orders are still shown, without the reviews' row.
  const reviews = useReviewSummary(seesReviews);

  return (
    <section className={blocks.panel} aria-labelledby="todo-heading">
      <h2 id="todo-heading">Na redu</h2>
      {summary.isPending || reviews.isLoading ? (
        <ul className={styles.list} aria-busy="true" aria-label="Učitavanje">
          {ROWS.map((row) => (
            <li key={row.key} className={styles.row}>
              <span className={blocks.bone} style={{ width: "10rem" }} />
            </li>
          ))}
        </ul>
      ) : summary.isError ? (
        <BlockError message="Brojevi porudžbina trenutno nisu učitani." onRetry={() => void summary.refetch()} />
      ) : (
        <ul className={styles.list}>
          {ROWS.map((row) => {
            const { by_status, ...others } = summary.data;
            const count = { ...others, ...by_status }[row.key];
            return <Row key={row.key} to={`/porudzbine${row.search}`} label={row.label} count={count} />;
          })}
          {reviews.data && <Row to="/recenzije" label="Recenzije, čekaju odobrenje" count={reviews.data.pending} />}
        </ul>
      )}
    </section>
  );
}

/** A row at zero stays, greyed out, so the list doesn't change shape. */
function Row({ to, label, count }: { to: string; label: string; count: number }) {
  return (
    <li>
      <Link to={to} className={count > 0 ? styles.row : styles.rowEmpty}>
        <span>{label}</span>
        <span className={styles.count}>{count}</span>
      </Link>
    </li>
  );
}
