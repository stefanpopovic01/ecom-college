"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { loginHref } from "@/lib/account";
import { browserApi } from "@/lib/api/browser";
import type { components } from "@/lib/api/schema";
import { reviewsHref } from "@/lib/reviews";

import { useAccount } from "./AccountProvider";
import styles from "./ProductReviews.module.css";
import { ReviewForm } from "./ReviewForm";
import { Stars } from "./Stars";
import { useHydrated } from "./useHydrated";

type Mine = components["schemas"]["MyReview"];

const STATUS_TEXT = {
  pending: "Recenzija čeka odobrenje. Objavićemo je kada je pregledamo.",
  approved: "Vaša recenzija je objavljena.",
  rejected: "Recenziju nismo objavili. Možete da je izmenite i pošaljete ponovo.",
};

/**
 * The customer's own review of this product: what they wrote and whether it's published,
 * or the way to write one. Loaded in the browser, because the page itself is the same for
 * everyone and doesn't know who is looking.
 */
export function MyReview({ productId, productSlug }: { productId: string; productSlug: string }) {
  const { user, ready } = useAccount();
  const hydrated = useHydrated();
  const userId = user?.id;
  // Whose answer this is, so after a logout or another login the old one isn't shown.
  const [loaded, setLoaded] = useState<{ userId: string; mine: Mine } | null>(null);
  const [editing, setEditing] = useState(false);
  const [confirming, setConfirming] = useState(false); // asked "delete?", not yet sure
  const [message, setMessage] = useState("");

  useEffect(() => {
    if (!userId) return;
    let cancelled = false;
    browserApi
      .GET("/api/reviews/mine/{product_id}/", { params: { path: { product_id: productId } } })
      .then(({ data }) => {
        if (data && !cancelled) setLoaded({ userId, mine: data });
      })
      .catch(() => undefined); // no form this time; the reviews themselves are still there
    return () => {
      cancelled = true;
    };
  }, [userId, productId]);

  if (!hydrated || !ready) return null;
  if (!userId) {
    return (
      <p className={styles.muted}>
        Kupili ste ovaj proizvod? <Link href={loginHref(reviewsHref(productSlug))}>Prijavite se</Link> i napišite
        recenziju.
      </p>
    );
  }
  if (loaded?.userId !== userId) return null;

  const { review, can_review: canReview } = loaded.mine;

  async function remove() {
    setMessage("");
    try {
      const { response } = await browserApi.DELETE("/api/reviews/mine/{product_id}/", {
        params: { path: { product_id: productId } },
      });
      if (!response.ok) throw new Error(`${response.status}`);
      setLoaded({ userId: userId!, mine: { can_review: true, review: null } });
      setMessage("Recenzija je obrisana.");
    } catch {
      setMessage("Recenzija nije obrisana. Pokušajte ponovo.");
    }
    setConfirming(false);
  }

  if (!canReview) {
    return <p className={styles.muted}>Recenziju mogu da napišu kupci kojima je ovaj proizvod isporučen.</p>;
  }

  return (
    <div className={styles.mine}>
      {editing ? (
        <ReviewForm
          productId={productId}
          review={review}
          onCancel={() => setEditing(false)}
          onSaved={(saved) => {
            setLoaded({ userId, mine: { can_review: true, review: saved } });
            setEditing(false);
            setMessage("Hvala na recenziji!");
          }}
        />
      ) : review ? (
        <>
          <h3 className={styles.mineTitle}>Vaša recenzija</h3>
          <Stars rating={review.rating} />
          <p className={styles.text}>{review.text}</p>
          <p className={styles.muted}>{STATUS_TEXT[review.status]}</p>
          <div className={styles.actions}>
            <button type="button" className={styles.link} onClick={() => setEditing(true)}>
              Izmeni
            </button>
            {confirming ? (
              <>
                <button type="button" className={styles.link} onClick={remove}>
                  Da, obriši
                </button>
                <button type="button" className={styles.link} onClick={() => setConfirming(false)}>
                  Ne
                </button>
              </>
            ) : (
              <button type="button" className={styles.link} onClick={() => setConfirming(true)}>
                Obriši
              </button>
            )}
          </div>
        </>
      ) : (
        <button type="button" className={styles.primary} onClick={() => setEditing(true)}>
          Napišite recenziju
        </button>
      )}
      <p role="status" className={styles.muted}>
        {message}
      </p>
    </div>
  );
}
