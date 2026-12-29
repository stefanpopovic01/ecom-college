import type { Category } from "../products/categories";

/**
 * Each category's subcategories, by parent id; the top level is under null. The API
 * already sends them in order (sort_order, name), and each level keeps that order.
 */
export function childrenByParent(categories: Category[]) {
  const ids = new Set(categories.map((category) => category.id));
  const levels = new Map<string | null, Category[]>();
  for (const category of categories) {
    // A parent that isn't in the list shouldn't happen; if it does, the category shows at the top level.
    const parent = category.parent && ids.has(category.parent) ? category.parent : null;
    levels.set(parent, [...(levels.get(parent) ?? []), category]);
  }
  return levels;
}

/** How many products are in the categories under this one, at any depth. */
export function productsBelow(levels: Map<string | null, Category[]>, id: string): number {
  return (levels.get(id) ?? []).reduce(
    (sum, child) => sum + child.product_count + productsBelow(levels, child.id),
    0,
  );
}

/** The category and everything under it: none of them can become its parent. */
export function selfAndDescendants(categories: Category[], id: string) {
  const ids = new Set([id]);
  // Keep going until a pass adds nothing new: that covers any depth.
  let added = true;
  while (added) {
    added = false;
    for (const category of categories) {
      if (category.parent && ids.has(category.parent) && !ids.has(category.id)) {
        ids.add(category.id);
        added = true;
      }
    }
  }
  return ids;
}

/** A number that puts a category last at its level (new ones, and ones moved to another parent). */
export function lastSortOrder(categories: Category[], parent: string | null) {
  const siblings = categories.filter((category) => (category.parent ?? null) === parent);
  return siblings.length === 0 ? 0 : Math.max(...siblings.map((category) => category.sort_order ?? 0)) + 1;
}
