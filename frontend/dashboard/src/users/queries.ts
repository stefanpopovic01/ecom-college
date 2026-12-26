import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { api } from "../lib/api/client";
import { ApiError } from "../lib/api/query";
import type { components } from "../lib/api/schema";

export type UserRow = components["schemas"]["StaffUserList"];
export type Invite = components["schemas"]["InviteStaffRequest"];
export type UserDetail = components["schemas"]["StaffUserDetail"];
export type UserChanges = components["schemas"]["PatchedStaffUserDetailRequest"];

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

export function useUser(id: string) {
  return useQuery({
    queryKey: ["users", "detail", id],
    queryFn: async () => {
      const { data, response } = await api.GET("/api/staff/users/{id}/", { params: { path: { id } } });
      if (!data) throw new ApiError(response.status);
      return data;
    },
  });
}

/** Every action here answers with the saved user: the page shows it without asking again. */
function useUserMutation<Input>(id: string, request: (input: Input) => Promise<UserDetail>) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: request,
    onSuccess: (user) => {
      queryClient.setQueryData(["users", "detail", id], user);
      void queryClient.invalidateQueries({ queryKey: ["users", "list"] });
    },
  });
}

/** Name and phone. */
export function useUpdateUser(id: string) {
  return useUserMutation(id, async (changes: UserChanges) => {
    const { data, response, error } = await api.PATCH("/api/staff/users/{id}/", {
      params: { path: { id } },
      body: changes,
    });
    if (!data) throw new ApiError(response.status, error);
    return data;
  });
}

/** Replaces the roles. The server signs the person out, so their panel reloads with the new ones. */
export function useSetRoles(id: string) {
  return useUserMutation(id, async (groups: string[]) => {
    const { data, response, error } = await api.POST("/api/staff/users/{id}/set-groups/", {
      params: { path: { id } },
      body: { groups },
    });
    if (!data) throw new ApiError(response.status, error);
    return data;
  });
}

/** true: activate. false: deactivate, which also signs them out everywhere. */
export function useSetActive(id: string) {
  return useUserMutation(id, async (active: boolean) => {
    const path = active ? "/api/staff/users/{id}/activate/" : "/api/staff/users/{id}/deactivate/";
    const { data, response, error } = await api.POST(path, { params: { path: { id } } });
    if (!data) throw new ApiError(response.status, error);
    return data;
  });
}

/** The emails: a link to set a new password, or the customer's confirmation link again. */
export function useSendEmail(id: string) {
  return useMutation({
    mutationFn: async (which: "password" | "verification") => {
      const path =
        which === "password"
          ? "/api/staff/users/{id}/send-password-reset/"
          : "/api/staff/users/{id}/resend-verification/";
      const { data, response, error } = await api.POST(path, { params: { path: { id } } });
      if (!data) throw new ApiError(response.status, error);
      return data;
    },
  });
}
