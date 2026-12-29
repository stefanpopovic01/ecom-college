"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import styles from "@/app/nalog/account.module.css";
import { ACCOUNT_HREF } from "@/lib/account";
import { browserApi } from "@/lib/api/browser";
import type { components } from "@/lib/api/schema";
import { ALL_PRODUCTS_HREF } from "@/lib/catalog";

import { AccountSkeleton } from "./AccountSkeleton";
import { useFavorites } from "./FavoritesProvider";
import { ProductGrid } from "./ProductGrid";
import { ProductGridSkeleton } from "./ProductGridSkeleton";
import { useRequireLogin } from "./useRequireLogin";

type Product = components["schemas"]["ProductList"];

/** The customer's saved products, last saved first. Clicking a heart here takes the card away. */
export function FavoriteProducts() {
  const user = useRequireLogin();
  const loggedIn = user !== null;
  const { ids } = useFavorites();
  const [products, setProducts] = useState<Product[] | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    if (!loggedIn) return;
    let cancelled = false;
    browserApi
      .GET("/api/favorites/")
      .then(({ data }) => {
        if (cancelled) return;
        if (data) setProducts(data);
        else setFailed(true);
      })
      .catch(() => {
        if (!cancelled) setFailed(true);
      });
    return () => {
      cancelled = true;
    };
  }, [loggedIn]);

  if (!user) return <AccountSkeleton />;

  const shown = products?.filter((product) => !ids || ids.has(product.id));

  return (
    <>
      <Link href={ACCOUNT_HREF} className={styles.back}>
        Nalog
      </Link>
      <h1 className={styles.title}>Omiljeno</h1>
      <div className={styles.favorites}>
        {failed ? (
          <p className={styles.error}>Omiljene proizvode trenutno ne možemo da prikažemo. Osvežite stranicu.</p>
        ) : !shown ? (
          <ProductGridSkeleton />
        ) : shown.length === 0 ? (
          <div className={styles.empty}>
            <p className={styles.muted}>Još nemate omiljenih proizvoda. Sačuvajte ih klikom na srce.</p>
            <Link href={ALL_PRODUCTS_HREF} className={styles.button}>
              Pogledaj proizvode
            </Link>
          </div>
        ) : (
          <ProductGrid products={shown} />
        )}
      </div>
    </>
  );
}
