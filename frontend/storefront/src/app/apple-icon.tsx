import { ImageResponse } from "next/og";

import { BOLT_PATH } from "@/components/bolt";

// The icon an iPhone or iPad uses when the shop is added to the home screen. Apple doesn't
// allow transparency there, so the logo's amber bolt sits on the shop's near-black. Generated once,
// at build time, from this code: no image file to keep in sync with the logo.
export const size = { width: 180, height: 180 };
export const contentType = "image/png";

export default function AppleIcon() {
  return new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex", alignItems: "center", justifyContent: "center", background: "#101214" }}>
        <svg width="84" height="118" viewBox="0 0 20 28">
          <path d={BOLT_PATH} fill="#ffb000" stroke="#ffb000" strokeWidth="1.5" strokeLinejoin="round" />
        </svg>
      </div>
    ),
    size,
  );
}
