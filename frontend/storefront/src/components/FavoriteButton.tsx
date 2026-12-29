"use client";

import styles from "./FavoriteButton.module.css";
import { useFavorites } from "./FavoritesProvider";
import { HeartIcon } from "./HeartIcon";
import { useHydrated } from "./useHydrated";

type Props = {
  productId: string;
  productName: string;
  className?: string; // where it stands and how big it is
};

/** The heart on a product: filled when the customer has saved it. */
export function FavoriteButton({ productId, productName, className = "" }: Props) {
  const { ids, toggle } = useFavorites();
  const hydrated = useHydrated();
  const saved = hydrated && (ids?.has(productId) ?? false);

  return (
    <button
      type="button"
      className={`${styles.button} ${className}`}
      // The label stays the same and aria-pressed says whether it's on: "Omiljeno, pressed".
      aria-label={`Omiljeno: ${productName}`}
      aria-pressed={saved}
      title={saved ? "Ukloni iz omiljenih" : "Dodaj u omiljene"}
      onClick={() => toggle(productId)}
    >
      <HeartIcon filled={saved} className={styles.icon} />
    </button>
  );
}
