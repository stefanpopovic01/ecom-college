"use client";

import { useEffect, useRef } from "react";

import { shop } from "@/config/shop";

import styles from "./FooterWordmark.module.css";

/**
 * The shop's name across the bottom of every page. When it scrolls into view, it
 * flickers once and stays lit, like a sign when the power comes on.
 *
 * A client component only because "when it scrolls into view" needs the browser.
 * IntersectionObserver tells us when an element becomes visible without running code on
 * every scroll; we stop observing after the first time, so it plays once.
 */
export function FooterWordmark() {
  const ref = useRef<HTMLParagraphElement>(null);

  useEffect(() => {
    const element = ref.current;
    if (!element) return;

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          element.classList.add(styles.on);
          observer.disconnect();
        }
      },
      { threshold: 0.4 },
    );
    observer.observe(element);
    return () => observer.disconnect();
  }, []);

  // Decorative: the name is already in the header's logo link.
  return (
    <p ref={ref} className={styles.wordmark} aria-hidden="true">
      {shop.name.toLowerCase()}
    </p>
  );
}
