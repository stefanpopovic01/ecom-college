import Image from "next/image";
import Link from "next/link";

import type { components } from "@/lib/api/schema";
import { productHref } from "@/lib/catalog";
import { formatPrice } from "@/lib/format";

import { FavoriteButton } from "./FavoriteButton";
import styles from "./ProductCard.module.css";
import { Rating } from "./Stars";

type Product = components["schemas"]["ProductList"];

/**
 * One product in a list: photo, name, price, stars. The whole card is one link to the product
 * page, with the heart on top of its corner. `eager` loads the photo right away, for cards on screen when the page opens.
 */
export function ProductCard({ product, eager = false }: { product: Product; eager?: boolean }) {
  // The price before the sale, or null when the product isn't on sale.
  const oldPrice = product.compare_at_price;
  const onSale = oldPrice !== null;
  // Products with variants (128 GB / 256 GB) can cost different amounts: show the lowest, with "od".
  const hasPriceRange = product.min_price !== product.max_price;
  const photo = product.image?.public_id;

  return (
    <div className={styles.item}>
      <Link href={productHref(product.slug)} className={styles.card}>
        <div className={`${styles.photo} glint`}>
          {photo && (
            <Image
              src={photo}
              // The product's name is right below as text, so an empty alt is fine when the
              // shop didn't describe the photo: a screen reader won't read the name twice.
              alt={product.image?.alt_text ?? ""}
              fill
              loading={eager ? "eager" : "lazy"}
              // How wide the photo is on screen, so the browser downloads the right size:
              // most of the screen on phones (70%, as in ProductRow), a quarter of the page on desktop.
              sizes="(max-width: 48rem) 70vw, 20rem"
            />
          )}

          {!product.in_stock && <span className={`${styles.badge} ${styles.soldOut}`}>Rasprodato</span>}
          {product.in_stock && onSale && <span className={styles.badge}>Akcija</span>}
        </div>

        <p className={styles.category}>{product.category.name}</p>
        <h3 className={styles.name}>{product.name}</h3>

        <p className={styles.price}>
          <span className={onSale ? styles.salePrice : undefined}>
            {hasPriceRange && "od "}
            {formatPrice(product.min_price)}
          </span>
          {oldPrice && (
            <s className={styles.oldPrice}>
              <span className="visually-hidden">Stara cena: </span>
              {formatPrice(oldPrice)}
            </s>
          )}
        </p>
        {product.rating_average !== null && (
          <p className={styles.rating}>
            <Rating average={product.rating_average} count={product.rating_count} />
          </p>
        )}
      </Link>
      {/* After the link, not inside it: a button in a link is invalid, and a click would do both. */}
      <FavoriteButton productId={product.id} productName={product.name} className={styles.favorite} />
    </div>
  );
}
