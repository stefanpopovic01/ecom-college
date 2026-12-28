import Image from "next/image";

import { shop } from "@/config/shop";

import styles from "./HomeAbout.module.css";
import { Reveal } from "./Reveal";

/**
 * "O nama": one compact banner with the shop's short story on the left and a photo of the
 * devices on the right. The photo's left side is empty and fades into the banner, so the
 * two read as one picture. Photo and text are in shop.ts.
 */
export function HomeAbout() {
  const { image, imageAlt, title, text } = shop.about;

  return (
    <Reveal>
      <section className={`page-width ${styles.section}`} aria-labelledby="home-about">
        <div className={styles.banner}>
          <div className={styles.photo}>
            <Image src={image} alt={imageAlt} fill sizes="(max-width: 72rem) 100vw, 56rem" />
          </div>

          <div className={styles.story}>
            <h2 id="home-about" className={styles.title}>
              {title}
            </h2>
            <div className={styles.text}>
              {text.map((paragraph) => (
                <p key={paragraph}>{paragraph}</p>
              ))}
            </div>
            <p className={styles.contact}>
              Pišite nam na <a href={`mailto:${shop.contact.email}`}>{shop.contact.email}</a>
            </p>
          </div>
        </div>
      </section>
    </Reveal>
  );
}
