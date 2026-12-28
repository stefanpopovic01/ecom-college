import { shop } from "@/config/shop";

import { readAttributes, type Variant } from "./catalog";

/** One value of an option ("Plava"), and what choosing it leads to. */
export type OptionValue = {
  value: string;
  selected: boolean;
  soldOut: boolean; // no variant with this value can be bought
  switchesOthers: boolean; // choosing it also changes another option
  target: Variant; // the variant to show when this value is chosen
};

/** One option ("Boja") with all its values. */
export type OptionRow = { name: string; values: OptionValue[] };

/**
 * A product's options as rows to choose from: colors in one, storage sizes in another.
 *
 * Null when the variants' options can't be split into rows without losing a variant: one
 * has different options than the others, or two have exactly the same. The page then
 * lists the variants one by one.
 */
export function optionRows(variants: Variant[], current: Variant): OptionRow[] | null {
  const names = optionNames(variants);
  if (!names) return null;

  return names.map((name) => {
    // A Set keeps each value once, in the order the shop added the variants.
    const values = [...new Set(variants.map((variant) => optionValue(variant, name)))];

    return {
      name,
      values: values.map((value) => {
        const target = closestVariant(variants, current, names, name, value);
        return {
          value,
          selected: value === optionValue(current, name),
          soldOut: !target.in_stock,
          switchesOthers: names.some(
            (other) => other !== name && optionValue(target, other) !== optionValue(current, other),
          ),
          target,
        };
      }),
    };
  });
}

/**
 * The variant to show when `value` is chosen for the option `name`: one in stock if there
 * is any, and among those the one that keeps the other choices.
 *
 * If it can't keep them all, the upper rows count more. So choosing from the top row down
 * always ends at the wanted variant, as long as it's in stock.
 */
function closestVariant(variants: Variant[], current: Variant, names: string[], name: string, value: string): Variant {
  let candidates = variants.filter((variant) => optionValue(variant, name) === value);

  const inStock = candidates.filter((variant) => variant.in_stock);
  if (inStock.length > 0) candidates = inStock;

  for (const other of names) {
    if (other === name) continue;
    const same = candidates.filter((variant) => optionValue(variant, other) === optionValue(current, other));
    if (same.length > 0) candidates = same;
  }
  return candidates[0];
}

/** The option names all the variants share, in the shop's order, or null (see optionRows). */
function optionNames(variants: Variant[]): string[] | null {
  const names = readAttributes(variants[0]?.attributes)
    .map(([name]) => name)
    .sort((a, b) => position(a) - position(b));
  if (names.length === 0) return null;

  const sameNames = variants.every((variant) => {
    const own = readAttributes(variant.attributes).map(([name]) => name);
    return own.length === names.length && names.every((name) => own.includes(name));
  });
  const combinations = new Set(
    variants.map((variant) => JSON.stringify(names.map((name) => optionValue(variant, name)))),
  );
  return sameNames && combinations.size === variants.length ? names : null;
}

/** An option's place in shop.ts; the ones not listed there come last. */
function position(name: string): number {
  const index = shop.optionOrder.indexOf(name);
  return index === -1 ? shop.optionOrder.length : index;
}

function optionValue(variant: Variant, name: string): string {
  return readAttributes(variant.attributes).find(([own]) => own === name)?.[1] ?? "";
}
