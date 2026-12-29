"use client";

import { type FormEvent, useCallback, useEffect, useRef, useState } from "react";

import { askPayment, cardPayments, type OrderKey, rememberedProblem, rememberProblem } from "@/lib/card";
import { formatPrice, formatTime } from "@/lib/format";
import type { ShownOrder } from "@/lib/orders";

import { CardFields, type CardForm } from "./CardFields";
import styles from "./CardPayment.module.css";

type Props = {
  order: ShownOrder;
  orderKey: OrderKey;
  onChange: () => void; // the order is paid or expired: load it again
};

type State =
  | { kind: "loading" }
  | { kind: "unavailable" } // we or Stripe can't be reached
  | { kind: "processing" } // the time is up, but the bank hasn't answered yet
  | { kind: "payable"; clientSecret: string; until: string | null };

/**
 * "Nastavi plaćanje": the card form on the page of an order that waits for payment. Shown when
 * the card was refused at checkout, or when the customer left and came back.
 */
export function CardPayment({ order, orderKey, onChange }: Props) {
  const [state, setState] = useState<State>({ kind: "loading" });
  const [problem, setProblem] = useState(() => rememberedProblem(order.order_number));
  const [paying, setPaying] = useState(false);
  const busy = useRef(false);
  const card = useRef<CardForm>(null);
  // The key's own value, so a new object with the same content doesn't ask again.
  const token = "token" in orderKey ? orderKey.token : null;
  const orderNumber = order.order_number;

  const check = useCallback(async () => {
    const answer = await askPayment(token !== null ? { token } : { orderNumber });
    if (!answer) setState({ kind: "unavailable" });
    else if (answer.status !== "awaiting_payment") onChange();
    else if (!answer.client_secret) setState({ kind: "processing" });
    else setState({ kind: "payable", clientSecret: answer.client_secret, until: answer.reserved_until });
  }, [token, orderNumber, onChange]);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- set after the answer, not here
    check();
  }, [check]);

  // When the time runs out, ask: the API then cancels the order and this page shows that.
  // At least 30 seconds apart, in case this computer's clock is wrong.
  const until = state.kind === "payable" ? state.until : null;
  useEffect(() => {
    if (!until) return;
    const timer = setInterval(
      () => {
        if (!busy.current) check();
      },
      Math.max(new Date(until).getTime() - Date.now() + 1000, 30_000),
    );
    return () => clearInterval(timer);
  }, [until, check]);

  async function pay(event: FormEvent) {
    event.preventDefault();
    if (busy.current || state.kind !== "payable" || !card.current?.check()) return;
    busy.current = true;
    setPaying(true);
    setProblem(null);
    const failure = await card.current.pay(state.clientSecret);
    if (failure) rememberProblem(orderNumber, failure);
    setProblem(failure);
    await check(); // also after a failure: the order may have expired meanwhile
    busy.current = false;
    setPaying(false);
  }

  return (
    <section className={styles.panel} aria-labelledby="pay-heading">
      <h2 id="pay-heading" className={styles.heading}>
        Nastavi plaćanje
      </h2>

      {state.kind === "loading" && (
        <div aria-busy="true">
          <span className="visually-hidden">Učitavanje…</span>
          <span className={`skeleton ${styles.skeleton}`} />
        </div>
      )}

      {(state.kind === "unavailable" || !cardPayments) && (
        <>
          <p role="alert">Plaćanje karticom trenutno nije dostupno. Pokušajte ponovo za koji trenutak.</p>
          <button type="button" className={styles.button} onClick={check}>
            Pokušaj ponovo
          </button>
        </>
      )}

      {state.kind === "processing" && (
        <>
          <p role="status">Banka još obrađuje plaćanje. Ne plaćajte ponovo; proverite za koji minut.</p>
          <button type="button" className={styles.button} onClick={check}>
            Proveri ponovo
          </button>
        </>
      )}

      {state.kind === "payable" && cardPayments && (
        <form onSubmit={pay} className={styles.form}>
          {state.until && <p className={styles.muted}>Artikle čuvamo za Vas do {formatTime(state.until)}.</p>}
          {problem && (
            <p role="alert" className={styles.problem}>
              {problem}
            </p>
          )}
          <CardFields ref={card} />
          <button type="submit" className={styles.button} aria-disabled={paying}>
            {paying ? "Plaćanje je u toku…" : `Plati ${formatPrice(order.grand_total)}`}
          </button>
        </form>
      )}
    </section>
  );
}
