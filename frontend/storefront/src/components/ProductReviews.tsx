import { api } from "@/lib/api/server";
import type { Product } from "@/lib/catalog";
import { formatRating } from "@/lib/format";
import { REVIEWS_ID } from "@/lib/reviews";

import { MyReview } from "./MyReview";
import styles from "./ProductReviews.module.css";
import { ReviewList } from "./ReviewList";
import { reviewWord, Stars } from "./Stars";

/**
 * The reviews under a product: the average and the customer's own review on the left, what
 * others wrote on the right. The first few come with the page (Google reads them too),
 * the rest on request. If the API fails, the product page works without the list.
 */
export async function ProductReviews({ product }: { product: Product }) {
  const { data } = await api
    .GET("/api/products/{slug}/reviews/", { params: { path: { slug: product.slug } } })
    .catch(() => ({ data: undefined }));
  const { rating_average: average, rating_count: count } = product;

  return (
    <section id={REVIEWS_ID} className={styles.section} aria-labelledby="reviews-heading">
      <div className={styles.side}>
        <h2 id="reviews-heading" className={styles.title}>
          Recenzije
        </h2>
        {average === null ? (
          <p className={styles.muted}>Ovaj proizvod još nema recenzija.</p>
        ) : (
          <p className={styles.average}>
            <span className={styles.number} aria-hidden="true">
              {formatRating(Number(average))}
            </span>
            <span>
              <Stars rating={Number(average)} />
              <span className={styles.muted}>
                {count} {reviewWord(count)}
              </span>
            </span>
          </p>
        )}
        <MyReview productId={product.id} productSlug={product.slug} />
      </div>
      {data && data.results.length > 0 && (
        // key: a new first review (the page was refreshed) starts the list over.
        <ReviewList key={data.results[0].id} slug={product.slug} first={data.results} count={data.count} />
      )}
    </section>
  );
}
