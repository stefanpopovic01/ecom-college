import { api } from "@/lib/api/server";
import { SALE_HREF } from "@/lib/catalog";

import styles from "./HomeSale.module.css";
import { ProductRow } from "./ProductRow";

// A "sale" row with a single card looks empty, so it waits until there are at least two.
const MIN_PRODUCTS = 2;

/**
 * "Na akciji": products with a crossed-out price that can be bought now, newest first, on a
 * black band, with the heading beside the cards. Nothing to fill it, or the API down: the
 * section isn't shown.
 */
export async function HomeSale() {
  const { data } = await api.GET("/api/products/", {
    params: { query: { on_sale: true, in_stock: true } },
  });

  if (!data || data.results.length < MIN_PRODUCTS) {
    return null;
  }

  return (
    <div className={styles.band}>
      <ProductRow
        id="home-sale"
        title="Na akciji"
        description="Snižene cene, dok traju zalihe."
        products={data.results}
        layout="side"
        href={SALE_HREF}
        total={data.count}
      />
    </div>
  );
}
