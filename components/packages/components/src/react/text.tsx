import type { ComponentPropsWithoutRef, ElementType, ReactNode } from "react";
import { cx } from "./utils.js";

/**
 * The system's type styles, all in Allo. `code` sets code in Allo with tabular, slashed figures:
 * the design system has no monospace face. `mono` is the name `code` had before design system
 * 0.3 and renders the same; prefer `code`.
 */
export type TextVariant = "reading" | "heading" | "title" | "small" | "label" | "code" | "mono";
export type TextTone = "ink" | "muted" | "accent";

const defaultElement: Record<TextVariant, ElementType> = {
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

/** The accent phrase, at title size only. */
export function Accent({ className, ...props }: ComponentPropsWithoutRef<"span">) {
  return <span {...props} className={cx("dsc-accent", className)} />;
}
