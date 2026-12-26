import { useMutation, useQuery, useQueryClient, type QueryClient } from "@tanstack/react-query";

import { api } from "../lib/api/client";
import { ApiError } from "../lib/api/query";
import type { components } from "../lib/api/schema";

export type ShippingMethod = components["schemas"]["StaffShippingMethod"];
export type Courier = components["schemas"]["Courier"];
export type NewMethod = components["schemas"]["StaffShippingMethodRequest"];
/** A PATCH: any of the editable fields. Partial because the generated type keeps courier
 * required (it has a default, and openapi-typescript treats a field with a default as always
 * present, even in a request). */
export type MethodChanges = Partial<NewMethod>;

/** Every method, switched-off ones included, in checkout's order (not paged: a shop has a few). */
export function useShippingMethods() {
  return useQuery({
    queryKey: ["shipping", "list"],
    queryFn: async () => {
      const { data, response } = await api.GET("/api/staff/shipping-methods/");
      if (!data) throw new ApiError(response.status);
      return data;
    },
  });
}

/** The couriers this deployment has. Only "manual" until one is integrated. */
export function useCouriers() {
  return useQuery({
    queryKey: ["shipping", "couriers"],
    queryFn: async () => {
      const { data, response } = await api.GET("/api/staff/shipping-methods/couriers/");
      if (!data) throw new ApiError(response.status);
      return data;
    },
    staleTime: Infinity, // set per deployment: it doesn't change while the panel is open
  });
}

function methodsChanged(queryClient: QueryClient) {
  return queryClient.invalidateQueries({ queryKey: ["shipping", "list"] });
}

export function useCreateShippingMethod() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (method: NewMethod) => {
      const { data, response, error } = await api.POST("/api/staff/shipping-methods/", {
        body: method,
      });
      if (!data) throw new ApiError(response.status, error);
      return data;
    },
    onSuccess: () => methodsChanged(queryClient),
  });
}

export function useUpdateShippingMethod() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async ({ id, changes }: { id: string; changes: MethodChanges }) => {
      const { data, response, error } = await api.PATCH("/api/staff/shipping-methods/{id}/", {
        params: { path: { id } },
        // The one cast left: see MethodChanges. The server takes a PATCH without courier.
        body: changes as components["schemas"]["PatchedStaffShippingMethodRequest"],
      });
      if (!data) throw new ApiError(response.status, error);
      return data;
    },
    onSuccess: () => methodsChanged(queryClient),
  });
}

/** Set the order of all methods. The answer is the whole list, so it replaces what the page has. */
export function useReorderShippingMethods() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (methodIds: string[]) => {
      const { data, response, error } = await api.POST("/api/staff/shipping-methods/reorder/", {
        body: { method_ids: methodIds },
      });
      if (!data) throw new ApiError(response.status, error);
      return data;
    },
    onSuccess: (methods) => queryClient.setQueryData(["shipping", "list"], methods),
    // Someone added one meanwhile (400): reload, so the next try sends the right list.
    onError: () => methodsChanged(queryClient),
  });
}
