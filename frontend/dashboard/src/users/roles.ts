import { formatDateTime } from "../lib/format";

import type { UserRow } from "./queries";

/**
 * The roles an administrator can give, with what each one may do. The names must match
 * ASSIGNABLE_STAFF_GROUPS (backend/core/settings.py) and the groups that setup_groups creates;
 * the descriptions follow setup_groups' permission lists.
 */
export const ROLES = [
  { name: "Administrator", description: "Sve, uključujući zaposlene, popuste i dostavu." },
  { name: "Katalog", description: "Proizvodi, cene, fotografije, kategorije i kolekcije. Zalihe samo vidi." },
  { name: "Magacin", description: "Zalihe, pakovanje i slanje porudžbina." },
  { name: "Podrška", description: "Porudžbine: potvrda, otkazivanje, izmena adrese. Odobrava recenzije. Kupce samo vidi." },
] as const;

export type UserStatus = "active" | "invited" | "deactivated";

export const STATUS_LABELS: Record<UserStatus, string> = {
  active: "Aktivan",
  invited: "Pozvan",
  deactivated: "Deaktiviran",
};

/**
 * "Pozvan": a staff member who hasn't accepted the invite yet, so has neither set a password
 * nor signed in with Google. Not "never logged in": logins weren't recorded before step 6b.
 */
export function userStatus(user: Pick<UserRow, "is_active" | "is_staff" | "has_password" | "has_google">) {
  if (!user.is_active) return "deactivated";
  if (user.is_staff && !user.has_password && !user.has_google) return "invited";
  return "active";
}

/** "Magacin, Podrška"; null for no role. A superuser needs none: they have every permission. */
export function rolesText(user: Pick<UserRow, "is_superuser" | "groups">) {
  if (user.is_superuser) return "Sve dozvole";
  return user.groups.length > 0 ? user.groups.join(", ") : null;
}

/** How someone signs in: "Lozinka", "Google nalog", both, or nothing yet (an invite not accepted). */
export function signInText(user: Pick<UserRow, "has_password" | "has_google">) {
  if (user.has_password && user.has_google) return "Lozinka i Google nalog";
  if (user.has_password) return "Lozinka";
  if (user.has_google) return "Google nalog";
  return "Još nijedan: pozivnica nije prihvaćena";
}

/** The person's roles split in two: the ones on the checkbox list, and old ones that aren't. */
export function splitRoles(groups: readonly string[]) {
  const known: readonly string[] = ROLES.map((role) => role.name);
  return {
    assignable: groups.filter((name) => known.includes(name)),
    other: groups.filter((name) => !known.includes(name)),
  };
}

export function fullName(user: Pick<UserRow, "first_name" | "last_name">) {
  return `${user.first_name} ${user.last_name}`.trim();
}

export function lastLoginText(lastLogin: string | null) {
  return lastLogin ? formatDateTime(lastLogin) : "Nikad";
}
