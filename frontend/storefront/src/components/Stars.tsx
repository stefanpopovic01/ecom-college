import { formatRating } from "@/lib/format";

import styles from "./Stars.module.css";

/** Five stars, filled up to the rating: 4.7 fills the fifth to 70%. Their size follows the text around them. */
export function Stars({ rating }: { rating: number }) {
  return (
    <span
      className={styles.stars}
      role="img"
      aria-label={`Ocena ${formatRating(rating)} od 5`}
      style={{ "--filled": `${(rating / 5) * 100}%` } as React.CSSProperties}
    />
  );
}

/** Stars with the number of reviews: "★★★★★ 4,7 (12)". Nothing for a product nobody has reviewed. */
export function Rating({ average, count }: { average: string | null; count: number }) {
  if (average === null) return null;
  return (
    <span className={styles.rating}>
      <Stars rating={Number(average)} />
      {/* The stars' label already says the average. */}
      <span aria-hidden="true">{formatRating(Number(average))}</span>
      <span>
        ({count}
        <span className="visually-hidden"> {reviewWord(count)}</span>)
      </span>
    </span>
  );
}

const plural = new Intl.PluralRules("sr");

/** 1 recenzija, 3 recenzije, 5 recenzija, 21 recenzija. */
export function reviewWord(count: number) {
  return plural.select(count) === "few" ? "recenzije" : "recenzija";
}
