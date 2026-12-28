import { shop } from "@/config/shop";

import { HeroSlider } from "./HeroSlider";
import styles from "./HomeHero.module.css";

/**
 * The home page's first screen: a banner with one product at a time. The slides are set in
 * shop.ts; HeroSlider changes them.
 *
 * The page's main heading is for screen readers and search engines only: what's visible
 * changes with the slide, and a page needs one heading that doesn't.
 */
export function HomeHero() {
  const { title, slides, allProducts } = shop.hero;

  return (
    <section className={styles.hero} aria-labelledby="hero-title">
      <h1 id="hero-title" className="visually-hidden">
        {title}
      </h1>
      <HeroSlider slides={slides} allProducts={allProducts} />
    </section>
  );
}
