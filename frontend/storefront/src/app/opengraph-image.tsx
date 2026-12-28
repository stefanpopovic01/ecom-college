import { ImageResponse } from "next/og";

import { BOLT_PATH } from "@/components/bolt";
import { shop } from "@/config/shop";

// The picture a link to the shop shows when it's shared (Instagram, Viber, WhatsApp,
// Facebook), on every page that has no picture of its own: home, listings, search, the
// legal pages. A product's link shows its own photo (proizvod/[slug]/page.tsx).
// Generated once, at build time, in the shop's colours: near-black, the amber light, the bolt.
export const alt = `${shop.name}: ${shop.tagline}`;
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

export default function OpenGraphImage() {
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          padding: "0 96px",
          background:
            "radial-gradient(ellipse 60% 80% at 0% 0%, rgba(255,176,0,0.22), transparent 70%), radial-gradient(ellipse 50% 70% at 100% 100%, rgba(255,176,0,0.12), transparent 70%), #101214",
          color: "#ffffff",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
          <svg width="64" height="90" viewBox="0 0 20 28">
            <path d={BOLT_PATH} fill="#ffb000" stroke="#ffb000" strokeWidth="1.5" strokeLinejoin="round" />
          </svg>
          <div style={{ fontSize: 120, letterSpacing: -4, lineHeight: 1 }}>{shop.name.toLowerCase()}</div>
        </div>
        <div style={{ marginTop: 48, maxWidth: 900, fontSize: 44, lineHeight: 1.3, color: "rgba(255,255,255,0.82)" }}>
          {shop.tagline}
        </div>
      </div>
    ),
    size,
  );
}
