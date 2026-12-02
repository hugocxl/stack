import { cloneElement, createElement, isValidElement, useCallback, useEffect, useRef, useState, type ReactElement, type ReactNode } from "react";

/** Join class names, skipping empty ones. */
export function cx(...names: Array<string | false | null | undefined>): string {
  return names.filter(Boolean).join(" ");
}

/** An icon from @hugocxl/icons/react, such as `<ArrowRightIcon />`. */
export type IconElement = ReactElement<{ className?: string }>;

/** Give an icon element the shared icon class, so the component sizes and colors it. */
export function renderIcon(icon: ReactNode): ReactNode {
  if (!isValidElement<{ className?: string }>(icon)) return icon;
  return cloneElement(icon, { className: cx("dsc-icon", icon.props.className) });
}

/** Boolean data attributes: present when true, absent otherwise. */
export const flag = (value: unknown): "" | undefined => (value ? "" : undefined);

/** The "go" arrow: text after the words, hidden from assistive technology. */
export const arrow = (): ReactElement => createElement("span", { className: "dsc-arrow", "aria-hidden": true }, "→");

export type CopyState = "idle" | "copied" | "failed";

/** Copies text to the clipboard and reports "copied" or "failed" for a moment. */
export function useCopy(text: string, reset = 1600): [CopyState, () => Promise<void>] {
  const [state, setState] = useState<CopyState>("idle");
  const timer = useRef<ReturnType<typeof setTimeout>>(undefined);
  useEffect(() => () => clearTimeout(timer.current), []);
  const copy = useCallback(async () => {
    try {
      await navigator.clipboard.writeText(text);
      setState("copied");
    } catch {
      setState("failed");
    }
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setState("idle"), reset);
  }, [text, reset]);
  return [state, copy];
}
