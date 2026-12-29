import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Suspense } from "react";

import { ProductReviews } from "@/components/ProductReviews";
import { ProductShowcase } from "@/components/ProductShowcase";
import { RelatedProducts } from "@/components/RelatedProducts";
import { Rating } from "@/components/Stars";
import { shop } from "@/config/shop";
import { categoryHref, getProduct, type Product, productHref, readAttributes, sortAttributes } from "@/lib/catalog";
import { cloudinaryImage } from "@/lib/cloudinary";
import { REVIEWS_ID } from "@/lib/reviews";
import { NOT_FOUND_TITLE, SITE_URL } from "@/lib/site";

import styles from "./page.module.css";

export async function generateMetadata({ params }: PageProps<"/proizvod/[slug]">): Promise<Metadata> {
  const { slug } = await params;
  const product = await getProduct(slug);
  if (!product) return { title: NOT_FOUND_TITLE };

  // What the shop wrote for search engines in the admin, else the name and the start of
  // the description.
  const title = product.meta_title || product.name;
  const description = product.meta_description || shorten(product.description ?? "");
  const photo = product.images[0];

  const metadata: Metadata = {
    title,
    alternates: { canonical: productHref(slug) },
    // The link preview on Facebook, WhatsApp, Viber...: the first photo, cropped to the
    // 1200x630 those apps show, as a JPEG (some of them don't read newer formats).
    openGraph: {
      title,
      siteName: shop.name,
      locale: "sr_RS",
      images: photo?.public_id
        ? [{ url: cloudinaryImage(photo.public_id, "c_pad,b_white,w_1200,h_630,f_jpg,q_auto"), width: 1200, height: 630 }]
        : undefined,
    },
  };
  if (description) {
    metadata.description = description;
    metadata.openGraph = { ...metadata.openGraph, description };
  }
  return metadata;
}

/**
 * One product: photos and sizes at the top (ProductShowcase, which reacts to the chosen
 * size), the description and the table of specifications below the price, then the reviews and a row of
 * other products from its category underneath. Rendered on every request, so price and
 * stock are always current. The layout has already checked that the product exists.
 */
export default async function ProductPage({ params }: PageProps<"/proizvod/[slug]">) {
  const { slug } = await params;
  const product = await getProduct(slug);
  if (!product) notFound(); // already checked by the layout; this tells TypeScript it's there

  const { category } = product;
  const paragraphs = (product.description ?? "").split("\n").filter((line) => line.trim() !== "");
  const specifications = sortAttributes(readAttributes(product.attributes), shop.specifications.order);

  return (
    // No page-width on <main>: the related row below brings its own, and two would double
    // the side margins. The top part gets its own instead.
    <main className={styles.page}>
      <script
        type="application/ld+json"
        // Product data for Google (price, stock, stars). "<" is escaped so that text from the
        // admin can never close this <script> tag and run as HTML.
        dangerouslySetInnerHTML={{ __html: JSON.stringify(productJsonLd(product)).replace(/</g, "\\u003c") }}
      />

      <div className="page-width">
        <ProductShowcase
          product={product}
          intro={
            <>
              <nav aria-label="Putanja" className={styles.trail}>
                {category.parent && (
                  <>
                    <Link href={categoryHref(category.parent.slug)}>{category.parent.name}</Link>
                    <span aria-hidden="true">/</span>
                  </>
                )}
                <Link href={categoryHref(category.slug)}>{category.name}</Link>
              </nav>
              <h1 className={styles.name}>{product.name}</h1>
              {product.rating_average !== null && (
                <a href={`#${REVIEWS_ID}`} className={styles.rating}>
                  <Rating average={product.rating_average} count={product.rating_count} />
                </a>
              )}
            </>
          }
        >
          {paragraphs.length > 0 && (
            <div className={styles.description}>
              {paragraphs.map((paragraph) => (
                <p key={paragraph}>{paragraph}</p>
              ))}
            </div>
          )}

          {specifications.length > 0 && (
            <section className={styles.specifications} aria-labelledby="specifikacije">
              <h2 id="specifikacije" className={styles.specificationsTitle}>
                {shop.specifications.title}
              </h2>
              <dl>
                {specifications.map(([name, value]) => (
                  <div key={name} className={styles.specification}>
                    <dt>{name}</dt>
                    <dd>{value}</dd>
                  </div>
                ))}
              </dl>
            </section>
          )}
        </ProductShowcase>
        <Suspense fallback={null}>
          <ProductReviews product={product} />
        </Suspense>
      </div>

      {/* Streams in after the product: it waits for its own request, not the other way round. */}
      <Suspense fallback={null}>
        <RelatedProducts
          categorySlug={category.slug}
          parentSlug={category.parent?.slug}
          currentSlug={product.slug}
        />
      </Suspense>
    </main>
  );
}

/** At most 155 characters, cut at a space: about what Google shows under a result. */
function shorten(text: string): string {
  if (text.length <= 155) return text;
  return `${text.slice(0, text.lastIndexOf(" ", 154))}…`;
}

/** schema.org's description of a product, with one offer per size. */
function productJsonLd(product: Product) {
  const url = new URL(productHref(product.slug), SITE_URL).href;
  return {
    "@context": "https://schema.org",
    "@type": "Product",
    name: product.name,
    description: product.description || undefined,
    category: product.category.name,
    image: product.images.flatMap((image) =>
      image.public_id ? [cloudinaryImage(image.public_id, "c_limit,w_1200,f_jpg,q_auto")] : [],
    ),
    aggregateRating:
      product.rating_average === null
        ? undefined
        : { "@type": "AggregateRating", ratingValue: product.rating_average, reviewCount: product.rating_count },
    offers: product.variants.map((variant) => ({
      "@type": "Offer",
      sku: variant.sku,
      price: variant.price,
      priceCurrency: "RSD",
      availability: variant.in_stock ? "https://schema.org/InStock" : "https://schema.org/OutOfStock",
      itemCondition: "https://schema.org/NewCondition",
      url,
    })),
  };
}
