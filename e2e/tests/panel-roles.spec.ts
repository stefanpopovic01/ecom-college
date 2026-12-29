/**
 * Each role sees the panel sections its permissions allow, and no others. The menu comes
 * from the permissions the API sends at login, so this also checks that login works and
 * that setup_groups gives each role what docs/decisions.md says.
 */
import { expect, panelAs, test } from "./fixtures";

const SECTIONS: Record<string, string[]> = {
  "e2e-admin@example.com": [
    "Početna",
    "Porudžbine",
    "Popusti",
    "Dostava",
    "Recenzije",
    "Proizvodi",
    "Zalihe",
    "Kategorije",
    "Kolekcije",
    "Korisnici",
  ],
  "e2e-katalog@example.com": ["Početna", "Proizvodi", "Zalihe", "Kategorije", "Kolekcije"],
  "e2e-magacin@example.com": ["Početna", "Porudžbine", "Proizvodi", "Zalihe", "Kategorije"],
  "e2e-podrska@example.com": ["Početna", "Porudžbine", "Dostava", "Recenzije", "Proizvodi", "Zalihe", "Korisnici"],
};

for (const [email, sections] of Object.entries(SECTIONS)) {
  test(`${email} sees only their sections`, async ({ browser }) => {
    const page = await panelAs(browser, email);
    const menu = page.getByRole("navigation", { name: "Glavni meni" });

    await expect(menu.getByRole("link")).toHaveText(sections);
    await page.context().close();
  });
}
