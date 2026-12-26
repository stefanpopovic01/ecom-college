import { useRef, useState } from "react";
import { Link, useLocation, useParams } from "react-router";

import { useCan, useStaff } from "../auth/staff";
import { Modal } from "../components/Modal";
import modalStyles from "../components/Modal.module.css";
import { PageHeader } from "../components/PageHeader";
import { ApiError } from "../lib/api/query";
import { formatDateTime } from "../lib/format";
import { stateText } from "../products/navigation";
import productStyles from "../products/ProductPage.module.css";

import { DetailsDialog } from "./DetailsDialog";
import { useSendEmail, useSetActive, useSetRoles, useUser, type UserDetail } from "./queries";
import { fullName, lastLoginText, ROLES, signInText, splitRoles, STATUS_LABELS, userStatus } from "./roles";
import styles from "./Users.module.css";

/** /korisnici/:id: one person's details, roles, sign-in and the actions on their account. */
export function UserPage() {
  const { userId = "" } = useParams();
  const user = useUser(userId);
  const listSearch = stateText(useLocation().state, "listSearch");

  return (
    <>
      <Link to={`/korisnici${listSearch}`} className={productStyles.back}>
        ← Korisnici
      </Link>
      {user.isPending ? (
        <PageSkeleton />
      ) : user.isError ? (
        <div className={productStyles.error} role="alert">
          <p>
            {user.error instanceof ApiError && user.error.status === 404
              ? "Ovaj korisnik ne postoji."
              : "Korisnik trenutno ne može da se učita."}
          </p>
          {!(user.error instanceof ApiError && user.error.status === 404) && (
            <button type="button" className="button" onClick={() => void user.refetch()}>
              Pokušaj ponovo
            </button>
          )}
        </div>
      ) : (
        // key: a message about one person doesn't carry over to the next.
        <UserDetails key={userId} user={user.data} />
      )}
    </>
  );
}

function UserDetails({ user }: { user: UserDetail }) {
  const can = useCan();
  const { state } = useStaff();
  const setActive = useSetActive(user.id);
  const [message, setMessage] = useState("");
  const [editing, setEditing] = useState(false);
  const [deactivating, setDeactivating] = useState(false);

  // accounts.change_user: the API's rule for every change here. Podrška only views.
  const canChange = can("accounts.change_user");
  // The server refuses both for your own account; the buttons aren't offered either.
  const isMe = state.status === "staff" && state.staff.id === user.id;
  const status = userStatus(user);

  function activate() {
    setMessage("");
    setActive.mutate(true, { onSuccess: () => setMessage("Nalog je ponovo aktivan. Korisnik može da se prijavi.") });
  }

  return (
    <>
      <PageHeader title={fullName(user) || user.email} titleClassName={styles.title}>
        {canChange && (
          <>
            <button type="button" className="button" onClick={() => setEditing(true)}>
              Izmeni podatke
            </button>
            {!isMe &&
              (user.is_active ? (
                <button type="button" className="button button-danger" onClick={() => setDeactivating(true)}>
                  Deaktiviraj
                </button>
              ) : (
                <button type="button" className="button" disabled={setActive.isPending} onClick={activate}>
                  {setActive.isPending ? "Čuvanje…" : "Aktiviraj"}
                </button>
              ))}
          </>
        )}
      </PageHeader>
      <p className={productStyles.summary}>
        <span className={`${styles.badge} ${styles[status]}`}>{STATUS_LABELS[status]}</span>
        <span>{user.is_staff ? "Zaposleni" : "Kupac"}</span>
        <span className={styles.email}>{user.email}</span>
      </p>

      <p role="status" className={message ? productStyles.result : undefined}>
        {message}
      </p>
      {setActive.error && (
        <p className="form-error" role="alert">
          {setActive.error instanceof ApiError && setActive.error.status === 403
            ? "Vaša uloga ne dozvoljava ovu radnju."
            : "Nije sačuvano. Proverite vezu i pokušajte ponovo."}
        </p>
      )}

      <div className={productStyles.layout}>
        <div className={productStyles.main}>
          {user.is_staff ? (
            <RolesPanel user={user} canChange={canChange} isMe={isMe} onSaved={setMessage} />
          ) : (
            <CustomerOrdersPanel user={user} />
          )}
        </div>
        <div className={productStyles.side}>
          <section className={productStyles.panel}>
            <h2>Podaci</h2>
            <dl className={productStyles.facts}>
              <dt>Email</dt>
              <dd className={styles.email}>
                {user.email}
                {!user.is_staff && !user.email_verified_at && (
                  <span className={`${styles.note} ${styles.block}`}>Nije potvrđen</span>
                )}
              </dd>
              <dt>Telefon</dt>
              <dd>{user.phone || "Nije unet"}</dd>
              <dt>{user.is_staff ? "Nalog napravljen" : "Registrovan"}</dt>
              <dd>{formatDateTime(user.created_at)}</dd>
            </dl>
          </section>
          <SignInPanel user={user} canChange={canChange} onSent={setMessage} />
        </div>
      </div>

      {editing && <DetailsDialog user={user} onClose={() => setEditing(false)} onDone={setMessage} />}
      {deactivating && (
        <DeactivateDialog
          user={user}
          onClose={() => setDeactivating(false)}
          onDone={() => setMessage("Nalog je deaktiviran. Korisnik je odjavljen i ne može da se prijavi.")}
        />
      )}
    </>
  );
}

/** A staff member's roles: checkboxes for an administrator, a plain list for everyone else. */
function RolesPanel({
  user,
  canChange,
  isMe,
  onSaved,
}: {
  user: UserDetail;
  canChange: boolean;
  isMe: boolean;
  onSaved: (message: string) => void;
}) {
  const setRoles = useSetRoles(user.id);
  const { assignable, other } = splitRoles(user.groups);
  const [chosen, setChosen] = useState<string[]>(assignable);

  if (user.is_superuser) {
    return (
      <section className={productStyles.panel}>
        <h2>Uloge</h2>
        <p>Superkorisnik ima sve dozvole, pa mu uloge nisu potrebne.</p>
      </section>
    );
  }

  if (!canChange || isMe) {
    return (
      <section className={productStyles.panel}>
        <h2>Uloge</h2>
        {user.groups.length > 0 ? (
          <ul className={styles.roleList}>
            {user.groups.map((name) => (
              <li key={name}>
                <span className={styles.name}>{name}</span>
                <span className={styles.muted}>{ROLES.find((role) => role.name === name)?.description}</span>
              </li>
            ))}
          </ul>
        ) : (
          <p className={styles.muted}>Bez uloge: u panelu ne može ništa da otvori.</p>
        )}
        {isMe && canChange && (
          <p className={styles.lockNote}>Svoje uloge ne možete menjati. To radi drugi administrator.</p>
        )}
      </section>
    );
  }

  const unchanged = chosen.length === assignable.length && chosen.every((name) => assignable.includes(name));
  const toggle = (name: string, on: boolean) =>
    setChosen((old) => (on ? [...old, name] : old.filter((role) => role !== name)));

  function save() {
    setRoles.mutate(chosen, {
      onSuccess: () => onSaved(`Uloge su sačuvane. ${user.first_name} se ponovo prijavljuje da bi ih video.`),
    });
  }

  return (
    <section className={productStyles.panel}>
      <h2>Uloge</h2>
      <fieldset className={modalStyles.fieldset}>
        <legend className={styles.visuallyHidden}>Uloge</legend>
        {ROLES.map((role) => (
          <label key={role.name} className={modalStyles.check}>
            <input
              type="checkbox"
              checked={chosen.includes(role.name)}
              onChange={(event) => toggle(role.name, event.target.checked)}
            />
            <span>
              {role.name}
              <span className={modalStyles.hint}>{role.description}</span>
            </span>
          </label>
        ))}
      </fieldset>
      {other.length > 0 && (
        <p className={styles.lockNote}>
          Ima i staru ulogu {other.map((name) => `„${name}”`).join(", ")}, koje nema na spisku. Čuvanje je uklanja.
        </p>
      )}
      <p className={styles.muted}>
        Posle čuvanja, {user.first_name || "korisnik"} se odjavljuje sa svih uređaja i ponovo prijavljuje, da bi panel
        pokazao nove dozvole.
      </p>
      {setRoles.error && (
        <p className="form-error" role="alert">
          {setRoles.error instanceof ApiError && setRoles.error.status === 403
            ? "Vaša uloga ne dozvoljava ovu radnju."
            : setRoles.error instanceof ApiError && setRoles.error.status === 400
              ? "Uloge nisu sačuvane. Osvežite stranu i pokušajte ponovo."
              : "Uloge nisu sačuvane. Proverite vezu i pokušajte ponovo."}
        </p>
      )}
      <div className={styles.panelButtons}>
        {chosen.length === 0 && <span className={styles.muted}>Izaberite bar jednu ulogu.</span>}
        <button
          type="button"
          className="button button-primary"
          disabled={unchanged || chosen.length === 0 || setRoles.isPending}
          onClick={save}
        >
          {setRoles.isPending ? "Čuvanje…" : "Sačuvaj uloge"}
        </button>
      </div>
    </section>
  );
}

/** How they sign in, and the emails an administrator can send for them. */
function SignInPanel({
  user,
  canChange,
  onSent,
}: {
  user: UserDetail;
  canChange: boolean;
  onSent: (message: string) => void;
}) {
  const send = useSendEmail(user.id);
  const invited = userStatus(user) === "invited";
  // The API refuses both for a deactivated account; a verified email needs no second link.
  const canSendPassword = canChange && user.is_active;
  const canSendVerification = canChange && user.is_active && !user.is_staff && !user.email_verified_at;

  function sendPassword() {
    send.mutate("password", { onSuccess: () => onSent(`Link za lozinku je poslat na ${user.email}.`) });
  }

  function sendVerification() {
    send.mutate("verification", { onSuccess: () => onSent(`Link za potvrdu je ponovo poslat na ${user.email}.`) });
  }

  return (
    <section className={productStyles.panel}>
      <h2>Prijava</h2>
      <dl className={productStyles.facts}>
        <dt>Način prijave</dt>
        <dd>{signInText(user)}</dd>
        <dt>Poslednja prijava</dt>
        <dd>{lastLoginText(user.last_login)}</dd>
      </dl>
      {(canSendPassword || canSendVerification) && (
        <div className={styles.sideActions}>
          {canSendPassword && (
            <>
              <button type="button" className="button" disabled={send.isPending} onClick={sendPassword}>
                Pošalji link za lozinku
              </button>
              <span className={styles.muted}>
                {invited
                  ? "Pozivnica važi tri dana. Novi link radi kao nova pozivnica."
                  : "Link važi tri dana. Postojeća lozinka radi dok je ne promeni."}
              </span>
            </>
          )}
          {canSendVerification && (
            <button type="button" className="button" disabled={send.isPending} onClick={sendVerification}>
              Pošalji ponovo potvrdu emaila
            </button>
          )}
        </div>
      )}
      {send.error && (
        <p className="form-error" role="alert">
          {send.error instanceof ApiError && send.error.status === 503
            ? "Email trenutno ne može da se pošalje. Pokušajte ponovo za nekoliko minuta."
            : send.error instanceof ApiError && send.error.status === 403
              ? "Vaša uloga ne dozvoljava ovu radnju."
              : "Email nije poslat. Proverite vezu i pokušajte ponovo."}
        </p>
      )}
    </section>
  );
}

/** A customer's orders: the orders list, searched by their email. */
function CustomerOrdersPanel({ user }: { user: UserDetail }) {
  const can = useCan();
  return (
    <section className={productStyles.panel}>
      <h2>Porudžbine</h2>
      {can("orders.view_order") ? (
        <>
          <p>
            <Link to={`/porudzbine?${new URLSearchParams({ pretraga: user.email })}`} className="button">
              Porudžbine ovog kupca
            </Link>
          </p>
          <p className={styles.muted}>
            Pretraga po email adresi, pa prikazuje i porudžbine bez naloga poslate sa iste adrese.
          </p>
        </>
      ) : (
        <p className={styles.muted}>Vaša uloga ne otvara porudžbine.</p>
      )}
    </section>
  );
}

function DeactivateDialog({ user, onClose, onDone }: { user: UserDetail; onClose: () => void; onDone: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const setActive = useSetActive(user.id);
  const name = fullName(user) || user.email;

  return (
    <Modal ref={dialog} labelledBy="deactivate-title" busy={setActive.isPending} onClose={onClose}>
      <div className={modalStyles.form}>
        <h2 id="deactivate-title">Deaktivirati nalog: {name}?</h2>
        <p>
          Odjavljuje se sa svih uređaja i više ne može da se prijavi, ni lozinkom ni preko Google naloga.
          {user.is_staff ? " Panel mu se zatvara odmah." : " Porudžbine i adrese ostaju sačuvane."}
        </p>
        <p>Nalog možete kasnije ponovo aktivirati.</p>
        {setActive.error && (
          <p className="form-error" role="alert">
            {setActive.error instanceof ApiError && setActive.error.status === 403
              ? "Vaša uloga ne dozvoljava ovu radnju."
              : "Nalog nije deaktiviran. Proverite vezu i pokušajte ponovo."}
          </p>
        )}
        <div className={modalStyles.buttons}>
          <button
            type="button"
            className="button"
            onClick={() => dialog.current?.close()}
            disabled={setActive.isPending}
            autoFocus
          >
            Odustani
          </button>
          <button
            type="button"
            className="button button-danger-solid"
            disabled={setActive.isPending}
            onClick={() =>
              setActive.mutate(false, {
                onSuccess: () => {
                  onDone();
                  dialog.current?.close();
                },
              })
            }
          >
            {setActive.isPending ? "Čuvanje…" : "Deaktiviraj"}
          </button>
        </div>
      </div>
    </Modal>
  );
}

/** The page's shape while the user loads. */
function PageSkeleton() {
  return (
    <div aria-busy="true" aria-label="Učitavanje korisnika">
      <div className={styles.skeletonRow}>
        <span style={{ width: "14rem", height: "1.75rem" }} />
      </div>
      <div className={productStyles.layout}>
        <div className={productStyles.panel}>
          <div className={styles.skeletonRow}>
            <span style={{ width: "10rem" }} />
          </div>
          <div className={styles.skeletonRow}>
            <span style={{ width: "16rem" }} />
          </div>
        </div>
        <div className={productStyles.panel}>
          <div className={styles.skeletonRow}>
            <span style={{ width: "8rem" }} />
          </div>
        </div>
      </div>
    </div>
  );
}
