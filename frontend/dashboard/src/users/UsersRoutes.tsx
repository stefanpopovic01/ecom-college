import { Route, Routes } from "react-router";

import { UserPage } from "./UserPage";
import { UsersPage } from "./UsersPage";

/** Everything under /korisnici. */
export function UsersRoutes() {
  return (
    <Routes>
      <Route index element={<UsersPage />} />
      <Route path=":userId" element={<UserPage />} />
    </Routes>
  );
}
