import { useState, type FormEvent } from "react";
import { Link, useLocation, useNavigate, useSearchParams } from "react-router";

import { useCan, useStaff } from "../auth/staff";
import listStyles from "../components/ListPage.module.css";
import { PageHeader } from "../components/PageHeader";
import { ApiError } from "../lib/api/query";
import productStyles from "../products/ProductPage.module.css";

import { InviteDialog } from "./InviteDialog";
import { useUsers, type UserFilters, type UserRow } from "./queries";
import { fullName, lastLoginText, rolesText, STATUS_LABELS, userStatus } from "./roles";
import styles from "./Users.module.css";

const PAGE_SIZE = 24; // the API's PAGE_SIZE (backend/core/settings.py)

// The tabs: the address value, what the API filters on, the label. Staff first: it's the
// shorter list, and the one the invite button belongs to.
const TABS = [
  { value: null, staff: true, label: "Zaposleni" },
  { value: "kupci", staff: false, label: "Kupci" },
] as const;

/** The address's ?... -> filters, like the other lists: refresh and the back button keep them. */
function readFilters(params: URLSearchParams): UserFilters {
  const tab = TABS.find((option) => option.value === params.get("vrsta")) ?? TABS[0];
  const page = Number(params.get("strana"));
  return {
    staff: tab.staff,
    search: params.get("pretraga") ?? "",
    page: Number.isInteger(page) && page > 1 ? page : 1,
  };
}

function writeFilters(filters: UserFilters) {
  const params = new URLSearchParams();
  const tab = TABS.find((option) => option.staff === filters.staff);
  if (tab?.value) params.set("vrsta", tab.value);
  if (filters.search) params.set("pretraga", filters.search);
  if (filters.page > 1) params.set("strana", String(filters.page));
  return params;
}

/** /korisnici: staff and customers, each on its own tab, newest first. */
export function UsersPage() {
  const [params, setParams] = useSearchParams();
  const filters = readFilters(params);
  const users = useUsers(filters);
  const can = useCan();
  const [inviting, setInviting] = useState(false);
  const [message, setMessage] = useState("");

  function update(changes: Partial<UserFilters>) {
    const page = "page" in changes ? (changes.page ?? 1) : 1;
    setParams(writeFilters({ ...filters, ...changes, page }));
  }

  function onSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    update({ search: String(new FormData(event.currentTarget).get("pretraga") ?? "").trim() });
  }

  function invited(text: string) {
    setMessage(text);
    // The new person is on the staff tab, at the top (newest first).
    setParams(writeFilters({ staff: true, search: "", page: 1 }));
  }

  const pages = users.data ? Math.max(1, Math.ceil(users.data.count / PAGE_SIZE)) : 1;
  const what = filters.staff ? "zaposlenih" : "kupaca";

  return (
    <>
      <PageHeader title="Korisnici">
        {/* accounts.add_user: the API's rule for inviting (StrictModelPermissions on POST). */}
        {can("accounts.add_user") && (
          <button type="button" className="button button-primary" onClick={() => setInviting(true)}>
            Pozovi zaposlenog
          </button>
        )}
      </PageHeader>

      <p role="status" className={message ? productStyles.result : undefined}>
        {message}
      </p>

      <nav aria-label="Zaposleni ili kupci" className={listStyles.tabs}>
        {TABS.map((tab) => (
          <Link
            key={tab.label}
            to={`?${writeFilters({ staff: tab.staff, search: "", page: 1 })}`}
            className={listStyles.tab}
            aria-current={filters.staff === tab.staff ? "page" : undefined}
          >
            {tab.label}
          </Link>
        ))}
      </nav>

      <div className={listStyles.filters}>
        <form role="search" onSubmit={onSearch} className={listStyles.search} key={filters.search}>
          <label className="field">
            Pretraga
            <input
              name="pretraga"
              type="search"
              defaultValue={filters.search}
              placeholder="Ime, email ili telefon"
              className="input"
            />
          </label>
          <button type="submit" className="button">
            Traži
          </button>
        </form>
        {filters.search && (
          <button type="button" className={listStyles.reset} onClick={() => update({ search: "" })}>
            Poništi pretragu
          </button>
        )}
      </div>

      {users.isPending ? (
        <ListSkeleton />
      ) : users.isError ? (
        users.error instanceof ApiError && users.error.status === 404 ? (
          <div className={listStyles.empty}>
            <p>Ova strana više ne postoji.</p>
            <button type="button" className="button" onClick={() => update({ page: 1 })}>
              Na prvu stranu
            </button>
          </div>
        ) : (
          <div className={listStyles.empty} role="alert">
            <p>Korisnici trenutno ne mogu da se učitaju.</p>
            <button type="button" className="button" onClick={() => void users.refetch()}>
              Pokušaj ponovo
            </button>
          </div>
        )
      ) : users.data.results.length === 0 ? (
        <div className={listStyles.empty}>
          <p>
            {filters.search
              ? `Nijedan od ${what} ne odgovara pretrazi „${filters.search}”.`
              : filters.staff
                ? "Još nema zaposlenih."
                : "Još nema registrovanih kupaca. Kupci koji naručuju bez naloga nisu ovde, već samo u porudžbinama."}
          </p>
          {filters.search && (
            <button type="button" className="button" onClick={() => update({ search: "" })}>
              Poništi pretragu
            </button>
          )}
        </div>
      ) : (
        <>
          <div className={users.isPlaceholderData ? listStyles.stale : undefined}>
            {filters.staff ? <StaffTable users={users.data.results} /> : <CustomersTable users={users.data.results} />}
          </div>
          {pages > 1 && (
            <nav aria-label="Strane" className={listStyles.pager}>
              <button
                type="button"
                className="button"
                disabled={filters.page <= 1}
                onClick={() => update({ page: filters.page - 1 })}
              >
                Prethodna
              </button>
              <span>
                Strana {filters.page} od {pages}
              </span>
              <button
                type="button"
                className="button"
                disabled={filters.page >= pages}
                onClick={() => update({ page: filters.page + 1 })}
              >
                Sledeća
              </button>
            </nav>
          )}
        </>
      )}

      {inviting && <InviteDialog onClose={() => setInviting(false)} onDone={invited} />}
    </>
  );
}

function StaffTable({ users }: { users: UserRow[] }) {
  const { state } = useStaff();
  const myId = state.status === "staff" ? state.staff.id : null;
  const open = useOpenUser();

  return (
    <table className={`${styles.table} ${styles.staffList}`}>
      <thead>
        <tr>
          <th scope="col">Ime</th>
          <th scope="col">Uloge</th>
          <th scope="col">Poslednja prijava</th>
          <th scope="col">Status</th>
        </tr>
      </thead>
      <tbody>
        {users.map((user) => (
          // The whole row opens the person for a mouse; the name is the real link, for the keyboard.
          <tr key={user.id} className={styles.row} onClick={() => open(user.id)}>
            <td>
              <NameCell user={user} isMe={user.id === myId} />
            </td>
            <td>
              {/* A staff account with no role can't open anything in the panel. */}
              {rolesText(user) ?? <span className={styles.muted}>Bez uloge</span>}
            </td>
            <td className={styles.date}>{lastLoginText(user.last_login)}</td>
            <td>
              <StatusBadge user={user} />
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

function CustomersTable({ users }: { users: UserRow[] }) {
  const open = useOpenUser();
  return (
    <table className={`${styles.table} ${styles.customerList}`}>
      <thead>
        <tr>
          <th scope="col">Ime</th>
          <th scope="col">Telefon</th>
          <th scope="col">Poslednja prijava</th>
          <th scope="col">Status</th>
        </tr>
      </thead>
      <tbody>
        {users.map((user) => (
          // The whole row opens the person for a mouse; the name is the real link, for the keyboard.
          <tr key={user.id} className={styles.row} onClick={() => open(user.id)}>
            <td>
              <NameCell user={user} isMe={false} />
            </td>
            <td className={styles.phone}>{user.phone || <span className={styles.muted}>Nije unet</span>}</td>
            <td className={styles.date}>{lastLoginText(user.last_login)}</td>
            <td>
              <StatusBadge user={user} />
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

function NameCell({ user, isMe }: { user: UserRow; isMe: boolean }) {
  const location = useLocation();
  return (
    <span className={styles.nameCell}>
      <span className={styles.name}>
        <Link
          to={user.id}
          state={{ listSearch: location.search }}
          onClick={(event) => event.stopPropagation()}
          className={styles.nameLink}
        >
          {fullName(user) || user.email}
        </Link>
        {isMe && <span className={styles.muted}> (Vi)</span>}
      </span>
      <span className={`${styles.muted} ${styles.email}`}>{user.email}</span>
      {/* A customer who never clicked the link from the registration email. */}
      {!user.is_staff && !user.email_verified_at && <span className={styles.note}>Email nije potvrđen</span>}
    </span>
  );
}

/** Opens a person's page. The list's filters go along, so "← Korisnici" returns to the same view. */
function useOpenUser() {
  const navigate = useNavigate();
  const listSearch = useLocation().search;
  return (id: string) => void navigate(id, { state: { listSearch } });
}

function StatusBadge({ user }: { user: UserRow }) {
  const status = userStatus(user);
  return <span className={`${styles.badge} ${styles[status]}`}>{STATUS_LABELS[status]}</span>;
}

function ListSkeleton() {
  return (
    <div aria-busy="true" aria-label="Učitavanje korisnika" className={styles.skeleton}>
      {Array.from({ length: 5 }, (_, index) => (
        <div key={index} className={styles.skeletonRow}>
          <span style={{ width: "12rem" }} />
          <span style={{ width: "7rem" }} />
          <span style={{ width: "9rem" }} />
          <span style={{ width: "4rem" }} />
        </div>
      ))}
    </div>
  );
}
