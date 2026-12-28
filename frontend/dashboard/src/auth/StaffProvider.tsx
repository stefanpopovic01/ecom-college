import { useCallback, useEffect, useState, type ReactNode } from "react";

import { api, LOGGED_OUT_EVENT } from "../lib/api/client";
import { queryClient } from "../lib/api/query";

import { StaffContext, type StaffState } from "./staff";

/**
 * After a logout, drop everything the panel loaded (orders, customers…). Otherwise the next
 * person to log in on this browser would briefly see the previous one's cached lists, even
 * where their own role doesn't allow it.
 */
function forgetData() {
  queryClient.clear();
}

/**
 * Logging out in one tab logs out every open panel tab. Otherwise another tab would keep
 * showing the orders and customers it had loaded, on a computer someone else may use next.
 * BroadcastChannel delivers to the other tabs only, never back to the sender. The cookies
 * are shared, so the other tabs are already logged out; the message only makes them show it.
 */
const otherTabs = typeof BroadcastChannel === "undefined" ? null : new BroadcastChannel("panel");
const LOGGED_OUT_MESSAGE = "logged-out";

/** Knows who is logged in, for the whole panel. Asks the API once when the panel opens. */
export function StaffProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<StaffState>({ status: "loading" });

  const reload = useCallback(async () => {
    try {
      const { data, response } = await api.GET("/api/staff/me/");
      if (data) {
        setState({ status: "staff", staff: data });
      } else if (response.status === 401) {
        setState({ status: "logged-out" });
      } else if (response.status === 403) {
        setState({ status: "not-staff" });
      } else {
        setState({ status: "unreachable" }); // a 500 from Django, or a proxy error
      }
    } catch {
      setState({ status: "unreachable" }); // no answer at all: Django down, or no network
    }
  }, []);

  const logOut = useCallback(async () => {
    // Clears both cookies on the API's side, but only if the request gets there. Without an
    // answer (no network) the cookies stay in the browser and the session would come back on
    // the next reload, so the panel doesn't pretend: the staff member stays logged in and is
    // told to try again. On a shared computer, "logged out" has to be true.
    const ended = await api
      .POST("/api/auth/token/logout/")
      .then(({ response }) => response.ok)
      .catch(() => false);
    if (ended) {
      forgetData();
      setState({ status: "logged-out" });
      otherTabs?.postMessage(LOGGED_OUT_MESSAGE);
    }
    return ended;
  }, []);

  useEffect(() => {
    // reload() sets state only after its await, when the answer arrives, never during
    // the effect itself; the linter can't see through the function call.
    // oxlint-disable-next-line react/set-state-in-effect
    void reload();
  }, [reload]);

  // The client found the login gone mid-session (password changed, account deactivated,
  // 14 days passed), or the staff member logged out in another tab: show the login page
  // instead of a panel whose every request fails.
  useEffect(() => {
    const onLoggedOut = () => {
      forgetData();
      setState({ status: "logged-out" });
    };
    const onTabMessage = (event: MessageEvent) => {
      if (event.data === LOGGED_OUT_MESSAGE) onLoggedOut();
    };
    window.addEventListener(LOGGED_OUT_EVENT, onLoggedOut);
    otherTabs?.addEventListener("message", onTabMessage);
    return () => {
      window.removeEventListener(LOGGED_OUT_EVENT, onLoggedOut);
      otherTabs?.removeEventListener("message", onTabMessage);
    };
  }, []);

  return <StaffContext value={{ state, reload, logOut }}>{children}</StaffContext>;
}
