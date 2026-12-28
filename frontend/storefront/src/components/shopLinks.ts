import { legalHref } from "@/config/legal";
import { SALE_HREF } from "@/lib/catalog";

/** The links beside the categories: in the header's second row and in the mobile menu. */
export const SHOP_LINKS = [
  { label: "Na akciji", href: SALE_HREF },
  { label: "Dostava i plaćanje", href: legalHref("dostava-i-placanje") },
];
