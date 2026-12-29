import type { Metadata } from "next";

import { FavoriteProducts } from "@/components/FavoriteProducts";

import styles from "../account.module.css";

export const metadata: Metadata = {
  title: "Omiljeno",
  robots: { index: false },
};

export default function FavoritesPage() {
  return (
    <main className={`corner-light ${styles.page}`}>
      <div className="page-width">
        <FavoriteProducts />
      </div>
    </main>
  );
}
