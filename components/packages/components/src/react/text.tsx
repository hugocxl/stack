import type { ComponentPropsWithoutRef, ElementType, ReactNode } from "react";
import { cx } from "./utils.js";

/**
 * The system's type styles, in one weight. Serif speaks: display, title, lead (muted, with ink
 * emphasis) and heading. Sans explains: reading (1rem/1.6) and small (0.875rem/1.43). Mono labels:
 * eyebrow (0.75rem muted, "01 · Listen") and code. label is the 0.75rem muted sans label. `mono`
 * is an older name for `code` and renders the same.
 */
export type TextVariant = "display" | "title" | "lead" | "heading" | "reading" | "small" | "label" | "eyebrow" | "code" | "mono";
export type TextTone = "ink" | "muted" | "accent";

const defaultElement: Record<TextVariant, ElementType> = {
  display: "h1",
  lead: "p",
  eyebrow: "p",
  reading: "p",
  heading: "h3",
  title: "h1",
  small: "p",
  label: "span",
  code: "code",
  mono: "code",
};

export type TextProps = Omit<ComponentPropsWithoutRef<"p">, "color"> & {
  variant?: TextVariant;
  tone?: TextTone;
  /** The element to render. Defaults to the one that suits the variant. */
  as?: ElementType;
  children?: ReactNode;
};

/** Copy in one of the system's type styles. */
export function Text({ variant = "reading", tone, as, className, ...props }: TextProps) {
  const Element = as ?? defaultElement[variant];
  return <Element {...props} className={cx("dsc-text", className)} data-variant={variant} data-tone={tone} />;
}

/** A muted supporting sentence after the main one, inside the same paragraph. */
export function Muted({ className, ...props }: ComponentPropsWithoutRef<"span">) {
  return <span {...props} className={cx("dsc-muted", className)} />;
}

/** The signal phrase: the yellow at small sizes; inside a title or headline it turns muted. */
export function Accent({ className, ...props }: ComponentPropsWithoutRef<"span">) {
  return <span {...props} className={cx("dsc-accent", className)} />;
}
