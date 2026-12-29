import { QueryClientProvider } from "@tanstack/react-query";
import type { ReactNode } from "react";
import { BrowserRouter, Route, Routes } from "react-router";

import { RequirePermission } from "./auth/RequirePermission";
import { RequireStaff } from "./auth/RequireStaff";
import { StaffProvider } from "./auth/StaffProvider";
import { SECTIONS } from "./layout/menu";
import { queryClient } from "./lib/api/query";
import { PanelLayout } from "./layout/PanelLayout";
import { HomePage } from "./home/HomePage";
import { ForgotPasswordPage } from "./pages/ForgotPasswordPage";
import { LoginPage } from "./pages/LoginPage";
import { NewPasswordPage } from "./pages/NewPasswordPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import { PlaceholderPage } from "./pages/PlaceholderPage";
import { OrdersRoutes } from "./orders/OrdersRoutes";
import { ProductsRoutes } from "./products/ProductsRoutes";
import { StockPage } from "./stock/StockPage";
import { CategoriesPage } from "./categories/CategoriesPage";
import { CollectionsRoutes } from "./collections/CollectionsRoutes";
import { DiscountsRoutes } from "./discounts/DiscountsRoutes";
import { UsersRoutes } from "./users/UsersRoutes";
import { ReviewsPage } from "./reviews/ReviewsPage";
import { ShippingPage } from "./shipping/ShippingPage";
import { FORGOT_PASSWORD_PATH, LOGIN_PATH, NEW_PASSWORD_PATH } from "./paths";

// The sections built so far; the others show a placeholder until their step.
const BUILT: Record<string, ReactNode> = {
  "/porudzbine": <OrdersRoutes />,
  "/proizvodi": <ProductsRoutes />,
  "/zalihe": <StockPage />,
  "/kategorije": <CategoriesPage />,
  "/kolekcije": <CollectionsRoutes />,
  "/popusti": <DiscountsRoutes />,
  "/dostava": <ShippingPage />,
  "/recenzije": <ReviewsPage />,
  "/korisnici": <UsersRoutes />,
};

export default function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <StaffProvider>
        {/* Without transitions the address updates at once. The order filters read their
            values from the address, and a delayed update would make a checkbox or a date
            jump back for a moment (React restores a controlled input until it changes). */}
        <BrowserRouter useTransitions={false}>
        <Routes>
          <Route path={LOGIN_PATH} element={<LoginPage />} />
          {/* Outside RequireStaff: whoever opens these isn't logged in yet. */}
          <Route path={NEW_PASSWORD_PATH} element={<NewPasswordPage />} />
          <Route path={FORGOT_PASSWORD_PATH} element={<ForgotPasswordPage />} />
          {/* Everything else is for staff only, the 404 page included: an outsider
              shouldn't learn which panel addresses exist. */}
          <Route element={<RequireStaff />}>
            <Route element={<PanelLayout />}>
              <Route index element={<HomePage />} />
              {/* Each section behind its permission, from the same list as the menu.
                  */}
              {SECTIONS.map((section) => (
                <Route key={section.path} element={<RequirePermission permission={section.permission} />}>
                  <Route
                    path={`${section.path}/*`}
                    element={BUILT[section.path] ?? <PlaceholderPage title={section.label} />}
                  />
                </Route>
              ))}
              <Route path="*" element={<NotFoundPage />} />
            </Route>
          </Route>
        </Routes>
        </BrowserRouter>
      </StaffProvider>
    </QueryClientProvider>
  );
}
