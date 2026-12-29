import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { api } from "../lib/api/client";
import { ApiError } from "../lib/api/query";
import type { components } from "../lib/api/schema";

export type Review = components["schemas"]["StaffReview"];
export type ReviewStatus = Review["status"];
export type ReviewFilters = { status: ReviewStatus; search: string; page: number };

export function useReviews(filters: ReviewFilters) {
  return useQuery({
    queryKey: ["reviews", "list", filters],
    queryFn: async () => {
      const { data, response } = await api.GET("/api/staff/reviews/", {
        params: { query: { status: filters.status, search: filters.search || undefined, page: filters.page } },
      });
      if (!data) throw new ApiError(response.status);
      return data;
    },
    placeholderData: keepPreviousData,
  });
}

/** How many are waiting, approved and rejected: the tabs, and "Na redu" on the home page. */
export function useReviewSummary(enabled = true) {
  return useQuery({
    queryKey: ["reviews", "summary"],
    queryFn: async () => {
      const { data, response } = await api.GET("/api/staff/reviews/summary/");
      if (!data) throw new ApiError(response.status);
      return data;
    },
    enabled,
    refetchInterval: 60_000, // like the orders: new ones arrive while staff work
  });
}

const DECISION_PATHS = {
  approve: "/api/staff/reviews/{id}/approve/",
  reject: "/api/staff/reviews/{id}/reject/",
} as const;

export type Decision = keyof typeof DECISION_PATHS;

export function useDecideReview() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async ({ review, decision }: { review: Review; decision: Decision }) => {
      const { data, response, error } = await api.POST(DECISION_PATHS[decision], {
        params: { path: { id: review.id } },
        // Which text was on screen: if the customer changed it since, the API refuses (409).
        body: { submitted_at: review.submitted_at },
      });
      if (!data) throw new ApiError(response.status, error);
      return data;
    },
    // After a refusal too: the list then shows the new text. Returned, so the buttons stay
    // off until the list is fresh.
    onSettled: () => queryClient.invalidateQueries({ queryKey: ["reviews"] }),
  });
}
