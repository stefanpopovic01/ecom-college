// Product photos live on Cloudinary; the API gives only their id ("products/laptop").
// A URL says how to deliver it: here a small square, in the best format the browser
// supports (f_auto), whole on a white square (c_pad: never cropped, as in the shop), at the lowest quality that still looks the same (q_auto).
const cloudName = import.meta.env.VITE_CLOUDINARY_CLOUD_NAME;

/** A square thumbnail URL, or null if there's no photo or the cloud name isn't set. */
export function thumbnailUrl(publicId: string | undefined, size: number) {
  if (!publicId || !cloudName) return null;
  // Twice the size, for sharp photos on high-density screens.
  return `https://res.cloudinary.com/${cloudName}/image/upload/c_pad,b_white,w_${size * 2},h_${size * 2},f_auto,q_auto/${publicId}`;
}
