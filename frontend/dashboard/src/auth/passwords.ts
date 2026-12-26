/**
 * The emailed password links (an invite or a reset): reading them, and saying in Serbian
 * what the API didn't like about a new password.
 */

export type LinkToken = { uid: string; token: string };

/**
 * uid and token from the address: /nova-lozinka#uid=…&token=…. They come after #, which the
 * browser never sends to a server, so they stay out of server logs. Taken out of the address
 * bar at once: they open the account, so they shouldn't stay in the history or a screenshot.
 * The same as the shop's takeLinkToken.
 */
export function takeLinkToken(): LinkToken | null {
  const params = new URLSearchParams(window.location.hash.slice(1));
  const uid = params.get("uid");
  const token = params.get("token");
  if (!uid || !token) return null;
  window.history.replaceState(window.history.state, "", window.location.pathname);
  return { uid, token };
}

/** Django's password rules (AUTH_PASSWORD_VALIDATORS), matched on its English wording. */
const RULES: [string, string][] = [
  ["too short", "Lozinka mora imati najmanje 8 znakova."],
  ["too common", "Ova lozinka je previše česta. Izaberite manje predvidivu."],
  ["entirely numeric", "Lozinka ne sme biti samo od brojeva."],
  ["too similar", "Lozinka previše liči na Vaše ime ili email."],
];

/**
 * The confirm endpoint answers 400 with one list of messages for both problems: a link that
 * no longer works, or a password the rules refuse (PasswordResetConfirmSerializer).
 * "link" means the first; otherwise the list of what to change in the password.
 */
export function readRefusal(body: unknown): "link" | string[] {
  const text = JSON.stringify(body ?? "");
  if (text.includes("reset link")) return "link";
  const found = RULES.filter(([english]) => text.includes(english)).map(([, serbian]) => serbian);
  return found.length > 0 ? found : ["Izaberite jaču lozinku."];
}
