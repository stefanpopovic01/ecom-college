import { useEffect, useRef, useState } from "react";
import { NavLink, Outlet } from "react-router";

import { useCan, useStaff } from "../auth/staff";
import { PANEL_NAME } from "../lib/brand";
import { HOME_PATH } from "../paths";

import { MENU } from "./menu";
import styles from "./PanelLayout.module.css";

/**
 * The frame around every page for logged-in staff: the sidebar with the menu and who is
 * logged in, and the page itself. On a phone the sidebar becomes a drawer behind ☰.
 */
export function PanelLayout() {
  const { state, logOut } = useStaff();
  const can = useCan();
  const [menuOpen, setMenuOpen] = useState(false);
  const [logoutFailed, setLogoutFailed] = useState(false);
  const menuButton = useRef<HTMLButtonElement>(null);
  const closeButton = useRef<HTMLButtonElement>(null);

  // An opened drawer takes the keyboard focus; Esc closes it and puts focus back on ☰.
  useEffect(() => {
    if (!menuOpen) return;
    closeButton.current?.focus();
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        setMenuOpen(false);
        menuButton.current?.focus();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [menuOpen]);

  if (state.status !== "staff") return null; // RequireStaff lets only staff in
  const { staff } = state;
  const name = [staff.first_name, staff.last_name].filter(Boolean).join(" ") || staff.email;
  const role = staff.is_superuser ? "Sve dozvole" : staff.groups.join(", ") || "Bez grupe";

  // Only the sections this person may open; a group left empty isn't shown at all.
  const groups = MENU.map((group) => ({ ...group, sections: group.sections.filter((s) => can(s.permission)) })).filter(
    (group) => group.sections.length > 0,
  );

  const closeMenu = () => setMenuOpen(false);
  const linkClass = ({ isActive }: { isActive: boolean }) => (isActive ? `${styles.link} ${styles.active}` : styles.link);

  return (
    <div className={styles.shell}>
      <a href="#sadrzaj" className={styles.skip}>
        Preskoči na sadržaj
      </a>

      <header className={styles.topbar}>
        <button
          ref={menuButton}
          type="button"
          className={styles.menuButton}
          aria-expanded={menuOpen}
          aria-controls="meni"
          onClick={() => setMenuOpen(true)}
        >
          <span aria-hidden="true">☰</span> Meni
        </button>
        <span className={styles.brand}>{PANEL_NAME}</span>
      </header>

      <aside id="meni" className={styles.sidebar} data-open={menuOpen}>
        <div className={styles.sidebarTop}>
          <span className={styles.brand}>{PANEL_NAME}</span>
          <button ref={closeButton} type="button" className={styles.closeButton} onClick={closeMenu} aria-label="Zatvori meni">
            ✕
          </button>
        </div>

        <nav aria-label="Glavni meni" className={styles.nav}>
          <NavLink to={HOME_PATH} end className={linkClass} onClick={closeMenu}>
            Početna
          </NavLink>
          {groups.map((group) => (
            <div key={group.label} className={styles.group}>
              <p className={styles.groupLabel}>{group.label}</p>
              {group.sections.map((section) => (
                <NavLink key={section.path} to={section.path} className={linkClass} onClick={closeMenu}>
                  {section.label}
                </NavLink>
              ))}
            </div>
          ))}
        </nav>

        <div className={styles.account}>
          <p className={styles.name}>{name}</p>
          <p className={styles.role}>{role}</p>
          <button
            type="button"
            className={styles.logOut}
            onClick={() => void logOut().then((ended) => ended || setLogoutFailed(true))}
          >
            Odjavi se
          </button>
          {logoutFailed && (
            // The sidebar scrolls, and on a short window this line would be below its edge.
            <p
              className={styles.logOutError}
              role="alert"
              ref={(line) => line?.scrollIntoView({ block: "nearest" })}
            >
              Odjava nije uspela. Proverite vezu i pokušajte ponovo.
            </p>
          )}
        </div>
      </aside>

      {menuOpen && <div className={styles.backdrop} onClick={closeMenu} aria-hidden="true" />}

      <main id="sadrzaj" className={styles.main} tabIndex={-1}>
        <div className={styles.content}>
          <Outlet />
        </div>
      </main>
    </div>
  );
}
