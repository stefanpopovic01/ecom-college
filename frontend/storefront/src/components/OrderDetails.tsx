"use client";

import Image from "next/image";
import Link from "next/link";
import { useEffect, useRef } from "react";

import { shop } from "@/config/shop";
import { readAttributes } from "@/lib/catalog";
import type { OrderKey } from "@/lib/card";
import { formatDate, formatPrice } from "@/lib/format";
import {
  type OrderAddress,
  orderHeadline,
  orderSteps,
  paymentText,
  readAddress,
  type ShownOrder,
} from "@/lib/orders";
import { reviewsHref } from "@/lib/reviews";

import { CardPayment } from "./CardPayment";
import styles from "./OrderDetails.module.css";

/**
 * One order as its customer sees it: what it is, where it is, what it cost. The same for a
 * guest (opened by the signed link) and a logged-in customer (opened from their account);
 * OrderView and CustomerOrderView only load it, and load it again (onChange) when a card
 * payment changed it.
 */
export function OrderDetails({ order, orderKey, onChange }: { order: ShownOrder; orderKey: OrderKey; onChange: () => void }) {
  const status = order.status ?? "pending";
  const shipping = readAddress(order.shipping_address);
  const billing = readAddress(order.billing_address);
  const pickup = shipping === null;
  // Usually billing is a copy of the delivery address: don't show the same lines twice.
  const separateBilling = billing !== null && !sameAddress(billing, shipping);
  const { title, text } = orderHeadline(order, pickup);
  const heading = useRef<HTMLHeadingElement>(null);

  // Right after ordering the customer arrives here from the button: focus moves to the
  // heading, so a screen reader starts with "Hvala, porudžbina je primljena". Again after
  // paying on this page, when the heading changes.
  useEffect(() => heading.current?.focus(), [status]);

  return (
    <article>
      <header className={styles.head}>
        <h1 ref={heading} tabIndex={-1} className={styles.title}>
          {title}
        </h1>
        <p className={styles.lead}>{text}</p>
        <p className={styles.muted}>
          Broj porudžbine <strong className={styles.number}>{order.order_number}</strong>, poručeno{" "}
          {formatDate(order.created_at)}
        </p>
      </header>

      {status === "awaiting_payment" && <CardPayment order={order} orderKey={orderKey} onChange={onChange} />}
      <Progress status={status} pickup={pickup} />

      <div className={styles.columns}>
        <section aria-labelledby="items-heading">
          <h2 id="items-heading" className={styles.heading}>
            Proizvodi
          </h2>
          <ul className={styles.lines}>
            {order.items.map((item) => {
              const options = readAttributes(item.variant_attributes)
                .map(([, value]) => value)
                .join(", ");
              return (
                <li key={item.id} className={styles.line}>
                  <div className={styles.photo}>
                    {item.image && <Image src={item.image} alt="" fill sizes="4rem" />}
                  </div>
                  <div>
                    <p>{item.product_name}</p>
                    <p className={styles.muted}>
                      {options && `${options}, `}
                      {item.quantity} × {formatPrice(item.unit_price)}
                    </p>
                    {/* Only in the account: a guest can't write one, their items have no link. */}
                    {status === "delivered" && "product_slug" in item && item.product_slug && (
                      <Link href={reviewsHref(item.product_slug)} className={styles.reviewLink}>
                        Napišite recenziju<span className="visually-hidden">: {item.product_name}</span>
                      </Link>
                    )}
                  </div>
                  <p>{formatPrice(item.line_total)}</p>
                </li>
              );
            })}
          </ul>

          <dl className={styles.totals}>
            <div>
              <dt>Međuzbir</dt>
              <dd>{formatPrice(order.subtotal)}</dd>
            </div>
            {order.discount_total && Number(order.discount_total) > 0 && (
              <div>
                <dt>Popust{order.discount_code && ` (${order.discount_code})`}</dt>
                <dd>−{formatPrice(order.discount_total)}</dd>
              </div>
            )}
            <div>
              <dt>Dostava</dt>
              <dd>{Number(order.shipping_total ?? 0) === 0 ? "Besplatno" : formatPrice(order.shipping_total ?? "0")}</dd>
            </div>
            <div className={styles.grandTotal}>
              <dt>Ukupno</dt>
              <dd>{formatPrice(order.grand_total)}</dd>
            </div>
          </dl>
          <p className={styles.muted}>
            Sa uračunatim PDV-om ({Number(order.tax_rate)}%): {formatPrice(order.tax_total)}
          </p>
        </section>

        <aside className={styles.details}>
          <section>
            <h2 className={styles.heading}>Isporuka</h2>
            <p>{order.shipping_method_name}</p>
            {shipping && <Address address={shipping} />}
          </section>
          <section>
            <h2 className={styles.heading}>Plaćanje</h2>
            <p>{paymentText(order)}</p>
          </section>
          {billing && separateBilling && (
            <section>
              <h2 className={styles.heading}>Podaci za račun</h2>
              <Address address={billing} />
            </section>
          )}
          {order.customer_note && (
            <section>
              <h2 className={styles.heading}>Napomena</h2>
              <p>{order.customer_note}</p>
            </section>
          )}
          <p className={styles.muted}>
            {/* A card order's confirmation goes out when it's paid. */}
            {status === "awaiting_payment" && `Potvrdu šaljemo na ${order.email} kada platite. `}
            {(order.payment_method !== "card" || order.payment_status !== "unpaid") && `Potvrdu smo poslali na ${order.email}. `}
            Pitanja o porudžbini? Pišite nam na{" "}
            <a href={`mailto:${shop.contact.email}`}>{shop.contact.email}</a>.
          </p>
        </aside>
      </div>
    </article>
  );
}

/**
 * Where the order is, as steps: the stages really are a sequence, so they're an ordered
 * list, with aria-current on the one it's at. A cancelled or returned order left the
 * sequence, so it gets no steps, only its heading.
 */
function Progress({ status, pickup }: { status: string; pickup: boolean }) {
  const steps = orderSteps(pickup);
  const current = steps.findIndex((step) => step.status === status);
  if (current === -1) return null;

  return (
    // --done: the reached steps' share of the track, each step being one equal column.
    <ol className={styles.steps} style={{ "--done": (current + 1) / steps.length } as React.CSSProperties}>
      {steps.map((step, index) => (
        <li
          key={step.status}
          className={index <= current ? styles.reached : undefined}
          aria-current={index === current ? "step" : undefined}
        >
          {step.label}
        </li>
      ))}
    </ol>
  );
}

function sameAddress(a: OrderAddress, b: OrderAddress | null) {
  const fields = ["full_name", "line1", "line2", "postal_code", "city"] as const;
  return b !== null && fields.every((field) => (a[field] ?? "") === (b[field] ?? ""));
}

function Address({ address }: { address: OrderAddress }) {
  return (
    <address className={styles.address}>
      {address.full_name}
      <br />
      {address.line1}
      {address.line2 && `, ${address.line2}`}
      <br />
      {address.postal_code} {address.city}
    </address>
  );
}

export function OrderMessage({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div className={styles.head}>
      <h1 className={styles.title}>{title}</h1>
      <p className={styles.lead}>{children}</p>
    </div>
  );
}

export function OrderSkeleton() {
  return (
    <div aria-busy="true">
      <span className="visually-hidden">Učitavanje porudžbine…</span>
      <div className={styles.head}>
        <span className={`skeleton ${styles.titleSkeleton}`} />
        <span className={`skeleton ${styles.lineSkeleton}`} />
      </div>
      <span className={`skeleton ${styles.blockSkeleton}`} />
    </div>
  );
}
