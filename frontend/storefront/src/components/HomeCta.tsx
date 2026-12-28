import Image from "next/image";
import Link from "next/link";

import { shop } from "@/config/shop";

import styles from "./HomeCta.module.css";
import { Reveal } from "./Reveal";

/**
 * The home page's closing invitation: a full-width dark photo, a short line and one button.
 * It sits right above the black footer and the photo fades into the same black, so the two
 * read as one dark ending.
 */
export function HomeCta() {
  const { image, imagePosition, title, text, button } = shop.cta;

  return (
    <section className={styles.section} aria-labelledby="home-cta">
      {/* alt="": the photo is mood; everything it has to say is in the text. */}
      <div className={styles.photo}>
        <Image src={image} alt="" fill sizes="(max-width: 48rem) 220vw, 100vw" style={{ objectPosition: imagePosition }} />
      </div>

      {/* Only the text rises: the photo stays, so no gap opens above the footer. */}
      <Reveal className={`page-width ${styles.content}`}>
        <h2 id="home-cta" className={styles.title}>
          {title}
        </h2>
        <p className={styles.text}>{text}</p>
        <Link href={button.href} className={styles.button}>
          {button.label}
        </Link>
      </Reveal>
    </section>
  );
}
