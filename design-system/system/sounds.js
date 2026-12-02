// Design system sounds: every control of the system confirms what the hand did with
// @hugocxl/sounds. Load it as a module after ds.js; it needs `@hugocxl/sounds` to resolve, from
// a bundler or an import map. The visitor turns sound off with the [data-ds-sound] button, and
// the choice is kept in localStorage under `ds-sound`.
//
// A control plays its role's sound below. `data-sound="<name>"` picks another recording from
// the catalog for one element, and `data-sound="none"` silences it.
import { play, preload, setEnabled } from '@hugocxl/sounds';

/** The sound of each control role: pressed on pointerdown, released on pointerup. */
export const roles = [
  ['.ds-button', 'hi75-medium'],
  ['.ds-code button, .ds-input button', 'uhk-soft'],
  ['.ds-pager button, [role=tab]', 'hi75-knob'],
];
/** Switches play their new state once, on click. */
export const toggles = { on: 'guitar-toggle-on', off: 'guitar-toggle-off' };
/** The form's feedback line plays the result of the action. */
export const results = { success: 'tonal-on', warning: 'synth-on', error: 'tonal-off' };

const stored = () => localStorage.getItem('ds-sound') !== 'off';
function applySound() {
  const on = stored();
  setEnabled(on);
  for (const button of document.querySelectorAll('[data-ds-sound]')) button.setAttribute('aria-pressed', String(on));
}
applySound();
// Load the recordings when the visitor first moves, touches or types, not with the page, so a page
// that is only read never downloads them.
const warm = () => {
  for (const name of new Set([...roles.map(([, sound]) => sound), ...Object.values(toggles)])) preload(name);
};
for (const type of ['pointermove', 'pointerdown', 'keydown']) addEventListener(type, warm, { once: true, passive: true });

function soundOf(element) {
  const own = element.closest('[data-sound]')?.dataset.sound;
  if (own) return own === 'none' ? null : own;
  return roles.find(([selector]) => element.closest(selector))?.[1] ?? null;
}

document.addEventListener('pointerdown', event => {
  const control = event.target.closest?.('button, a.ds-button, [role=tab], [data-sound]');
  if (!control || control.matches('[data-ds-theme], [data-ds-sound], :disabled')) return;
  const name = soundOf(control);
  if (!name) return;
  play(name, { variant: 'press' });
  window.addEventListener('pointerup', () => play(name, { variant: 'release' }), { once: true });
});

// The theme and sound switches sound like the switch they are. The sound switch plays only when
// it turns sound on, after enabling it, so turning sound off is silent.
document.addEventListener('click', event => {
  if (event.target.closest('[data-ds-theme]')) {
    // Night carries no data-theme; only Paper sets "light". Turning to Night sounds as "on".
    play(document.documentElement.dataset.theme !== 'light' ? toggles.on : toggles.off);
  }
  if (event.target.closest('[data-ds-sound]')) {
    localStorage.setItem('ds-sound', stored() ? 'off' : 'on');
    applySound();
    play(toggles.on);
  }
});

// A result written to the form's feedback line plays once.
new MutationObserver(records => {
  for (const { target } of records) {
    if (!target.matches('.ds-feedback')) continue;
    const sound = results[target.dataset.status];
    if (sound) play(sound);
  }
}).observe(document.body, { subtree: true, attributeFilter: ['data-status'] });
