import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { api } from "../lib/api/client";
import { ApiError } from "../lib/api/query";
import type { components } from "../lib/api/schema";

export type UserRow = components["schemas"]["StaffUserList"];
export type Invite = components["schemas"]["InviteStaff"];

/** What the list shows: the tab (staff or customers), the search box and the page. */
export type UserFilters = { staff: boolean; search: string; page: number };

export function useUsers(filters: UserFilters) {
  return useQuery({
    queryKey: ["users", "list", filters],
    queryFn: async () => {
      const { data, response } = await api.GET("/api/staff/users/", {
        params: {
          query: {
            is_staff: filters.staff,
            search: filters.search || undefined,
            page: filters.page,
          },
        },
      });
      if (!data) throw new ApiError(response.status);
      return data;
    },
    placeholderData: keepPreviousData,
  });
}

/** Creates the staff account and emails the invite (the link to set a password). */
export function useInviteStaff() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (invite: Invite) => {
      const { data, response, error } = await api.POST("/api/staff/users/invite-staff/", { body: invite });
      if (!data) throw new ApiError(response.status, error);
      return data;
    },
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ["users", "list"] }),
  });
}
