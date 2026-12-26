import { useState, type FormEvent } from "react";
import { Link } from "react-router";

import { CenteredScreen } from "../auth/screens";
import screenStyles from "../auth/screens.module.css";
import { api } from "../lib/api/client";
import { LOGIN_PATH } from "../paths";

import styles from "./LoginPage.module.css";

/**
 * /zaboravljena-lozinka: emails a link to /nova-lozinka. The answer is the same whether the
 * address has an account or not (the API's too), so this page can't be used to find out
 * which addresses belong to staff.
 */
export function ForgotPasswordPage() {
  const [sent, setSent] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [sending, setSending] = useState(false);

  async function send(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const email = String(new FormData(event.currentTarget).get("email")).trim();
    setSending(true);
    setError(null);
    try {
      const { response } = await api.POST("/api/auth/password-reset/", { body: { email } });
      if (response.ok) setSent(true);
      else if (response.status === 429) setError("Previše zahteva. Pokušajte ponovo za sat vremena.");
      else setError("Zahtev nije poslat. Pokušajte ponovo za koji trenutak.");
    } catch {
      setError("Server trenutno ne odgovara. Proverite vezu i pokušajte ponovo.");
    } finally {
      setSending(false);
    }
  }

  if (sent) {
    return (
      <CenteredScreen title="Proverite email">
        <div role="status" className={styles.form}>
          <p className={screenStyles.text}>
            Ako za tu adresu postoji nalog, poslali smo link za novu lozinku. Važi tri dana. Ako ne stigne za nekoliko
            minuta, pogledajte i neželjenu poštu.
          </p>
          <Link to={LOGIN_PATH} className={screenStyles.textLink}>
            Na prijavu
          </Link>
        </div>
      </CenteredScreen>
    );
  }

  return (
    <CenteredScreen title="Zaboravljena lozinka">
      <form onSubmit={send} className={styles.form}>
        <p className={screenStyles.text}>Upišite email kojim se prijavljujete. Poslaćemo link za novu lozinku.</p>
        <label className="field">
          Email
          <input name="email" type="email" autoComplete="username" required className="input" />
        </label>
        {error && (
          <p role="alert" className="form-error">
            {error}
          </p>
        )}
        <button type="submit" disabled={sending} className="button button-primary">
          {sending ? "Slanje…" : "Pošalji link"}
        </button>
        <Link to={LOGIN_PATH} className={screenStyles.textLink}>
          Nazad na prijavu
        </Link>
      </form>
    </CenteredScreen>
  );
}
