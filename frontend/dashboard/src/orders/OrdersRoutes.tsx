import { Route, Routes } from "react-router";

import { OrderPage } from "./OrderPage";
import { OrdersPage } from "./OrdersPage";
import { PackingSlip } from "./PackingSlip";
import { PrintAllSlips } from "./PrintAllSlips";

/** Everything under /porudzbine. */
export function OrdersRoutes() {
  return (
    <Routes>
      <Route index element={<OrdersPage />} />
      {/* Before ":orderNumber" in meaning, not only in order: a fixed segment always wins. */}
      <Route path="stampa" element={<PrintAllSlips />} />
      <Route path=":orderNumber" element={<OrderPage />} />
      <Route path=":orderNumber/stampa" element={<PackingSlip />} />
    </Routes>
  );
}
