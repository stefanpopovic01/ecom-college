/** A path with address parameters: ("/kategorija/laptopovi", { sort: "cena-rastuce" }) gives
 *  "/kategorija/laptopovi?sort=cena-rastuce". No parameters: just the path, without a "?". */
export function withQuery(path: string, params: Record<string, string>): string {
  const query = new URLSearchParams(params).toString();
  return query ? `${path}?${query}` : path;
}
