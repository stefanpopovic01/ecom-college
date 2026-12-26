import { useEffect, useRef, useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router";

import { CenteredScreen } from "../auth/screens";
import screenStyles from "../auth/screens.module.css";
import { readRefusal, takeLinkToken, type LinkToken } from "../auth/passwords";
import { api } from "../lib/api/client";
import { FORGOT_PASSWORD_PATH, LOGIN_PATH } from "../paths";

import styles from "./LoginPage.module.css";

/**
 * /nova-lozinka: the page both emails link to, the invite for a new staff member and a
 * password reset. The same token and the same endpoint, so one page; only the words differ
 * a little. Setting the password ends every earlier login of the account.
 */
export function NewPasswordPage() {
  const navigate = useNavigate();
  // undefined: not read yet; null: the address had no link in it.
  const link = useRef<LinkToken | null | undefined>(undefined);
  const [linkInvalid, setLinkInvalid] = useState(false);
  const [problems, setProblems] = useState<string[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [sending, setSending] = useState(false);

  // Read once and taken out of the address bar. The ref keeps it when React runs this twice (development).
  useEffect(() => {
    if (link.current === undefined) link.current = takeLinkToken();
  }, []);

  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setError(null);
    setProblems([]);
    if (!link.current) {
      setLinkInvalid(true);
      return;
    }
    if (form.get("password") !== form.get("password_repeat")) {
      setProblems(["Lozinke se ne poklapaju."]);
      return;
    }
    setSending(true);
    try {
      const { response, error: refusal } = await api.POST("/api/auth/password-reset/confirm/", {
        body: { ...link.current, password: String(form.get("password")) },
      });
      if (response.ok) {
        void navigate(LOGIN_PATH, { state: { message: "Lozinka je postavljena. Prijavite se njom." } });
        return;
      }
      if (response.status === 400) {
        const refused = readRefusal(refusal);
        if (refused === "link") setLinkInvalid(true);
        else setProblems(refused);
      } else {
        setError("Lozinka nije sačuvana. Pokušajte ponovo za koji trenutak.");
      }
    } catch {
      setError("Server trenutno ne odgovara. Proverite vezu i pokušajte ponovo.");
    } finally {
      setSending(false);
    }
  }

  if (linkInvalid) {
    return (
      <CenteredScreen title="Link više ne važi">
        <div role="alert" className={styles.form}>
          <p className={screenStyles.text}>
            Link je istekao ili je već iskorišćen. Pozivnica i link za novu lozinku važe tri dana i rade jednom.
          </p>
          <p className={screenStyles.text}>
            Ako ste lozinku već postavili, samo se prijavite. Ako je pozivnica istekla, zamolite administratora da Vam
            pošalje novu, ili zatražite link ovde.
          </p>
          <Link to={FORGOT_PASSWORD_PATH} className="button button-primary">
            Zatraži novi link
          </Link>
          <Link to={LOGIN_PATH} className={screenStyles.textLink}>
            Na prijavu
          </Link>
        </div>
      </CenteredScreen>
    );
  }

  return (
    <CenteredScreen title="Nova lozinka">
      <form onSubmit={save} className={styles.form}>
        <p className={screenStyles.text}>Izaberite lozinku za panel. Posle ovoga se prijavljujete njom.</p>
        {/* The hint sits outside the label: inside, it would be read as part of the field's name. */}
        <div className={screenStyles.fieldWithHint}>
          <label className="field">
            Lozinka
            <input
              name="password"
              type="password"
              autoComplete="new-password"
              required
              minLength={8}
              className="input"
              aria-describedby="password-hint"
              aria-invalid={problems.length > 0 || undefined}
            />
          </label>
          <span id="password-hint" className={screenStyles.hint}>
            Najmanje 8 znakova, ne samo brojevi i ne nešto što liči na Vaše ime ili email.
          </span>
        </div>
        <label className="field">
          Ponovite lozinku
          <input name="password_repeat" type="password" autoComplete="new-password" required className="input" />
        </label>
        {problems.length > 0 && (
          <ul role="alert" className={`form-error ${screenStyles.problems}`}>
            {problems.map((problem) => (
              <li key={problem}>{problem}</li>
            ))}
          </ul>
        )}
        {error && (
          <p role="alert" className="form-error">
            {error}
          </p>
        )}
        <button type="submit" disabled={sending} className="button button-primary">
          {sending ? "Čuvanje…" : "Sačuvaj lozinku"}
        </button>
        <p className={screenStyles.text}>
          Imate Google nalog na adresi na koju je stigao email? Možete se{" "}
          <Link to={LOGIN_PATH} className={screenStyles.textLink}>
            prijaviti preko Google-a
          </Link>{" "}
          i bez lozinke.
        </p>
      </form>
    </CenteredScreen>
  );
}
