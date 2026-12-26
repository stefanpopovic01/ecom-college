import { useRef, type FormEvent } from "react";

import { Modal } from "../components/Modal";
import styles from "../components/Modal.module.css";
import { ApiError } from "../lib/api/query";

import { useUpdateUser, type UserChanges, type UserDetail } from "./queries";

/** "Izmeni podatke": name and phone. The email can't change here (it's how they sign in). */
export function DetailsDialog({
  user,
  onClose,
  onDone,
}: {
  user: UserDetail;
  onClose: () => void;
  onDone: (message: string) => void;
}) {
  const dialog = useRef<HTMLDialogElement>(null);
  const update = useUpdateUser(user.id);
  const phoneError = isPhoneError(update.error);

  function finish(message: string) {
    onDone(message);
    dialog.current?.close();
  }

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const text = (name: string) => String(form.get(name) ?? "").trim();
    const values = { first_name: text("first_name"), last_name: text("last_name"), phone: text("phone") };

    // Only what changed, like the other forms.
    const changes: UserChanges = {};
    if (values.first_name !== user.first_name) changes.first_name = values.first_name;
    if (values.last_name !== user.last_name) changes.last_name = values.last_name;
    if (values.phone !== (user.phone ?? "")) changes.phone = values.phone;
    if (Object.keys(changes).length === 0) {
      finish("Ništa nije promenjeno.");
      return;
    }
    update.mutate(changes, { onSuccess: () => finish("Podaci su sačuvani.") });
  }

  return (
    <Modal ref={dialog} labelledBy="details-title" busy={update.isPending} onClose={onClose}>
      <form onSubmit={submit} className={styles.form}>
        <h2 id="details-title">Izmeni podatke</h2>

        <div className={styles.pair}>
          <div className={styles.field}>
            <label htmlFor="details-first-name" className={styles.label}>
              Ime
            </label>
            <input
              id="details-first-name"
              name="first_name"
              defaultValue={user.first_name}
              required
              maxLength={150}
              className="input"
            />
          </div>
          <div className={styles.field}>
            <label htmlFor="details-last-name" className={styles.label}>
              Prezime
            </label>
            <input
              id="details-last-name"
              name="last_name"
              defaultValue={user.last_name}
              required
              maxLength={150}
              className="input"
            />
          </div>
        </div>

        <div className={styles.field}>
          <label htmlFor="details-phone" className={styles.label}>
            Telefon <span className={styles.optional}>(nije obavezno)</span>
          </label>
          <input
            id="details-phone"
            name="phone"
            type="tel"
            defaultValue={user.phone ?? ""}
            className="input"
            aria-invalid={phoneError || undefined}
            aria-describedby={phoneError ? "details-phone-hint details-phone-error" : "details-phone-hint"}
          />
          <span id="details-phone-hint" className={styles.hint}>
            Na primer 064 123 4567 ili +381 64 123 4567.
          </span>
          {phoneError && (
            <span id="details-phone-error" className={styles.error}>
              Ovo nije ispravan broj telefona.
            </span>
          )}
        </div>

        {update.error && (
          <p className="form-error" role="alert">
            {phoneError
              ? "Nije sačuvano. Proverite broj telefona."
              : update.error instanceof ApiError && update.error.status === 403
                ? "Vaša uloga ne dozvoljava ovu radnju."
                : "Nije sačuvano. Proverite vezu i pokušajte ponovo."}
          </p>
        )}

        <div className={styles.buttons}>
          <button type="button" className="button" onClick={() => dialog.current?.close()} disabled={update.isPending}>
            Odustani
          </button>
          <button type="submit" className="button button-primary" disabled={update.isPending}>
            {update.isPending ? "Čuvanje…" : "Sačuvaj"}
          </button>
        </div>
      </form>
    </Modal>
  );
}

/** The API's 400 names the field: {"phone": ["Enter a valid phone number."]}. */
function isPhoneError(error: Error | null) {
  return (
    error instanceof ApiError &&
    error.status === 400 &&
    typeof error.body === "object" &&
    error.body !== null &&
    "phone" in error.body
  );
}
