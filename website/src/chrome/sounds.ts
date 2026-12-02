// The stack's sounds, after the design system's sound map: buttons press and release, tabs and
// pagers tick, switches latch. Visitors turn sound off from the bar; the choice is kept under
// `ds-sound`, shared with static sites. Recordings load on the first movement, not with the page.
import { play, preload, setBaseUrl, setEnabled, type SoundName } from "@hugocxl/sounds";

const KEY = "ds-sound";
const roles: [string, SoundName][] = [
  ['.dsc-button[data-variant="primary"], .dsc-button:not([data-variant])', "hi75-medium"],
  [".dsc-button, .dsc-icon-button, .dsc-toggle, .dsc-code-copy, .dsc-search-clear", "uhk-soft"],
  ['[role="tab"], [role="radio"], .dsc-pager button, .dsc-pagination button, .dsc-calendar-day', "hi75-knob"],
];
const toggles = { on: "guitar-toggle-on", off: "guitar-toggle-off" } as const;

export const isSoundOn = () => {
  try {
    return localStorage.getItem(KEY) !== "off";
  } catch {
    return true;
  }
};

export function setSoundOn(on: boolean) {
  try {
    localStorage.setItem(KEY, on ? "on" : "off");
  } catch {
    // The choice then lasts for this page only.
  }
  setEnabled(on);
  if (on) play(toggles.on);
}

function soundOf(element: Element): SoundName | null {
  const own = element.closest<HTMLElement>("[data-sound]")?.dataset.sound;
  if (own) return own === "none" ? null : (own as SoundName);
  return roles.find(([selector]) => element.closest(selector))?.[1] ?? null;
}

/** Wires the page's controls to their sounds. Returns a function that unwires them. */
export function startSounds(assets: string) {
  setBaseUrl(assets);
  setEnabled(isSoundOn());
  const warm = () => {
    for (const name of new Set([...roles.map(([, sound]) => sound), toggles.on, toggles.off])) preload(name);
  };
  const onDown = (event: PointerEvent) => {
    if (event.button !== 0) return;
    const control = (event.target as Element).closest?.("button, a.dsc-button, [role=tab], [data-sound]");
    if (!control || control.matches(":disabled, [aria-disabled=true], .dsc-masthead-switch, [data-site-player] *")) return;
    if (control.closest(".dsc-masthead") && control.matches(".dsc-icon-button")) return;
    const name = soundOf(control);
    if (!name) return;
    play(name, { variant: "press" });
    window.addEventListener("pointerup", () => play(name, { variant: "release" }), { once: true });
  };
  const onClick = (event: MouseEvent) => {
    const target = event.target as Element;
    if (target.closest('.dsc-masthead [aria-label="Switch theme"]')) play(document.documentElement.dataset.theme === "dark" ? toggles.on : toggles.off);
    const choice = target.closest<HTMLInputElement>('.dsc-choice > input[type="checkbox"]');
    if (choice) play(choice.checked ? toggles.on : toggles.off);
  };
  for (const type of ["pointermove", "pointerdown", "keydown"]) addEventListener(type, warm, { once: true, passive: true });
  document.addEventListener("pointerdown", onDown);
  document.addEventListener("click", onClick);
  return () => {
    document.removeEventListener("pointerdown", onDown);
    document.removeEventListener("click", onClick);
  };
}
