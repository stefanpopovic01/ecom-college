import { useEffect, useRef, useState } from "react";

import { api } from "../lib/api/client";

import { GOOGLE_CLIENT_ID, loadGoogle, setCredentialHandler } from "./google";
import styles from "./screens.module.css";

function refusalMessage(status: number, code: string) {
  if (status === 403 && code === "not_staff") {
    return "Ovaj Google nalog nije nalog zaposlenog. Prijavite se adresom na koju ste dobili pozivnicu.";
  }
  if (status === 403) return "Ovaj nalog je isključen. Javite se administratoru.";
  if (status === 429) return "Previše pokušaja prijave. Sačekajte malo pa pokušajte ponovo.";
  return "Prijava preko Google naloga nije uspela. Pokušajte ponovo.";
}

/**
 * "Prijavite se uz Google" on the panel's login page. Google's own button opens Google's
 * window and hands back a signed token; the API's staff-only endpoint checks it with Google
 * and logs in only an existing staff account. Without a client ID: no button.
 */
export function GoogleButton({ onLoggedIn }: { onLoggedIn: () => Promise<void> }) {
  const container = useRef<HTMLDivElement>(null);
  const [error, setError] = useState<string | null>(null);
  const [unavailable, setUnavailable] = useState(false);

  useEffect(() => {
    if (!GOOGLE_CLIENT_ID) return;
    let current = true;

    async function logIn(credential: string) {
      setError(null);
      try {
        const { response, error: refusal } = await api.POST("/api/auth/staff/google/", { body: { credential } });
        if (response.ok) {
          await onLoggedIn();
          return;
        }
        const code = (refusal as { code?: string } | undefined)?.code ?? "";
        setError(refusalMessage(response.status, code));
      } catch {
        setError("Server trenutno ne odgovara. Proverite vezu i pokušajte ponovo.");
      }
    }

    setCredentialHandler(logIn);
    loadGoogle(GOOGLE_CLIENT_ID)
      .then((google) => {
        if (!current || !container.current) return;
        google.renderButton(container.current, {
          type: "standard",
          theme: "outline",
          size: "large",
          text: "signin_with",
          locale: "sr-Latn",
          width: Math.min(container.current.offsetWidth, 400), // Google allows at most 400px
        });
      })
      .catch(() => current && setUnavailable(true)); // blocked by an extension, or offline

    return () => {
      current = false;
      setCredentialHandler(null);
    };
  }, [onLoggedIn]);

  if (!GOOGLE_CLIENT_ID) return null;

  return (
    <>
      <div ref={container} className={styles.google} data-testid="google-button" />
      {unavailable && <p className={styles.text}>Prijava preko Google-a trenutno nije dostupna.</p>}
      {error && (
        <p role="alert" className="form-error">
          {error}
        </p>
      )}
      <p className={styles.or}>ili</p>
    </>
  );
}
