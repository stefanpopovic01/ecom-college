import Link from "next/link";
import { Suspense } from "react";

import { shop } from "@/config/shop";
import { ALL_PRODUCTS_HREF, categoryHref, getCategoryTree } from "@/lib/catalog";

import { AccountLink } from "./AccountLink";
import { CartLink } from "./CartLink";
import { FavoritesLink } from "./FavoritesLink";
import { HeaderSearch } from "./HeaderSearch";
import { Logo } from "./Logo";
import { MobileMenu } from "./MobileMenu";
import { SearchForm } from "./SearchForm";
import { SHOP_LINKS } from "./shopLinks";
import styles from "./SiteHeader.module.css";

/**
 * The top of every page: a dark bar with the logo, the search field, the account, the
 * favorites and the cart, and under it a white row with the categories. Only the dark bar stays on screen
 * while scrolling, which is why the row is beside <header> and not inside it: a sticky
 * element can't leave its parent. On small screens the row's links are in the menu, and
 * the search field gets a line of its own.
 *
 * A server component: the links are in the HTML the server sends, so they work before any
 * JavaScript loads and search engines follow them. Only the parts that depend on the
 * visitor or the address are client components.
 */
export async function SiteHeader() {
  const categories = await getCategoryTree();

  return (
    <>
      <header className={styles.header}>
        <div className={`page-width ${styles.bar}`}>
          <Link href="/" className={styles.home} aria-label={`${shop.name}, početna strana`}>
            <Logo />
          </Link>

          <div className={styles.search}>
            {/* The address isn't known when a page is built ahead of time, so the built HTML
                has the plain field, which already works; the browser fills in the words. */}
            <Suspense fallback={<SearchForm />}>
              <HeaderSearch />
            </Suspense>
          </div>

          <ul className={styles.actions}>
            <li className={styles.wideOnly}>
              <AccountLink className={styles.account} />
            </li>
            <li className={styles.narrowOnly}>
              <MobileMenu categories={categories} />
            </li>
            <li>
              <FavoritesLink />
            </li>
            <li>
              <CartLink />
            </li>
          </ul>
        </div>
      </header>

      <div className={styles.row}>
        <div className={`page-width ${styles.rowInner}`}>
          <nav aria-label="Kategorije">
            <ul className={styles.links}>
              <li>
                <Link href={ALL_PRODUCTS_HREF} className={styles.link}>
                  Svi proizvodi
                </Link>
              </li>
              {categories.map((category) => (
                <li key={category.slug}>
                  <Link href={categoryHref(category.slug)} className={styles.link}>
                    {category.name}
                  </Link>
                </li>
              ))}
            </ul>
          </nav>
          <ul className={`${styles.links} ${styles.shopLinks}`}>
            {SHOP_LINKS.map(({ label, href }) => (
              <li key={href}>
                <Link href={href} className={styles.link}>
                  {label}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </>
  );
}
