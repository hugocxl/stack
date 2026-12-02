# Component recipes

One JSON file per component. A recipe is platform-neutral: it says what the component is for,
its anatomy, its options, its states, the design-system tokens it uses and the rules every
implementation keeps. Each implementation (React, Swift, later React Native) builds the recipe
with the names listed under `platforms`; `null` means the component does not exist on that
platform.

`scripts/check-recipes.mjs` fails when a recipe names an export or a Swift type that does not
exist, when an implementation ships a component without a recipe, or when the website has no
example for a recipe.

Recipes describe the Night look: square corners (only dots, switches, radios and avatars are
round), 1px `rule` and `edge` hairlines, one weight, serif for titles and big numbers, sans for
text and controls, mono for code, indices and readouts, and the `accent` yellow only for what is
live. `tokens` lists only `--ds-*` design-system tokens (without the prefix); the check accepts
the published package's tokens and the repository's `design-system/system/ds.css`, so a recipe
can use a token that ships in the same release.
