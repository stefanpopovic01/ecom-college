"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";

import styles from "@/app/nalog/account.module.css";
import { FAVORITES_HREF } from "@/lib/account";
import { ALL_PRODUCTS_HREF } from "@/lib/catalog";

import { useAccount } from "./AccountProvider";
import { AccountSkeleton } from "./AccountSkeleton";
import { ChangePasswordForm } from "./ChangePasswordForm";
import { DeleteAccount } from "./DeleteAccount";
import { useFavorites } from "./FavoritesProvider";
import { OrderRows } from "./OrderRows";
import { ProfileForm } from "./ProfileForm";
import { useCustomerOrders } from "./useCustomerOrders";
import { defaultAddress, useSavedAddresses } from "./useSavedAddresses";
import { useRequireLogin } from "./useRequireLogin";
import { VerifyEmailNotice } from "./VerifyEmailNotice";

const RECENT = 3;

/** The account's front page: the latest orders, the customer's details, and logging out. */
export function AccountHome() {
  const [leaving, setLeaving] = useState(false);
  const [deleted, setDeleted] = useState(false);
  const [logoutFailed, setLogoutFailed] = useState(false);
  const user = useRequireLogin(!leaving);
  const { logOut, forgetLogin } = useAccount();
  const router = useRouter();
  const { orders, count, failed } = useCustomerOrders(user !== null);
  const { addresses } = useSavedAddresses(user !== null);
  const { ids: favorites } = useFavorites();
  const shipping = defaultAddress(addresses, "shipping");

  // Before the login check: once the account is gone, there's no user, on purpose.
  if (deleted) {
    return (
      <div className={styles.head}>
        <div>
          <h1 className={styles.title}>Nalog je obrisan</h1>
          <p className={styles.muted}>Vaši podaci su uklonjeni. Hvala što ste kupovali kod nas.</p>
          <Link href="/" className={`${styles.button} ${styles.more}`}>
            Na početnu
          </Link>
        </div>
      </div>
    );
  }

  if (!user) return <AccountSkeleton />;

  async function accountDeleted() {
    setLeaving(true); // the login guard stays quiet: this page says what happened instead
    setDeleted(true);
    forgetLogin(); // the API already cleared the cookies; this tells the header and the cart
  }

  async function leave() {
    if (leaving) return; // a second click while the first is on its way
    setLeaving(true);
    setLogoutFailed(false);
    if (await logOut()) {
      router.replace("/");
      return;
    }
    setLeaving(false); // still logged in: the page stays as it was, with the reason
    setLogoutFailed(true);
  }

  return (
    <>
      <div className={styles.head}>
        <div>
          <h1 className={styles.title}>Zdravo, {user.first_name}</h1>
          <p className={styles.muted}>{user.email}</p>
        </div>
        <button type="button" className={styles.logout} onClick={leave}>
          Odjavi se
        </button>
      </div>
      {logoutFailed && (
        <p className={styles.error} role="alert">
          Odjava nije uspela. Proverite vezu i pokušajte ponovo.
        </p>
      )}

      {!user.email_verified_at && <VerifyEmailNotice email={user.email} />}

      <div className={styles.columns}>
        <section className={styles.panel} aria-labelledby="orders-heading">
          <div className={styles.sectionHead}>
            <h2 id="orders-heading" className={styles.heading}>
              Poslednje porudžbine
            </h2>
            {count > RECENT && (
              <Link href="/nalog/porudzbine" className={styles.small}>
                Sve porudžbine ({count})
              </Link>
            )}
          </div>
          {failed ? (
            <p className={styles.error}>Porudžbine trenutno ne možemo da prikažemo. Osvežite stranicu.</p>
          ) : orders === null ? (
            <span className={`skeleton ${styles.skeletonBlock}`} aria-hidden="true" />
          ) : orders.length === 0 ? (
            <div className={styles.empty}>
              <p className={styles.muted}>Još nemate porudžbina.</p>
              <Link href={ALL_PRODUCTS_HREF} className={styles.button}>
                Pogledaj proizvode
              </Link>
            </div>
          ) : (
            <OrderRows orders={orders.slice(0, RECENT)} />
          )}
        </section>

        <section className={styles.panel} aria-labelledby="profile-heading">
          <h2 id="profile-heading" className={`${styles.heading} ${styles.sectionHead}`}>
            Lični podaci
          </h2>
          {/* key: a different customer gets a fresh form. Not keyed by updated_at: saving
              changes that, and rebuilding the form would drop its "Sačuvano." message. */}
          <ProfileForm key={user.id} user={user} />
        </section>

        <section className={styles.panel} aria-labelledby="addresses-heading">
          <div className={styles.sectionHead}>
            <h2 id="addresses-heading" className={styles.heading}>
              Adrese
            </h2>
            <Link href="/nalog/adrese" className={styles.small}>
              {addresses && addresses.length > 0 ? `Sve adrese (${addresses.length})` : "Dodaj adresu"}
            </Link>
          </div>
          {addresses === null ? null : shipping ? (
            <p className={styles.muted}>
              Dostava: {shipping.full_name}, {shipping.line1}, {shipping.postal_code} {shipping.city}
            </p>
          ) : (
            <p className={styles.muted}>Sačuvajte adresu, pa je pri poručivanju samo izaberete.</p>
          )}
        </section>

        <section className={styles.panel} aria-labelledby="favorites-heading">
          <div className={styles.sectionHead}>
            <h2 id="favorites-heading" className={styles.heading}>
              Omiljeno
            </h2>
            <Link href={FAVORITES_HREF} className={styles.small}>
              {favorites && favorites.size > 0 ? `Svi omiljeni (${favorites.size})` : "Otvori"}
            </Link>
          </div>
          <p className={styles.muted}>Proizvodi koje ste sačuvali klikom na srce.</p>
        </section>

        <section className={styles.panel} aria-labelledby="password-heading">
          <h2 id="password-heading" className={`${styles.heading} ${styles.sectionHead}`}>
            Lozinka
          </h2>
          <ChangePasswordForm user={user} />
        </section>

        <section className={styles.panel} aria-labelledby="delete-heading">
          <h2 id="delete-heading" className={`${styles.heading} ${styles.sectionHead}`}>
            Brisanje naloga
          </h2>
          <DeleteAccount user={user} onDeleted={accountDeleted} />
        </section>
      </div>
    </>
  );
}
