"use client";

import Image from "next/image";
import Link from "next/link";
import { useEffect, useState } from "react";

import styles from "./HomeHero.module.css";

type Button = { label: string; href: string };

type Slide = {
  lead: string;
  title: string;
  text: string;
  image: string; // a Cloudinary public_id
  zoom: number;
  primary: Button;
};

const SECONDS_PER_SLIDE = 6;

/**
 * The banner's slides. They lie on top of each other and only the current one shows, so
 * the banner keeps its height when they change.
 *
 * They change by themselves, but never under someone who is reading or clicking: a mouse
 * over the banner or keyboard focus inside it holds the slide, picking a slide stops them,
 * and so does the pause button (required for content that moves by itself: WCAG 2.2.2).
 * Visitors who asked for reduced motion change slides only with the dots.
 */
export function HeroSlider({ slides, allProducts }: { slides: readonly Slide[]; allProducts: Button }) {
  const [current, setCurrent] = useState(0);
  const [stopped, setStopped] = useState(false); // by the visitor, until they start it again
  const [held, setHeld] = useState(false); // only while the mouse or focus is on the banner

  useEffect(() => {
    if (stopped || held) return;
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    const timer = setTimeout(() => setCurrent((current + 1) % slides.length), SECONDS_PER_SLIDE * 1000);
    return () => clearTimeout(timer);
  }, [current, stopped, held, slides.length]);

  return (
    <div
      className={styles.slider}
      // Mouse only: a tap also "enters", but never leaves, which would hold the slide for good.
      onPointerEnter={(event) => event.pointerType === "mouse" && setHeld(true)}
      onPointerLeave={() => setHeld(false)}
      onFocus={() => setHeld(true)}
      onBlur={() => setHeld(false)}
    >
      {slides.map((slide, index) => (
        // inert: the links of a hidden slide can't be clicked, focused or read aloud.
        <div key={slide.title} className={styles.slide} data-current={index === current || undefined} inert={index !== current}>
          <div className={styles.content}>
            <h2 className={styles.title}>
              <span className={styles.lead}>{slide.lead}</span> {slide.title}
            </h2>
            <p className={styles.text}>{slide.text}</p>
            <div className={styles.actions}>
              <Link href={slide.primary.href} className={`${styles.button} ${styles.primary}`}>
                {slide.primary.label}
              </Link>
              <Link href={allProducts.href} className={`${styles.button} ${styles.secondary}`}>
                {allProducts.label}
              </Link>
            </div>
          </div>

          <div className={styles.photo}>
            <Image
              src={slide.image}
              alt="" // the title beside it already names the product
              fill
              sizes="(max-width: 48rem) 90vw, 45vw"
              style={{ scale: slide.zoom }}
              // The first photo is the largest thing on screen: fetch it before anything else.
              preload={index === 0}
              fetchPriority={index === 0 ? "high" : undefined}
            />
          </div>
        </div>
      ))}

      <div className={styles.controls}>
        {slides.map((slide, index) => (
          <button
            key={slide.title}
            type="button"
            className={styles.dot}
            aria-current={index === current}
            onClick={() => {
              setCurrent(index);
              setStopped(true);
            }}
          >
            <span className="visually-hidden">Prikaži: {slide.title}</span>
          </button>
        ))}

        <button type="button" className={styles.toggle} onClick={() => setStopped(!stopped)}>
          <span className="visually-hidden">{stopped ? "Pokreni smenjivanje" : "Zaustavi smenjivanje"}</span>
          <svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">
            <path d={stopped ? "M5 3l8 5-8 5z" : "M4.5 3h2.5v10H4.5zM9 3h2.5v10H9z"} fill="currentColor" />
          </svg>
        </button>
      </div>
    </div>
  );
}
