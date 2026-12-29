"use client";

import { useState } from "react";

import { browserApi } from "@/lib/api/browser";
import type { components } from "@/lib/api/schema";
import { formatDate } from "@/lib/format";

import styles from "./ProductReviews.module.css";
import { Stars } from "./Stars";

type Review = components["schemas"]["PublicReview"];

/** What customers wrote, newest first, with a button for the next few. */
export function ReviewList({ slug, first, count }: { slug: string; first: Review[]; count: number }) {
  const [reviews, setReviews] = useState(first);
  const [page, setPage] = useState(1);
  const [more, setMore] = useState(first.length < count);
  const [loading, setLoading] = useState(false);
  const [failed, setFailed] = useState(false);

  async function loadMore() {
    if (loading) return;
    setLoading(true);
    setFailed(false);
    try {
      const { data } = await browserApi.GET("/api/products/{slug}/reviews/", {
        params: { path: { slug }, query: { page: page + 1 } },
      });
      if (data) {
        // One approved meanwhile moves the pages by one: don't show the same review twice.
        const shown = new Set(reviews.map((review) => review.id));
        setReviews([...reviews, ...data.results.filter((review) => !shown.has(review.id))]);
        setPage(page + 1);
        setMore(data.next !== null);
      } else {
        setFailed(true);
      }
    } catch {
      setFailed(true);
    }
    setLoading(false);
  }

  return (
    <div>
      <ul className={styles.list}>
        {reviews.map((review) => (
          <li key={review.id} className={styles.review}>
            <p className={styles.head}>
              <Stars rating={review.rating} />
              <span className={styles.author}>{review.author}</span>
              <time dateTime={review.submitted_at} className={styles.muted}>
                {formatDate(review.submitted_at)}
              </time>
            </p>
            <p className={styles.text}>{review.text}</p>
            {/* True for every review: the API takes one only from a customer who received the product. */}
            <p className={styles.verified}>Potvrđena kupovina</p>
          </li>
        ))}
      </ul>
      {more && (
        <button type="button" className={styles.secondary} aria-disabled={loading} onClick={loadMore}>
          {loading ? "Učitavam…" : "Prikaži još recenzija"}
        </button>
      )}
      <p role="status" className={styles.error}>
        {failed && "Recenzije trenutno ne mogu da se učitaju. Pokušajte ponovo."}
      </p>
    </div>
  );
}
