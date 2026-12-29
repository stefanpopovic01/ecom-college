"use client";

import { type FormEvent, useState } from "react";

import { browserApi } from "@/lib/api/browser";
import type { components } from "@/lib/api/schema";
import { MAX_REVIEW_LENGTH, MIN_REVIEW_LENGTH, RATING_WORDS } from "@/lib/reviews";

import fieldStyles from "./FormField.module.css";
import styles from "./ProductReviews.module.css";

type OwnReview = components["schemas"]["OwnReview"];

type Props = {
  productId: string;
  review: OwnReview | null; // the one being changed, or null for a new one
  onSaved: (review: OwnReview) => void;
  onCancel: () => void;
};

/** Stars and text. Whatever is sent waits for the shop's approval, a changed review too. */
export function ReviewForm({ productId, review, onSaved, onCancel }: Props) {
  const [rating, setRating] = useState(review?.rating ?? 0);
  const [errors, setErrors] = useState<{ rating?: string; text?: string; form?: string }>({});
  const [sending, setSending] = useState(false);

  async function send(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (sending) return;
    const text = String(new FormData(event.currentTarget).get("text") ?? "").trim();
    const wrong = {
      rating: rating === 0 ? "Izaberite broj zvezdica." : undefined,
      text: text.length < MIN_REVIEW_LENGTH ? `Napišite bar ${MIN_REVIEW_LENGTH} znakova.` : undefined,
    };
    setErrors(wrong);
    if (wrong.rating || wrong.text) return;

    setSending(true);
    try {
      const { data, response } = await browserApi.PUT("/api/reviews/mine/{product_id}/", {
        params: { path: { product_id: productId } },
        body: { rating, text },
      });
      if (data) return onSaved(data);
      setErrors({
        form:
          response.status === 429
            ? "Previše izmena u kratkom roku. Pokušajte ponovo za sat vremena."
            : "Recenzija nije poslata. Pokušajte ponovo.",
      });
    } catch {
      setErrors({ form: "Recenzija nije poslata. Proverite vezu sa internetom." });
    }
    setSending(false);
  }

  return (
    <form className={styles.form} onSubmit={send} noValidate>
      {/* Real radio buttons drawn as stars: arrow keys choose, a screen reader reads the words. */}
      <fieldset className={styles.choice} aria-describedby={errors.rating && "rating-error"}>
        <legend className={fieldStyles.label}>Vaša ocena</legend>
        <span className={styles.starRow}>
          {RATING_WORDS.map((word, index) => (
            <label key={word} className={styles.star}>
              <input
                type="radio"
                name="rating"
                value={index + 1}
                checked={rating === index + 1}
                onChange={() => setRating(index + 1)}
                autoFocus={index === Math.max(rating, 1) - 1}
                className="visually-hidden"
              />
              <svg viewBox="0 0 24 24" aria-hidden="true">
                <path d="m12 2.6 2.9 5.9 6.5.9-4.7 4.6 1.1 6.5-5.8-3.1-5.8 3.1 1.1-6.5L2.6 9.4l6.5-.9Z" />
              </svg>
              <span className="visually-hidden">
                {index + 1} od 5, {word}
              </span>
            </label>
          ))}
        </span>
        <span className={styles.muted} aria-hidden="true">
          {RATING_WORDS[rating - 1]}
        </span>
      </fieldset>
      {errors.rating && (
        <p id="rating-error" role="alert" className={fieldStyles.error}>
          {errors.rating}
        </p>
      )}

      <div className={fieldStyles.field}>
        <label htmlFor="review-text" className={fieldStyles.label}>
          Vaše iskustvo
        </label>
        <textarea
          id="review-text"
          name="text"
          rows={5}
          maxLength={MAX_REVIEW_LENGTH}
          defaultValue={review?.text}
          className={fieldStyles.input}
          aria-invalid={errors.text ? true : undefined}
          aria-describedby={errors.text ? "review-hint review-text-error" : "review-hint"}
        />
        <p id="review-hint" className={fieldStyles.hint}>
          Uz recenziju prikazujemo Vaše ime i početno slovo prezimena. Objavljujemo je kada je pregledamo.
        </p>
        {errors.text && (
          <p id="review-text-error" role="alert" className={fieldStyles.error}>
            {errors.text}
          </p>
        )}
      </div>

      <div className={styles.actions}>
        <button type="submit" className={styles.primary} aria-disabled={sending}>
          {sending ? "Šaljem…" : "Pošalji"}
        </button>
        <button type="button" className={styles.link} onClick={onCancel}>
          Odustani
        </button>
      </div>
      <p role="status" className={fieldStyles.error}>
        {errors.form}
      </p>
    </form>
  );
}
