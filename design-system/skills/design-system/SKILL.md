---
name: design-system
description: Use @hugocxl/design-system for the look of every @hugocxl website, page and interface — type, color, spacing, layout, page recipes and the components every page is built from with @hugocxl/components. Covers reading the full definition (DESIGN.md), planning a page, building it from the React components, and using the tokens from Tailwind, CSS, Sass or JavaScript. Use it whenever you create, style or review a page, a screen or a component.
---

# @hugocxl/design-system

The signature shared by every @hugocxl project. The look is **Night**: a near-black page,
monochrome, set like a printed title page. Hedvig Letters Serif speaks (display lines, titles,
leads, names), Hedvig Letters Sans explains (body, controls, nav) and JetBrains Mono labels
(code, indices like `02 · Think`, row numbers like `3.1`), all in one weight. Corners are square,
separation is 1px hairlines, cards are cells that share their borders, the hero sits over a
quiet glyph field, the primary button is a white square, and one yellow signal marks what is
live. Paper is the light inverse. The brand it expresses (voice, naming, values) is in
`@hugocxl/brand`.

## Read the definition first

`DESIGN.md` defines the system completely; anything it does not describe is not part of the
system. Read it before building or changing any page. It ships in the package:

- In a project: `node_modules/@hugocxl/design-system/DESIGN.md`
- Otherwise: `../../DESIGN.md` from this skill's directory

Its YAML front matter holds every token value. Its body holds the principles, colors, type,
layout and layout recipes, motion, each component with its React code, accessibility and the
rules.

## Build a page

1. **Pick a recipe** (`home`, `article`, `docs`, `changelog`, `pricing`, `contact`). It fixes
   the order of components.
2. **Write a page plan** for anything beyond a trivial page: JSON that validates against
   `@hugocxl/design-system/plan.schema.json`, naming the recipe and every block with its
   content. Check the block order against the recipe.
3. **Build each block** with its React component from `@hugocxl/components`, as its code in
   DESIGN.md shows. Change only text, links, IDs and the names of vectors and icons. Never
   hand-write a component's markup or styles; if the library lacks a block, say so.
4. **Fill figures and icons** from `@hugocxl/vectors` and `@hugocxl/icons` (see their skills),
   never from anything else.
5. **Verify** at 320, 760, 820, 821 and 1440 px wide, in Night and Paper, with reduced motion on
   and off.

Never invent copy, links, numbers, quotes or logos the brief does not supply. If a required
input is missing, ask for it.

## Install

```sh
npm install @hugocxl/design-system @hugocxl/components @hugocxl/icons @hugocxl/vectors @hugocxl/sounds
```

| Stack | Use |
| --- | --- |
| React (the reference; Astro, Next.js, Vite) | `import "@hugocxl/components/styles.css"` once, put `themeScript` from `@hugocxl/components/react` in the head, and build every page from the components. They render on the server; hydrate only the interactive ones. |
| Tailwind v4 | `@import "@hugocxl/design-system/tailwind";` |
| Tailwind v3 | `presets: [require('@hugocxl/design-system/tailwind-preset')]` |
| Plain CSS | `@hugocxl/design-system/fonts.css` and `@hugocxl/design-system/tokens.css` (custom properties `--ds-<role>`) |
| Sass | `@use "pkg:@hugocxl/design-system/scss";` |
| JavaScript | `import { tokens } from '@hugocxl/design-system/tokens'` or `@hugocxl/design-system/tokens.json` |

In Tailwind, use only the token utilities (`bg-canvas`, `text-ink`, `text-muted`,
`font-serif`, `font-mono`, `text-lead`, `leading-lead`, `p-space-5`, `max-w-showcase`…). Never
Tailwind's default palette, font sizes, spacing or radii (`bg-blue-500`, `text-xl`, `p-4`,
`rounded-lg`).

Night is the default: `<html>` has no `data-theme`. Paper is `data-theme="light"`. A stored
choice (`localStorage` key `ds-theme`) always wins, and the page never switches to Paper from the
operating system. `system/theme.js` (or `themeScript`) applies it before the first paint.

## Library and product homes

Every @hugocxl site opens and closes the same way, so moving between them feels like one site:
the `masthead` (serif wordmark, muted links, one small white square button), `subnav` when the
site has pages of its own, the hero (`HeroGrid` with `Hero`: one huge serif line with a muted
period over the glyph field, a full-width hairline, then the muted lead and the command chip or
the primary button), numbered bands (`PageSection`: a mono index `01 · Name` in the margin
column, a serif title, a muted serif lead with its key phrase in ink), then cell bentos
(`BentoGrid`, `BentoTile`), numbered rows (`LinkList`), `Stats` and figures, one `Closer` (a
huge serif line with a blinking caret, a quote and the credit), and the `Footer`. Copy each from
DESIGN.md. Every block starts and ends on the 70rem frame; never give one its own max-width.

## Rules that matter most

The full list is in DESIGN.md under "Do's and Don'ts". The ones agents break most often:

- **Tokens only.** No color, font, size, weight, radius or spacing value that is not a token.
  No hex values in components.
- **One weight.** Serif and sans are always 400; never 500, 600, 700 or faux bold. Emphasis is
  the phrase in ink. Hierarchy is face, size and ink versus muted.
- **Serif speaks, sans explains, mono labels.** Titles, leads and names in serif; body and
  controls in sans; code, indices, row numbers and figures in mono.
- **The yellow signal is tiny and rare:** a live dot, a speaker's name, the current tick, an
  instrument's live mark. Never a button, a fill, a headline or a link.
- **Square and hairline.** Every corner is 0 (only dots, switches, radios and avatars are
  round). Separate with 1px rules; bento cells share their borders with no gaps. No shadows
  except the lift under menus and dialogs, no gradients, no blur outside the bars.
- **One primary button per page**, the white square (ink in Paper). "Go" arrows are the text
  `→`, not icons.
- **Display size only in the hero and the closer.**
- **Motion never hides content:** settle-in only when the script can release it, nothing moves
  under reduced motion, the caret and the glyph field hold still.
- **Icons** use the Stroke style and sit only in links, buttons, meta labels and icon buttons.
- **Figures** are vectors from `@hugocxl/vectors`, chosen for their meaning and named in the
  caption. Every home page has at least one.
- **Sounds** come from `system/sounds.js` and `@hugocxl/sounds` only, with a way to turn them
  off; nothing plays for hover or page load.
- **Accessible:** text at 4.5:1 (`faint` only for decoration, never text), a visible focus
  ring, 44 px hit areas, every icon button an `aria-label`, every field a visible label, every
  vector its `title`, and status always in words.

## App screens and other stacks

For an app screen, a component library or anything that is not one of the six page recipes,
use the same tokens and rules: the type roles, the spacing steps, the color roles, square
hairline cells, Stroke icons and the signal budget. Reuse a component from DESIGN.md wherever
one fits instead of inventing a new one.

For a tool people work in (an editor, a console, an inspector), follow **Product interfaces**
in DESIGN.md: one text size, one spacing unit, panes divided by hairlines with no corners or
gaps, settings in shared-border cells, selection on `raised` in `ink`, the signal only on an
instrument's live mark, hues on data marks only. In SwiftUI, build it from the `Components`
library with `.dsTheme().dsDensity(.compact)` at the root.

## Check your work

- The page follows its recipe's component order, built from the components in DESIGN.md.
- No value outside the tokens, no weight but 400 on serif and sans, no rounded corners.
- The signal only in its places; no shadow, gradient or emoji.
- Icons come from `@hugocxl/icons` (Stroke) and figures from `@hugocxl/vectors`.
- The page works at 320, 760, 820, 821 and 1440 px, in Night and Paper, with and without motion.

Reference page: https://hugocxl.github.io/stack/design-system/
