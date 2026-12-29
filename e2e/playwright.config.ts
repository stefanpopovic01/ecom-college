/**
 * Browser tests for the shop and the staff panel. `npm test` in this folder starts its own
 * Django, panel and shop, runs the tests in Chromium, and stops them again. How to run
 * them, and why they exist: README.md here.
 *
 * Everything runs on ports of its own (8002, 5175, 3001, 8003) with its own database
 * (ecom_college_e2e), so a test run never touches the development servers (8000, 5173, 3000) or
 * their data.
 */
import { readFileSync } from "node:fs";

import { defineConfig, devices } from "@playwright/test";

export const API = "http://localhost:8002";
export const PANEL = "http://localhost:5175";
export const SHOP = "http://localhost:3001";
export const FAKE_STRIPE = "http://localhost:8003";

const CI = Boolean(process.env.CI);

/**
 * The tests' database. CI sets DATABASE_URL to it. Locally it's the development database's
 * server and login from backend/.env, with the database name swapped for ecom_college_e2e.
 */
function databaseUrl() {
  if (CI) return process.env.DATABASE_URL!;
  const line = readFileSync("../backend/.env", "utf8")
    .split("\n")
    .find((row) => row.startsWith("DATABASE_URL="));
  if (!line) throw new Error("backend/.env has no DATABASE_URL.");
  return line
    .slice("DATABASE_URL=".length)
    .trim()
    .replace(/\/[^/]*$/, "/ecom_college_e2e");
}

// Django's settings for the run. Uploads and emails go nowhere: a fake Cloudinary account
// (the browser can't reach Cloudinary either, see fixtures.ts) and emails printed to the log.
const django = {
  DATABASE_URL: databaseUrl(),
  FRONTEND_URL: SHOP,
  DASHBOARD_URL: PANEL,
  FRONTEND_ORIGINS: `${SHOP},${PANEL}`,
  EMAIL_BACKEND: "console",
  CLOUDINARY_URL: "cloudinary://111111111111111:fake-secret-for-tests@e2e-fake-cloud",
  // Whatever backend/.env has, these tests never reach Stripe: fake-stripe.mjs answers instead.
  STRIPE_SECRET_KEY: "sk_test_e2e",
  STRIPE_API_BASE: FAKE_STRIPE,
  STRIPE_WEBHOOK_SECRET: "",
};
const python = process.env.PYTHON ?? "env/bin/python";

export default defineConfig({
  testDir: "tests",
  // The tests share one database and one login throttle, so they run one at a time.
  workers: 1,
  fullyParallel: false,
  retries: 0,
  forbidOnly: CI,
  reporter: CI ? [["list"], ["html", { open: "never" }]] : "list",
  use: {
    ...devices["Desktop Chrome"],
    locale: "sr-Latn-RS",
    timezoneId: "Europe/Belgrade",
    // What a failed test leaves behind, to see what went wrong: a screenshot and a trace
    // (every step, the page and the network), opened with `npx playwright show-trace`.
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
  },
  // Started one after another, in this order: the shop's build reads pages from the API.
  webServer: [
    {
      name: "Stripe",
      command: "node fake-stripe.mjs",
      url: FAKE_STRIPE,
      reuseExistingServer: false,
    },
    {
      name: "Django",
      cwd: "../backend",
      // createcachetable: the login and checkout throttles count in a database table.
      command: `${python} manage.py migrate --noinput && ${python} manage.py createcachetable && ${python} manage.py seed_e2e && exec ${python} manage.py runserver 8002 --noreload`,
      url: `${API}/api/categories/`,
      env: django,
      timeout: 120_000,
      reuseExistingServer: false,
    },
    {
      name: "Panel",
      cwd: "../frontend/dashboard",
      command:
        "npx vite build --outDir ../../e2e/.build/panel --emptyOutDir && exec npx vite preview --outDir ../../e2e/.build/panel --port 5175 --strictPort",
      url: PANEL,
      env: { VITE_API_URL: API, VITE_CLOUDINARY_CLOUD_NAME: "e2e-fake-cloud", VITE_GOOGLE_CLIENT_ID: "" },
      timeout: 120_000,
      reuseExistingServer: false,
    },
    {
      name: "Shop",
      cwd: "../frontend/storefront",
      command: "npx next build && exec npx next start --port 3001",
      url: SHOP,
      env: {
        NEXT_DIST_DIR: ".next-e2e",
        NEXT_TELEMETRY_DISABLED: "1",
        NEXT_PUBLIC_API_URL: API,
        NEXT_PUBLIC_CLOUDINARY_CLOUD_NAME: "e2e-fake-cloud",
        NEXT_PUBLIC_GOOGLE_CLIENT_ID: "",
        NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY: "pk_test_e2e",
        SITE_URL: SHOP,
      },
      timeout: 300_000,
      reuseExistingServer: false,
    },
  ],
});
