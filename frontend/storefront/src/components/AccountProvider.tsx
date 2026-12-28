"use client";

import { createContext, useContext, useEffect, useState } from "react";

import { browserApi } from "@/lib/api/browser";
import type { components } from "@/lib/api/schema";
import { hasLoginHint, LOGGED_OUT_EVENT, setLoginHint } from "@/lib/session";
import { listenToOtherTabs, tellOtherTabs } from "@/lib/tabs";

export type User = components["schemas"]["User"];

type AccountState = {
  user: User | null; // null for a guest, and until we know
  ready: boolean; // false until we know, so nothing shows "log in" to someone logged in
};

type AccountContextValue = AccountState & {
  /** After login or registration: the cookies are set, remember who it is. */
  loggedIn: (user: User) => void;
  /** After the customer changed their details: the API's answer replaces ours. */
  updated: (user: User) => void;
  /** Ask the API again (the email was just verified on another page). */
  reload: () => void;
  /** "Odjavi se": true once the API ended the session. False when it couldn't be reached. */
  logOut: () => Promise<boolean>;
  /** The account was just deleted (that answer already cleared the cookies): forget it here. */
  forgetLogin: () => void;
};

const AccountContext = createContext<AccountContextValue | null>(null);

/** The logged-in customer, or null. Asks the API only when this browser has logged in. */
async function loadUser(): Promise<User | null> {
  if (!hasLoginHint()) return null;
  const { data, response } = await browserApi.GET("/api/auth/me/");
  // Only a 401 (after refresh and one retry) means the login is gone. A 503 or 429 means
  // the API couldn't say: a guest for now, but the hint stays for the next visit.
  if (response.status === 401) setLoginHint(false);
  return data ?? null;
}

/**
 * Who is logged in, for every page: the header, checkout, the account pages. In the root
 * layout like the cart, so it's asked once per visit, not per page.
 */
export function AccountProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState<AccountState>({ user: null, ready: false });

  useEffect(() => {
    let cancelled = false;
    loadUser()
      .then((user) => {
        if (!cancelled) setState({ user, ready: true });
      })
      .catch(() => {
        // The API can't be reached: treat as a guest for now, but keep the hint.
        if (!cancelled) setState({ user: null, ready: true });
      });

    // A request elsewhere found the login gone: forget the user.
    const forget = () => setState({ user: null, ready: true });
    window.addEventListener(LOGGED_OUT_EVENT, forget);
    return () => {
      cancelled = true;
      window.removeEventListener(LOGGED_OUT_EVENT, forget);
    };
  }, []);

  function loggedIn(user: User) {
    setLoginHint(true);
    setState({ user, ready: true });
    tellOtherTabs("account-changed");
  }

  function updated(user: User) {
    setState({ user, ready: true });
  }

  // Logged in or out in another tab: ask the API who this is now.
  useEffect(
    () =>
      listenToOtherTabs((message) => {
        if (message !== "account-changed") return;
        loadUser()
          .then((user) => setState({ user, ready: true }))
          .catch(() => {});
      }),
    [],
  );

  function reload() {
    loadUser()
      .then((user) => setState({ user, ready: true }))
      .catch(() => {}); // can't reach the API: keep what we have
  }

  /** The event tells the cart too: the account's cart stays with the account, and this browser starts empty. */
  function forgetLogin() {
    setLoginHint(false);
    window.dispatchEvent(new Event(LOGGED_OUT_EVENT));
    tellOtherTabs("account-changed");
  }

  /**
   * Logout always succeeds on the API's side (it clears both cookies whatever state they're
   * in), but only if the request gets there. Without an answer (no network) the cookies are
   * still in the browser and the session goes on, so the shop doesn't pretend: it keeps the
   * customer logged in and the page says to try again.
   */
  async function logOut() {
    const ended = await browserApi
      .POST("/api/auth/token/logout/", {})
      .then(({ response }) => response.ok)
      .catch(() => false);
    if (ended) forgetLogin();
    return ended;
  }

  return (
    <AccountContext value={{ ...state, loggedIn, updated, reload, logOut, forgetLogin }}>{children}</AccountContext>
  );
}

export function useAccount() {
  const value = useContext(AccountContext);
  if (!value) {
    throw new Error("useAccount() needs an <AccountProvider> above it (it's in the root layout).");
  }
  return value;
}
