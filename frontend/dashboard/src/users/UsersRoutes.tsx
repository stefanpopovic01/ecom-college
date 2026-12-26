import { Route, Routes } from "react-router";

import { UsersPage } from "./UsersPage";

/** Everything under /korisnici. One person's page comes in step 6b-2. */
export function UsersRoutes() {
  return (
    <Routes>
      <Route index element={<UsersPage />} />
    </Routes>
  );
}
