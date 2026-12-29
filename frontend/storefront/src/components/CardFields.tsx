"use client";

import type { StripeCardNumberElement, StripeElementChangeEvent } from "@stripe/stripe-js";
import { type Ref, useEffect, useImperativeHandle, useRef, useState } from "react";

import { cardErrorMessage, cardFieldMessage, getStripe, PAYMENT_FAILED } from "@/lib/card";

import styles from "./CardFields.module.css";
import fieldStyles from "./FormField.module.css";

type FieldName = "cardNumber" | "cardExpiry" | "cardCvc";

/** Stripe's three fields, in our order, with our labels. */
const FIELDS: { name: FieldName; label: string; placeholder: string; missing: string }[] = [
  { name: "cardNumber", label: "Broj kartice", placeholder: "1234 1234 1234 1234", missing: "Unesite broj kartice." },
  { name: "cardExpiry", label: "Važi do", placeholder: "MM / GG", missing: "Unesite mesec i godinu." },
  { name: "cardCvc", label: "Sigurnosni kod", placeholder: "CVC", missing: "Unesite kod." },
];

export type CardForm = {
  /** Are all fields filled in? If not, marks the ones that aren't and moves to the first. */
  check: () => boolean;
  /** Pays with the card in the fields. Returns why it failed, in Serbian, or null. */
  pay: (clientSecret: string) => Promise<string | null>;
};

type Mounted = {
  confirm: (clientSecret: string) => Promise<string | null>;
  focus: (name: FieldName) => void;
};

/**
 * Card number, expiry and code. Each is a frame from Stripe inside our own box and label, so
 * the page never sees the number. The parent has the button, and uses check and pay.
 */
export function CardFields({ ref }: { ref: Ref<CardForm> }) {
  const boxes = useRef<Partial<Record<FieldName, HTMLDivElement | null>>>({});
  const mounted = useRef<Mounted | null>(null);
  const complete = useRef<Partial<Record<FieldName, boolean>>>({});
  const [errors, setErrors] = useState<Partial<Record<FieldName, string>>>({});
  const [loaded, setLoaded] = useState<"loading" | "ready" | "failed">("loading");

  useEffect(() => {
    let gone = false;
    let remove = () => {};

    getStripe().then((stripe) => {
      if (gone) return;
      if (!stripe) {
        setLoaded("failed");
        return;
      }
      // Our CSS doesn't reach into Stripe's frames, so the text's look is passed in.
      const css = getComputedStyle(document.documentElement);
      const color = (name: string) => css.getPropertyValue(name).trim();
      const style = {
        base: {
          color: color("--color-text"),
          fontFamily: "system-ui, sans-serif",
          fontSize: "16px",
          "::placeholder": { color: color("--color-muted") },
        },
        invalid: { color: color("--color-danger") },
      };
      const elements = stripe.elements();

      function changed(name: FieldName, event: StripeElementChangeEvent & { error?: { code: string } }) {
        complete.current[name] = event.complete;
        setErrors((old) => ({ ...old, [name]: event.error && cardFieldMessage(event.error.code) }));
      }
      const number: StripeCardNumberElement = elements.create("cardNumber", {
        style,
        placeholder: FIELDS[0].placeholder,
        showIcon: true,
        disableLink: true, // Stripe's own "save my card" offer inside the field
      });
      const expiry = elements.create("cardExpiry", { style, placeholder: FIELDS[1].placeholder });
      const cvc = elements.create("cardCvc", { style, placeholder: FIELDS[2].placeholder });
      number.on("change", (event) => changed("cardNumber", event));
      expiry.on("change", (event) => changed("cardExpiry", event));
      cvc.on("change", (event) => changed("cardCvc", event));
      number.on("ready", () => setLoaded("ready"));

      const all = { cardNumber: number, cardExpiry: expiry, cardCvc: cvc };
      for (const { name } of FIELDS) all[name].mount(boxes.current[name]!);
      mounted.current = {
        focus: (name) => all[name].focus(),
        // Also opens the bank's own confirmation window (3D Secure) when the bank asks for it.
        confirm: async (clientSecret) => {
          const { error } = await stripe.confirmCardPayment(clientSecret, { payment_method: { card: number } });
          return error ? cardErrorMessage(error) : null;
        },
      };
      remove = () => {
        mounted.current = null;
        for (const { name } of FIELDS) all[name].destroy();
      };
    });

    return () => {
      gone = true;
      remove();
    };
  }, []);

  useImperativeHandle(ref, () => ({
    check() {
      const missing = FIELDS.filter(({ name }) => !complete.current[name]);
      // A field that already says what's wrong keeps its message.
      setErrors((old) => ({ ...Object.fromEntries(missing.map(({ name, missing }) => [name, missing])), ...defined(old) }));
      if (missing.length > 0) mounted.current?.focus(missing[0].name);
      return mounted.current !== null && missing.length === 0;
    },
    async pay(clientSecret) {
      try {
        return mounted.current ? await mounted.current.confirm(clientSecret) : PAYMENT_FAILED;
      } catch {
        return PAYMENT_FAILED;
      }
    },
  }));

  if (loaded === "failed") {
    return (
      <p role="alert" className={fieldStyles.error}>
        Polja za karticu ne mogu da se učitaju. Proverite vezu sa internetom i osvežite stranicu.
      </p>
    );
  }

  return (
    <div className={styles.fields} aria-busy={loaded === "loading"}>
      {FIELDS.map(({ name, label }) => (
        <div key={name} className={fieldStyles.field}>
          {/* Stripe ties a label to its field by the box's id. */}
          <label htmlFor={`card-${name}`} className={fieldStyles.label}>
            {label}
          </label>
          <div
            id={`card-${name}`}
            ref={(box) => {
              boxes.current[name] = box;
            }}
            className={`${styles.box} ${errors[name] ? styles.invalid : ""}`}
          />
          {errors[name] && (
            <p role="alert" className={fieldStyles.error}>
              {errors[name]}
            </p>
          )}
        </div>
      ))}
      <p className={`${fieldStyles.hint} ${styles.note}`}>
        Podatke sa kartice prima direktno Stripe, preko šifrovane veze. Mi ih ne vidimo i ne čuvamo.
      </p>
    </div>
  );
}

function defined(errors: Partial<Record<FieldName, string>>) {
  return Object.fromEntries(Object.entries(errors).filter(([, message]) => message));
}
