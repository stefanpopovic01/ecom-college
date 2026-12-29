"use client";

import { usePathname, useRouter } from "next/navigation";
import { createContext, useContext, useEffect, useRef, useState } from "react";

import { loginHref } from "@/lib/account";
import { browserApi } from "@/lib/api/browser";

import { useAccount } from "./AccountProvider";
import styles from "./FavoritesProvider.module.css";

type FavoritesContextValue = {
  /** The ids of the saved products. null for a guest, and until we know. */
  ids: ReadonlySet<string> | null;
  /** The heart: saves the product, or removes it. A guest logs in first, and then it's saved. */
  toggle: (productId: string) => void;
};

const FavoritesContext = createContext<FavoritesContextValue | null>(null);

// What a guest wanted to save, kept for this tab while they log in.
const WANTED_KEY = "favorite-after-login";
const MESSAGE_MS = 5000;
const FAILED = "Omiljene proizvode trenutno ne možemo da sačuvamo. Pokušajte ponovo.";

function save(productId: string) {
  return browserApi.PUT("/api/favorites/{product_id}/", { params: { path: { product_id: productId } } });
}

function remove(productId: string) {
  return browserApi.DELETE("/api/favorites/{product_id}/", { params: { path: { product_id: productId } } });
}

/** The saved ids, after saving what the customer clicked before logging in. */
async function loadIds() {
  const wanted = sessionStorage.getItem(WANTED_KEY);
  if (wanted) {
    sessionStorage.removeItem(WANTED_KEY);
    await save(wanted).catch(() => undefined);
  }
  const { data } = await browserApi.GET("/api/favorites/ids/");
  return data ? new Set(data) : null;
}

/**
 * The logged-in customer's favorites, for every heart in the shop and the count in the
 * header. In the root layout, so they're loaded once per visit and not once per card.
 */
export function FavoritesProvider({ children }: { children: React.ReactNode }) {
  const { user } = useAccount();
  const userId = user?.id ?? null;
  // Whose favorites these are: after logging out, or in as someone else, they don't count.
  const [saved, setSaved] = useState<{ userId: string; ids: ReadonlySet<string> } | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const busy = useRef(new Set<string>()); // products with a request on its way
  const router = useRouter();
  const pathname = usePathname();

  const ids = saved && saved.userId === userId ? saved.ids : null;

  useEffect(() => {
    if (!userId) return;
    let cancelled = false;
    loadIds()
      .then((loaded) => {
        if (!cancelled && loaded) setSaved({ userId, ids: loaded });
      })
      .catch(() => {}); // can't reach the API: the hearts stay empty, the shop works
    return () => {
      cancelled = true;
    };
  }, [userId]);

  useEffect(() => {
    if (!message) return;
    const timer = setTimeout(() => setMessage(null), MESSAGE_MS);
    return () => clearTimeout(timer);
  }, [message]);

  function mark(productId: string, on: boolean) {
    setSaved((current) => {
      if (!current) return current;
      const next = new Set(current.ids);
      if (on) next.add(productId);
      else next.delete(productId);
      return { ...current, ids: next };
    });
  }

  async function toggle(productId: string) {
    if (!userId) {
      sessionStorage.setItem(WANTED_KEY, productId);
      // With the page and filters of a listing, so they come back to the same place.
      router.push(loginHref(pathname + window.location.search));
      return;
    }
    if (!ids || busy.current.has(productId)) return;

    // The heart changes at once, and changes back if the API refuses.
    const on = !ids.has(productId);
    busy.current.add(productId);
    setMessage(null);
    mark(productId, on);
    try {
      const { response, error } = await (on ? save(productId) : remove(productId));
      if (!response.ok) {
        mark(productId, !on);
        setMessage(refusal(error));
      }
    } catch {
      mark(productId, !on);
      setMessage(FAILED);
    } finally {
      busy.current.delete(productId);
    }
  }

  return (
    <FavoritesContext value={{ ids, toggle }}>
      {children}
      {/* Always there, so a screen reader notices the text appearing in it. */}
      <div role="status" className={styles.message}>
        {message && <p>{message}</p>}
      </div>
    </FavoritesContext>
  );
}

function refusal(body: unknown) {
  const { code, limit } = (body ?? {}) as { code?: string; limit?: number };
  return code === "too_many_favorites" ? `Možete sačuvati najviše ${limit} omiljenih proizvoda.` : FAILED;
}

export function useFavorites() {
  const value = useContext(FavoritesContext);
  if (!value) {
    throw new Error("useFavorites() needs a <FavoritesProvider> above it (it's in the root layout).");
  }
  return value;
}
