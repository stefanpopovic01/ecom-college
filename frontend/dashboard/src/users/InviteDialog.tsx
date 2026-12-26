import { useRef, useState, type FormEvent } from "react";

import { Modal } from "../components/Modal";
import styles from "../components/Modal.module.css";
import { ApiError } from "../lib/api/query";

import { useInviteStaff } from "./queries";
import { ROLES } from "./roles";

// Name and surname are only "required", which the browser checks before sending.
type Errors = { email?: string; groups?: string };

/** "Pozovi zaposlenog": creates the account and emails a link to set a password. */
export function InviteDialog({ onClose, onDone }: { onClose: () => void; onDone: (message: string) => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const invite = useInviteStaff();
  const [roles, setRoles] = useState<string[]>([]);
  const [checked, setChecked] = useState<Errors>({});

  const errors = { ...apiErrors(invite.error), ...checked };

  function toggle(role: string, on: boolean) {
    setRoles((old) => (on ? [...old, role] : old.filter((name) => name !== role)));
  }

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    // The browser checks the text fields (required, type="email"); a checkbox group it can't.
    const found: Errors = roles.length === 0 ? { groups: "Izaberite bar jednu ulogu." } : {};
    setChecked(found);
    if (found.groups) return;

    const form = new FormData(event.currentTarget);
    const text = (name: string) => String(form.get(name) ?? "").trim();
    invite.mutate(
      { email: text("email"), first_name: text("first_name"), last_name: text("last_name"), groups: roles },
      {
        onSuccess: (user) => {
          onDone(`Pozivnica je poslata na ${user.email}.`);
          dialog.current?.close();
        },
      },
    );
  }

  return (
    <Modal ref={dialog} labelledBy="invite-title" busy={invite.isPending} onClose={onClose}>
      <form onSubmit={submit} className={styles.form}>
        <h2 id="invite-title">Pozovi zaposlenog</h2>
        <p className={styles.hint}>
          Na adresu stiže email sa linkom za lozinku, koji važi tri dana. Umesto lozinke, zaposleni može da se prijavi i
          preko Google naloga na toj adresi.
        </p>

        <div className={styles.field}>
          <label htmlFor="invite-email" className={styles.label}>
            Email
          </label>
          <input
            id="invite-email"
            name="email"
            type="email"
            autoComplete="off"
            required
            className="input"
            aria-invalid={errors.email ? true : undefined}
            aria-describedby={errors.email ? "invite-email-error" : undefined}
          />
          {errors.email && (
            <span id="invite-email-error" className={styles.error}>
              {errors.email}
            </span>
          )}
        </div>

        <div className={styles.pair}>
          <div className={styles.field}>
            <label htmlFor="invite-first-name" className={styles.label}>
              Ime
            </label>
            <input id="invite-first-name" name="first_name" required maxLength={150} className="input" />
          </div>
          <div className={styles.field}>
            <label htmlFor="invite-last-name" className={styles.label}>
              Prezime
            </label>
            <input id="invite-last-name" name="last_name" required maxLength={150} className="input" />
          </div>
        </div>

        <fieldset
          className={styles.fieldset}
          aria-invalid={errors.groups ? true : undefined}
          aria-describedby={errors.groups ? "invite-roles-error" : undefined}
        >
          <legend>Uloge</legend>
          {ROLES.map((role) => (
            <label key={role.name} className={styles.check}>
              <input
                type="checkbox"
                checked={roles.includes(role.name)}
                onChange={(event) => toggle(role.name, event.target.checked)}
              />
              <span>
                {role.name}
                <span className={styles.hint}>{role.description}</span>
              </span>
            </label>
          ))}
          {errors.groups && (
            <span id="invite-roles-error" className={styles.error}>
              {errors.groups}
            </span>
          )}
        </fieldset>

        {invite.error && (
          <p className="form-error" role="alert">
            {errorMessage(invite.error)}
          </p>
        )}

        <div className={styles.buttons}>
          <button type="button" className="button" onClick={() => dialog.current?.close()} disabled={invite.isPending}>
            Odustani
          </button>
          <button type="submit" className="button button-primary" disabled={invite.isPending}>
            {invite.isPending ? "Slanje…" : "Pošalji pozivnicu"}
          </button>
        </div>
      </form>
    </Modal>
  );
}

/** The API's 400 names the wrong fields, in English (accounts/staff_serializers.py). */
function apiErrors(error: Error | null): Errors {
  if (!(error instanceof ApiError) || error.status !== 400) return {};
  if (typeof error.body !== "object" || error.body === null) return {};
  const body = error.body as Record<string, unknown>;
  const errors: Errors = {};
  if ("email" in body) {
    errors.email = JSON.stringify(body.email).includes("already exists")
      ? "Nalog sa ovom adresom već postoji, možda kao kupac. Zaposlenog pozovite drugom adresom."
      : "Unesite ispravnu email adresu.";
  }
  if ("groups" in body) errors.groups = "Ove uloge ne postoje na serveru. Osvežite stranu.";
  return errors;
}

function errorMessage(error: Error) {
  if (error instanceof ApiError) {
    if (error.status === 400) return "Pozivnica nije poslata. Proverite označena polja.";
    if (error.status === 403) return "Vaša uloga ne dozvoljava pozivanje zaposlenih.";
  }
  return "Pozivnica nije poslata. Proverite vezu i pokušajte ponovo.";
}
