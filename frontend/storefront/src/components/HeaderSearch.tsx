"use client";

import { usePathname, useSearchParams } from "next/navigation";

import { SEARCH_HREF } from "@/lib/catalog";

import { SearchForm } from "./SearchForm";

/**
 * The header's search field. On the search page it shows what was searched for; everywhere
 * else it's empty. A client component only because the header can't read the address on the
 * server: it's part of the layout, which is shared by every page.
 */
export function HeaderSearch() {
  const pathname = usePathname();
  const params = useSearchParams();
  const query = pathname === SEARCH_HREF ? (params.get("q") ?? "") : "";

  // key: a new search draws the field again with the new words in it.
  return <SearchForm key={query} query={query} />;
}
