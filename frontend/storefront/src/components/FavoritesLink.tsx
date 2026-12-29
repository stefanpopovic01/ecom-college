"use client";

import Link from "next/link";

import { FAVORITES_HREF } from "@/lib/account";

import styles from "./CartLink.module.css"; // the two icons stand side by side and look alike
import { useFavorites } from "./FavoritesProvider";
import { HeartIcon } from "./HeartIcon";

/** The heart in the header, with how many products are saved. The page itself asks a guest to log in. */
export function FavoritesLink() {
  const { ids } = useFavorites();
  const count = ids?.size ?? 0;

  return (
    <Link
      href={FAVORITES_HREF}
      className={styles.cart}
      aria-label={count > 0 ? `Omiljeno, broj proizvoda: ${count}` : "Omiljeno"}
    >
      <HeartIcon className={styles.icon} />
      {count > 0 && (
        <span key={count} className={styles.count} aria-hidden="true">
          {count}
        </span>
      )}
    </Link>
  );
}
