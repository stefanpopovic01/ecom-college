import { productHref } from "./catalog";

/** The reviews' place on a product page. */
export const REVIEWS_ID = "recenzije";

export function reviewsHref(slug: string) {
  return `${productHref(slug)}#${REVIEWS_ID}`;
}

/** What each number of stars means, shown beside the stars while choosing. */
export const RATING_WORDS = ["Loše", "Slabo", "Dobro", "Vrlo dobro", "Odlično"];

// The API's limits (backend/reviews/serializers.py).
export const MIN_REVIEW_LENGTH = 10;
export const MAX_REVIEW_LENGTH = 2000;
