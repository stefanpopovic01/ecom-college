import { SEARCH_HREF } from "@/lib/catalog";

import styles from "./SearchForm.module.css";

/**
 * The shop's one search field, in the header (HeaderSearch). A plain GET form to /pretraga, so a search is just an address and works
 * without JavaScript. role="search" tells screen readers what this form is for.
 */
export function SearchForm({ query = "" }: { query?: string }) {
  return (
    <form action={SEARCH_HREF} method="get" role="search" className={styles.form}>
      <label htmlFor="search-q" className="visually-hidden">
        Pretražite proizvode
      </label>
      <input
        id="search-q"
        type="search"
        name="q"
        defaultValue={query}
        placeholder="Telefon, laptop, slušalice…"
        maxLength={100}
        required
        className={styles.input}
        // enterKeyHint: the phone keyboard's Enter key says "search".
        enterKeyHint="search"
      />
      <button type="submit" className={styles.button} aria-label="Traži">
        <svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          aria-hidden="true"
          focusable="false"
        >
          <circle cx="11" cy="11" r="6.5" />
          <path d="m16 16 4.5 4.5" />
        </svg>
      </button>
    </form>
  );
}
