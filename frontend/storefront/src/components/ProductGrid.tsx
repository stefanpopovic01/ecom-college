import type { components } from "@/lib/api/schema";

import styles from "./ProductGrid.module.css";
import { ProductCard } from "./ProductCard";

type Product = components["schemas"]["ProductList"];

// The first photos are on screen at once, so they load right away: a full row on desktop,
// two on phones. The rest load as the customer scrolls to them.
const EAGER_PHOTOS = 4;

/** A page of products in a grid: four columns on desktop, two on phones. */
export function ProductGrid({ products }: { products: Product[] }) {
  return (
    <ul className={styles.grid}>
      {products.map((product, index) => (
        <li key={product.id}>
          <ProductCard product={product} eager={index < EAGER_PHOTOS} />
        </li>
      ))}
    </ul>
  );
}
