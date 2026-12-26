/**
 * Google's sign-in script (Google Identity Services), loaded only when the login page needs
 * it. It comes from Google's server, so at deploy the panel's CSP has to allow
 * accounts.google.com/gsi (docs/decisions.md, deployment notes).
 */

export const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID;

// The small part of the script used here.
type GoogleId = {
  initialize: (options: { client_id: string; callback: (response: { credential: string }) => void }) => void;
  renderButton: (parent: HTMLElement, options: Record<string, string | number>) => void;
};
declare global {
  interface Window {
    google?: { accounts: { id: GoogleId } };
  }
}

let loading: Promise<GoogleId> | null = null;
// Google wants initialize() once per page load. The button on screen puts its handler here,
// and the one callback passes each token to it.
let onCredential: ((credential: string) => void) | null = null;

/** Loads the script once, initialises it once, and resolves with Google's API. */
export function loadGoogle(clientId: string): Promise<GoogleId> {
  loading ??= new Promise<GoogleId>((resolve, reject) => {
    const script = document.createElement("script");
    script.src = "https://accounts.google.com/gsi/client";
    script.async = true;
    script.onload = () => {
      const google = window.google?.accounts.id;
      if (!google) return reject(new Error("Google's script loaded without its API."));
      google.initialize({ client_id: clientId, callback: (response) => onCredential?.(response.credential) });
      resolve(google);
    };
    script.onerror = () => {
      loading = null; // try again next time the page opens
      reject(new Error("Google's script didn't load."));
    };
    document.head.append(script);
  });
  return loading;
}

/** Where the next Google token goes: the button that's on screen now. */
export function setCredentialHandler(handler: ((credential: string) => void) | null) {
  onCredential = handler;
}
