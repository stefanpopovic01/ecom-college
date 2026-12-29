import { useSyncExternalStore } from "react";

const never = () => () => undefined;

/**
 * False on the server and in the browser's first render of a component, then true.
 *
 * For what only the browser knows (who is logged in, their favorites) inside a <Suspense>:
 * that part can hydrate after the account has already loaded, and its first render must
 * still match the HTML the server sent.
 */
export function useHydrated() {
  return useSyncExternalStore(never, () => true, () => false);
}
