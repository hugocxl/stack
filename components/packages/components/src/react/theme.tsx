import { useCallback, useSyncExternalStore } from "react";
import { ContrastIcon } from "@hugocxl/icons/react/contrast";
import { IconButton, type IconButtonProps } from "./actions.js";

/** dark is Night, the default; light is Paper, its exact inverse. */
export type Appearance = "light" | "dark";
const STORAGE_KEY = "ds-theme";

/**
 * A script for the document head that applies the stored appearance before the first paint.
 * Night is the default: only a stored choice of "light" turns the page to Paper; the system
 * appearance never switches it. It shares the "ds-theme" key with the design system's theme.js.
 */
export const themeScript = `(()=>{try{if(localStorage.getItem("${STORAGE_KEY}")==="light")document.documentElement.dataset.theme="light"}catch(e){}})();`;

function readAppearance(): Appearance {
  if (typeof document === "undefined") return "dark";
  return document.documentElement.dataset.theme === "light" ? "light" : "dark";
}

function subscribe(onChange: () => void): () => void {
  const observer = new MutationObserver(onChange);
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  return () => observer.disconnect();
}

/**
 * The current appearance and a setter that remembers the choice. "system" forgets the choice and
 * returns to the default, Night.
 */
export function useTheme(): [Appearance, (appearance: Appearance | "system") => void] {
  const appearance = useSyncExternalStore(subscribe, readAppearance, () => "dark" as Appearance);
  const setAppearance = useCallback((next: Appearance | "system") => {
    try {
      if (next === "system") localStorage.removeItem(STORAGE_KEY);
      else localStorage.setItem(STORAGE_KEY, next);
    } catch {
      // Storage can be unavailable; the choice then lasts for this page only.
    }
    // Night carries no attribute; only Paper sets data-theme="light".
    if (next === "light") document.documentElement.dataset.theme = "light";
    else delete document.documentElement.dataset.theme;
  }, []);
  return [appearance, setAppearance];
}

export type ThemeToggleProps = Omit<IconButtonProps, "icon" | "label"> & { label?: string };

/** Switches between Night and Paper. Always the contrast icon. */
export function ThemeToggle({ label = "Switch theme", onClick, ...props }: ThemeToggleProps) {
  const [appearance, setAppearance] = useTheme();
  return (
    <IconButton
      {...props}
      label={label}
      icon={<ContrastIcon />}
      onClick={(event) => {
        onClick?.(event);
        if (!event.defaultPrevented) setAppearance(appearance === "dark" ? "light" : "dark");
      }}
    />
  );
}
