---
version: alpha
name: Design system
description: "The personal design system of @hugocxl, Night: a near-black, monochrome, editorial system. Hedvig Letters Serif speaks, Hedvig Letters Sans explains, JetBrains Mono labels, all in one weight; square corners, hairline rules, shared-border cell grids, glyph-field heroes, a white square primary button and one yellow signal, with icons, vectors and sounds from the @hugocxl stack."
colors:
  primary: "#fafafa"
  signal: "#f5c518"
  night:
    canvas: "#0d0d0d"
    ink: "#fafafa"
    muted: "#878787"
    faint: "#666666"
    rule: "#1d1d1d"
    edge: "#262626"
    surface: "#0c0c0c"
    raised: "#131313"
    accent: "#f5c518"
    accent-text: "#f5c518"
    action: "#fafafa"
    on-action: "#171717"
    secondary: "#1c1c1c"
    hover: "#ffffff0a"
    material: "#0d0d0dd9"
    elevated: "#131313"
    glyph: "#fafafa"
    background: "#0d0d0d"
    foreground: "#fafafa"
    primary: "#fafafa"
    primary-foreground: "#171717"
    border: "#1d1d1d"
    card: "#0c0c0c"
    ring: "#d4d4d8"
    red: "#ff383b"
    orange: "#ff8a3d"
    yellow: "#f5c518"
    green: "#3ddc84"
    blue: "#5ea8ff"
    purple: "#b48cff"
    barney: "#d98bff"
    cranberry: "#ff5c8a"
    teal: "#3ddc84"
    sky: "#5ea8ff"
    violet: "#b48cff"
    pink: "#ff5c8a"
    brown: "#ff8a3d"
    success: "#3ddc84"
    warning: "#f5c518"
    error: "#ff383b"
    destructive: "#ff383b"
    info: "#5ea8ff"
    neutral: "#878787"
  paper:
    canvas: "#fafafa"
    ink: "#0d0d0d"
    muted: "#6b6b6b"
    faint: "#8f8f8f"
    rule: "#e5e5e5"
    edge: "#d9d9d9"
    surface: "#f4f4f4"
    raised: "#ededed"
    accent: "#f5c518"
    accent-text: "#8a6a00"
    action: "#0d0d0d"
    on-action: "#fafafa"
    secondary: "#ebebeb"
    hover: "#0000000a"
    material: "#fafafad9"
    elevated: "#ffffff"
    glyph: "#0d0d0d"
    background: "#fafafa"
    foreground: "#0d0d0d"
    primary: "#0d0d0d"
    primary-foreground: "#fafafa"
    border: "#e5e5e5"
    card: "#f4f4f4"
    ring: "#3f3f46"
    red: "#d70015"
    orange: "#c24e00"
    yellow: "#8a6a00"
    green: "#1f8a4c"
    blue: "#0062cc"
    purple: "#7a3fd1"
    barney: "#9b42cc"
    cranberry: "#c8104a"
    teal: "#1f8a4c"
    sky: "#0062cc"
    violet: "#7a3fd1"
    pink: "#c8104a"
    brown: "#c24e00"
    success: "#1f8a4c"
    warning: "#8a6a00"
    error: "#d70015"
    destructive: "#d70015"
    info: "#0062cc"
    neutral: "#6b6b6b"
typography:
  display:
    fontFamily: Hedvig Letters Serif
    fontWeight: 400
    lineHeight: 0.98
    letterSpacing: -0.02em
  title:
    fontFamily: Hedvig Letters Serif
    fontWeight: 400
    lineHeight: 1.08
    letterSpacing: -0.015em
  lead:
    fontFamily: Hedvig Letters Serif
    fontWeight: 400
    lineHeight: 1.4
  heading:
    fontFamily: Hedvig Letters Serif
    fontSize: 1.5rem
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: -0.01em
  quote:
    fontFamily: Hedvig Letters Serif
    fontSize: 1.25rem
    fontWeight: 400
    lineHeight: 1.375
  reading:
    fontFamily: Hedvig Letters Sans
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: Hedvig Letters Sans
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.43
  control:
    fontFamily: Hedvig Letters Sans
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1
  nav:
    fontFamily: Hedvig Letters Sans
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.43
  label:
    fontFamily: Hedvig Letters Sans
    fontSize: 0.75rem
    fontWeight: 400
    lineHeight: 1.4
  index:
    fontFamily: JetBrains Mono
    fontSize: 0.75rem
    fontWeight: 400
    lineHeight: 1.4
  code:
    fontFamily: JetBrains Mono
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.65
  command:
    fontFamily: JetBrains Mono
    fontSize: 0.875rem
    fontWeight: 500
    lineHeight: 1
  wordmark:
    fontFamily: Hedvig Letters Serif
    fontSize: 1.125rem
    fontWeight: 400
    lineHeight: 1
    letterSpacing: -0.01em
rounded:
  control: 0px
  field: 0px
  media: 0px
  bento: 0px
  pill: 999px
spacing:
  space-1: 0.25rem
  space-2: 0.5rem
  space-3: 0.75rem
  space-4: 1rem
  space-5: 1.5rem
  space-6: 2rem
  space-7: 3rem
  space-8: 4.5rem
  space-9: 7.5rem
  space-10: 10rem
  target: 2.25rem
  bar: 4.25rem
  measure: 42rem
  wide: 58rem
  showcase: 70rem
  index: 13rem
components:
  page:
    backgroundColor: "{colors.night.canvas}"
    textColor: "{colors.night.ink}"
    typography: "{typography.reading}"
  page-paper:
    backgroundColor: "{colors.paper.canvas}"
    textColor: "{colors.paper.ink}"
    typography: "{typography.reading}"
  button:
    backgroundColor: "{colors.night.action}"
    textColor: "{colors.night.on-action}"
    typography: "{typography.control}"
    rounded: "{rounded.control}"
    height: "{spacing.target}"
  button-paper:
    backgroundColor: "{colors.paper.action}"
    textColor: "{colors.paper.on-action}"
    typography: "{typography.control}"
    rounded: "{rounded.control}"
    height: "{spacing.target}"
  button-secondary:
    backgroundColor: "{colors.night.canvas}"
    textColor: "{colors.night.ink}"
    typography: "{typography.control}"
    rounded: "{rounded.control}"
    height: "{spacing.target}"
  button-hover:
    backgroundColor: "{colors.night.raised}"
  lead:
    textColor: "{colors.night.muted}"
    typography: "{typography.lead}"
  lead-paper:
    textColor: "{colors.paper.muted}"
    typography: "{typography.lead}"
  section-index:
    textColor: "{colors.night.muted}"
    typography: "{typography.index}"
    width: "{spacing.index}"
  label:
    textColor: "{colors.night.muted}"
    typography: "{typography.label}"
  label-paper:
    textColor: "{colors.paper.muted}"
    typography: "{typography.label}"
  cell:
    backgroundColor: "{colors.night.surface}"
    rounded: "{rounded.bento}"
    padding: "{spacing.space-5}"
  cell-paper:
    backgroundColor: "{colors.paper.surface}"
    rounded: "{rounded.bento}"
  hairline:
    backgroundColor: "{colors.night.rule}"
  hairline-paper:
    backgroundColor: "{colors.paper.rule}"
  edge:
    backgroundColor: "{colors.night.edge}"
  edge-paper:
    backgroundColor: "{colors.paper.edge}"
  code:
    backgroundColor: "{colors.night.surface}"
    textColor: "{colors.night.ink}"
    typography: "{typography.code}"
    rounded: "{rounded.media}"
  command:
    backgroundColor: "{colors.night.canvas}"
    textColor: "{colors.night.ink}"
    typography: "{typography.command}"
    rounded: "{rounded.control}"
  command-prompt:
    textColor: "{colors.night.muted}"
    typography: "{typography.command}"
  placeholder:
    textColor: "{colors.night.muted}"
    typography: "{typography.small}"
  placeholder-paper:
    textColor: "{colors.paper.muted}"
    typography: "{typography.small}"
  signal:
    textColor: "{colors.night.accent-text}"
    typography: "{typography.label}"
  signal-paper:
    textColor: "{colors.paper.accent-text}"
    typography: "{typography.label}"
  signal-dot:
    backgroundColor: "{colors.night.accent}"
    rounded: "{rounded.pill}"
    size: 6px
  status-dot-success:
    backgroundColor: "{colors.night.success}"
    rounded: "{rounded.pill}"
    size: 6px
  status-dot-warning:
    backgroundColor: "{colors.night.warning}"
    rounded: "{rounded.pill}"
    size: 6px
  status-dot-error:
    backgroundColor: "{colors.night.error}"
    rounded: "{rounded.pill}"
    size: 6px
  status-dot-info:
    backgroundColor: "{colors.night.info}"
    rounded: "{rounded.pill}"
    size: 6px
  bar:
    backgroundColor: "{colors.night.material}"
    textColor: "{colors.night.muted}"
    typography: "{typography.nav}"
    height: "{spacing.bar}"
  bar-paper:
    backgroundColor: "{colors.paper.material}"
    textColor: "{colors.paper.muted}"
    typography: "{typography.nav}"
    height: "{spacing.bar}"
  wordmark:
    textColor: "{colors.night.ink}"
    typography: "{typography.wordmark}"
  menu:
    backgroundColor: "{colors.night.elevated}"
    rounded: "{rounded.media}"
  menu-paper:
    backgroundColor: "{colors.paper.elevated}"
    rounded: "{rounded.media}"
  glyph:
    textColor: "{colors.night.glyph}"
    typography: "{typography.index}"
  glyph-paper:
    textColor: "{colors.paper.glyph}"
    typography: "{typography.index}"
  display:
    textColor: "{colors.night.ink}"
    typography: "{typography.display}"
  title:
    textColor: "{colors.night.ink}"
    typography: "{typography.title}"
  quote:
    textColor: "{colors.night.ink}"
    typography: "{typography.quote}"
---
## Overview

This is the personal design system of @hugocxl: the signature shared by every @hugocxl project, so each one reads as part of the same body of work. The brand behind it, engineering, technology and personal growth told in a calm, plain voice, is defined in [`@hugocxl/brand`](https://hugocxl.github.io/stack/brand/); this file is how that brand looks, reads and sounds.

The look is called **Night**. A near-black page, monochrome from edge to edge, set like a printed title page: a huge serif headline low in the first screen over a quiet field of mono glyphs, then numbered sections with a mono index in the margin, a serif title and a large muted lead whose key phrase is in ink. Content sits in square cells that share their hairlines, rows of names run between rules, and one yellow signal marks what is live. Paper, its exact inverse, is the light theme.

This file defines the system completely, and every page is built from the React components of [`@hugocxl/components`](https://hugocxl.github.io/stack/components/), which put it into code. Anything not described here is not part of the system. When you build a page:

1. Pick a recipe from [Page recipes](#page-recipes). The recipe sets the layout and the order of components.
2. Build each block with its component from [Components](#components): the code under each one is the live specimen on the reference page. Change only text, links, vector and icon names and IDs. Reach for the rest of the library (fields, menus, dialogs, charts, pickers…) the same way, from its recipe.
3. Check the result against [Do's and Don'ts](#dos-and-donts).

The components render on the server, so any React renderer works; the stack's own pages are static HTML rendered by Astro, with only the interactive parts hydrated. Import `@hugocxl/components/styles.css` once: it brings the three faces, every token and every component style. `@hugocxl/components` exports `themeScript`, which applies a stored Paper choice before the first paint; put it in the head. The design-system package ships the tokens alone for other stacks: `@hugocxl/design-system/tailwind` (Tailwind v4), `/tailwind-preset` (Tailwind v3), `/tokens.css` and `/fonts.css` (plain CSS), `pkg:@hugocxl/design-system/scss` (Sass) and `/tokens` or `/tokens.json` (JavaScript), plus `system/plan.schema.json` (the page plan schema). In Tailwind, use the token utilities (`bg-canvas`, `text-ink`, `font-serif`, `text-lead`, `leading-lead`, `p-space-5`, `max-w-showcase`) and never Tailwind's default palette, sizes or radii. Figures come from [`@hugocxl/vectors`](#vectors), icons from [`@hugocxl/icons`](#icons) and sounds from [`@hugocxl/sounds`](#sounds); no other artwork or audio is part of the system.

```tsx
// A page in any React renderer (Astro shown). Everything visible is a component.
import "@hugocxl/components/styles.css";
import { Footer, Masthead, Page, Title, Meta, Section, themeScript } from "@hugocxl/components/react";

<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title>Page title</title>
    <script dangerouslySetInnerHTML={{ __html: themeScript }} />
  </head>
  <body>
    <Page masthead={<Masthead wordmark="Fieldwork" />} footer={<Footer links={[{ label: "© 2026 Hugo Corta" }]} />}>
      <Title byline="Fieldwork team">Public testing is beginning</Title>
      <Meta items={["5 October 2026"]} />
      <Section>…</Section>
    </Page>
  </body>
</html>
```

## Principles

1. **One weight.** Hedvig Letters has a single weight, 400, and the system uses nothing else for serif and sans: no 500, 600 or 700, and no faux bold (`font-synthesis: none`). Hierarchy comes from the face, the size and the ink: `ink`, then `muted`; `faint` is never text. Emphasis inside muted prose is the phrase in `ink`; `<strong>` and `<em>` change color, never weight or slant. Mono alone may use 500, for a command.
2. **Serif speaks, sans explains, mono labels.** The serif carries what a page says: the display line, titles, leads, card and row names, quotes, big numbers and the wordmark. The sans carries how to use it: body text, controls, navigation, captions and card text. The mono labels things: code, the command chip, section indices (`02 · Think`), row numbers (`3.1`), keys, table figures and timestamps.
3. **Monochrome and one signal.** The interface is black, white and grey. `accent`, a yellow, is a signal: small and rare, it marks what is live or speaking. Never a fill, a button or a large area.
4. **Square.** Every corner is 0. Only dots, switch tracks and thumbs, radio dots and avatars are round.
5. **Hairlines, not surfaces.** 1px `rule` lines separate everything; full-bleed rules divide the page's bands. Cards are cells that share their borders. No shadows, except the lift under menus and dialogs.
6. **Editorial rhythm.** Large vertical space (a band is `space-9` above and below), one idea per band, the index in the margin and the words in a narrow column.
7. **Motion is quiet.** Hovers change color in 150ms. Sections may settle in once; the caret blinks; the glyph field drifts. Without JavaScript or with reduced motion everything is simply there and still.

## Colors

Two themes with the same roles. **Night** is the default: `<html>` carries no `data-theme`. **Paper** sets `data-theme="light"` and is its exact inverse. A choice made with the theme switch is stored under `ds-theme` and always wins; the system never switches to Paper because of the operating system. Use colors only through these roles; the CSS custom property is `--ds-<role>`.

| Role | Night | Paper | Use |
| --- | --- | --- | --- |
| `canvas` | `#0d0d0d` | `#fafafa` | The page |
| `ink` | `#fafafa` | `#0d0d0d` | Titles, names, emphasis, icons, the primary fill in Night |
| `muted` | `#878787` | `#6b6b6b` | Leads, body text in cells, nav links, labels, indices |
| `faint` | `#666666` | `#8f8f8f` | Decoration only: list markers, hairline hovers, the glyph field. Never text (3.4:1); placeholders and the `$` prompt use `muted` |
| `rule` | `#1d1d1d` | `#e5e5e5` | Every hairline: rows, cells, bands, the masthead once scrolled |
| `edge` | `#262626` | `#d9d9d9` | The border of controls: fields, secondary buttons, the command chip |
| `surface` | `#0c0c0c` | `#f4f4f4` | Cells, code, fields: a hair off the canvas |
| `raised` | `#131313` | `#ededed` | Hover and the selected cell or tab |
| `accent` | `#f5c518` | `#f5c518` | The signal: a live dot, the current tick, the focus of a chart |
| `accent-text` | `#f5c518` | `#8a6a00` | A signal word, such as the speaker's name over a line |
| `action` | `#fafafa` | `#0d0d0d` | The primary button's fill |
| `on-action` | `#171717` | `#fafafa` | Words on the primary button |
| `secondary` | `#1c1c1c` | `#ebebeb` | A quiet fill, such as a secondary badge |
| `hover` | `#ffffff0a` | `#0000000a` | The wash behind an icon button or menu item on hover |
| `material` | `#0d0d0dd9` | `#fafafad9` | The masthead once scrolled and the subnav, blurred over the page |
| `elevated` | `#131313` | `#ffffff` | Menus, dialogs and popovers |
| `glyph` | `#fafafa` | `#0d0d0d` | The glyph field, always at low opacity |
| `ring` | `#d4d4d8` | `#3f3f46` | The focus ring |

**The signal.** Yellow points at what is live or speaking, and nothing else: the dot of a live status, the name of who is speaking in a transcript, the current item's tick in a sidebar, the playhead of an instrument, the one series a chart is about. At most a few marks per screen, each smaller than a line of text. Never on a button, a headline, a background, a rule, a link or a figure, and it never means "clickable". In Paper, words in the signal use `accent-text`, the deeper yellow that reaches 4.5:1.

### Hues

Eight hues color marks: [colored icons](#colored-icons), status dots and data marks. Every hue reaches 3:1, the WCAG minimum for non-text marks, on `canvas` and `surface` in both themes.

| Hue | Night | Paper | For example |
| --- | --- | --- | --- |
| `red` | `#ff383b` | `#d70015` | npm, Ruby, YAML, errors |
| `orange` | `#ff8a3d` | `#c24e00` | HTML, Rust, Swift, RSS |
| `yellow` | `#f5c518` | `#8a6a00` | JavaScript, folders, archives, warnings |
| `green` | `#3ddc84` | `#1f8a4c` | Shell, tables, Vue, success |
| `blue` | `#5ea8ff` | `#0062cc` | TypeScript, Go, React, Docker, information |
| `purple` | `#b48cff` | `#7a3fd1` | CSS, ESLint, WebAssembly |
| `barney` | `#d98bff` | `#9b42cc` | Vite, Astro, fonts, MCP |
| `cranberry` | `#ff5c8a` | `#c8104a` | GraphQL, Sass, images |

The earlier hue names still resolve: `teal` is green, `sky` is blue, `violet` is purple, `pink` is cranberry and `brown` is orange. Use the eight names in new work. Grey is not a hue: an uncolored icon takes the text color, and `neutral` covers the grey status.

- Hues color marks only: an icon, a dot or a data mark. Never text, links, buttons, backgrounds, rules, figures or vectors.
- A hue names a kind of thing, the same one everywhere. Never pick a hue for decoration or variety.
- The yellow hue and the signal share a value in Night; they keep different jobs. `yellow` names a kind (JavaScript, a warning), `accent` marks what is live.

### Status

Five roles give a hue a meaning. Each is an alias, `--ds-<role>`, so it follows the theme.

| Role | Hue | Night | Paper | Means |
| --- | --- | --- | --- | --- |
| `success` | `green` | `#3ddc84` | `#1f8a4c` | Done, live, passing, confirmed |
| `warning` | `yellow` | `#f5c518` | `#8a6a00` | Needs attention soon but still works |
| `error` | `red` | `#ff383b` | `#d70015` | Failed, down, invalid, blocked |
| `info` | `blue` | `#5ea8ff` | `#0062cc` | Scheduled, planned, worth knowing |
| `neutral` | `muted` | `#878787` | `#6b6b6b` | Inactive: draft, paused, archived |

Give `Status`, `Badge`, `Notice` or `Toast` a `tone` and its mark takes the role's color. A `Status` without a tone is the signal.

- Color never carries a status alone. The words always name it, and the dot or icon goes before them.
- Status text stays `muted` or `ink`. Only the mark takes the color.
- One status per element and one mark per status: a dot or an icon, never both.

## Typography

Three faces, all under the SIL Open Font License and bundled as WOFF2: **Hedvig Letters Serif** (400, with an optical size axis from 12 to 24), **Hedvig Letters Sans** (400) and **JetBrains Mono** (variable, 100 to 800, upright and italic). Their custom properties are `--ds-serif`, `--ds-sans` and `--ds-mono`.

| Style | Face | Size | Line height | Tracking | Use |
| --- | --- | --- | --- | --- | --- |
| display | serif | `clamp(3.25rem, .75rem + 10.5vw, 9.25rem)` (52–148px) | 0.98 | −0.02em | The hero line and, smaller, the closer's line. Nowhere else. |
| title | serif | `clamp(2.25rem, 1.25rem + 3vw, 3.75rem)` (36–60px) | 1.08 | −0.015em | Section titles and the page `title` |
| lead | serif, muted | `clamp(1.25rem, .95rem + .9vw, 1.75rem)` (20–28px) | 1.4 | 0 | The paragraph under a title, its key phrase in `ink`; at most about 28em wide |
| heading | serif | 24px | 1.33 | −0.01em | Row and card names, article `h2` |
| quote | serif | 20px | 1.375 | 0 | Quotes, spoken lines, small card titles, FAQ questions |
| reading | sans | 16px | 1.6 | 0 | Body text of articles and docs |
| small | sans | 14px | 1.43 | 0 | Interface text: card and row descriptions, the hero lead, table cells, buttons, nav |
| label | sans, muted | 12px | 1.4 | 0 | Cell labels, tags, captions, field labels, help, the footer |
| index | mono, muted | 12px | 1.4 | 0 | Section indices `01 · Listen`, row numbers `3.1`, eyebrows, timestamps |
| code | mono | 14px | 1.65 | 0 | Code blocks, inline code, table figures |
| command | mono 500 | 14px | 1 | 0 | The command in the command chip |
| wordmark | serif | 18px | 1 | −0.01em | The name in the masthead |

- Indices are mono, muted and in normal case, with a middle dot: `02 · Think`. Never uppercase, never in brackets.
- A display line may end with its period in `muted`: `Write it down<span class="ds-muted">.</span>`
- Supporting sentences follow the main thought in the same paragraph; in a lead the main phrase is the one in `ink` and the rest stays muted.
- Write in sentence case. Figures in tables and stats use tabular numerals; code uses slashed zeros.

## Layout

Every page shares one frame: the showcase, 70rem (1120px), centred, with the gutter `clamp(1rem, 4vw, 2rem)` outside it on narrow screens. The masthead, the subnav, the hero's content, every band, the docs shell, the closer and the footer start and end on the frame's edges. Inside it, reading text keeps to the measure (42rem) and wide figures to `min(main width, 58rem)`. The bars are 68px tall (`bar`). There is one layout, `plain`; set `class="ds"` on the body.

### Spacing

Use only these ten steps.

| Token | Value | Role |
| --- | --- | --- |
| `space-1` | 4px | Inside components only |
| `space-2` | 8px | Label to control, dot to tag, list items |
| `space-3` | 12px | Between buttons, table cell padding |
| `space-4` | 16px | Between paragraphs, field padding, compact rows |
| `space-5` | 24px | Cell padding, row padding, column gaps |
| `space-6` | 32px | Hero line to the hairline's row, docs gaps |
| `space-7` | 48px | Title to lead, section head to its content |
| `space-8` | 72px | Above the hero's hairline, between article sections |
| `space-9` | 120px | A band's padding above and below; above the footer |
| `space-10` | 160px | A first screen's top room on tall displays |

### Rhythm

A home page is a stack of **bands**. Each band begins with a full-bleed `rule` hairline and has `space-9` above and below its content. Inside a band, the section head takes two columns: the index in the `index` column (13rem) and everything else in the column after it; the band's content (cells, rows, figures) then spans the whole frame. Below 820px the head becomes one column, the index above the title.

### Page recipes

A recipe fixes the layout and the component order. `?` means optional, `+` one or more, `*` zero or more and `|` one of. The first `section` after `title` or `meta` has no heading and acts as the lead. Leave out an optional component when the brief has no content for it.

| Recipe | Sequence |
| --- | --- |
| `home` | `masthead subnav? hero (page-section (bento \| links \| figure-wide \| figure-grid \| stats \| code)*)* form? closer? footer` |
| `article` | `masthead title meta section figure-wide? section+ form? footer` |
| `docs` | `masthead subnav? title meta? section (section \| figure-wide)* footer` |
| `changelog` | `masthead title section? index footer` |
| `pricing` | `masthead title section index table? section* button footer` |
| `contact` | `masthead title section form footer` |

`masthead` goes before `<main>` and `footer` after it; `Page` places them. All other components go inside the page, in order: in the reading column for every recipe but home, and in a `Showcase` of numbered `PageSection` bands after the hero on a home. The stack's own library homes are the reference output.

### Layout recipes

These are the shapes every home is made of. Each is a component below; this is how they sit together.

- **Hero.** The first screen. The glyph field fills the band behind it, a quiet matrix of mono glyphs (`·` `-` `=` `+` and a rare `▪`) at low opacity, and fades out towards the bottom before the hairline. The display line sits low, its period muted. Under it, `space-7` down, a full-width hairline; under that, one row: the lead on the start (sans, muted, at most 34 characters a line) and, on the end, the command chip or the primary button. A hairline closes the band.
- **Section.** A band: the mono index (`02 · Think`) in the margin column, the serif title, then `space-7` down the serif lead in muted with its key phrase in ink. Then `space-7` down, the content across the whole frame.
- **Rows.** Numbered rows between hairlines, each one line of four columns: the mono number (`3.1`), the serif name followed by a text arrow `→`, one muted sentence, and a tag at the end (a 6px dot and a 12px label). `space-5` above and below each row; the whole row is the link.
- **Cell bento.** A 12-column grid of square cells that share their 1px borders: no gaps, no corners, no shadows. A cell has a small label at its top start (and a tag at its top end), an optional stage (a vector, a small glyph field, a readout, a quote), and its words at the bottom: a serif name and one muted sentence. Cells span 3, 4, 6, 8 or 12 columns and one or two rows; every row of cells is full. In static markup a cell is `.ds-bento-tile` in a `.ds-bento`, with `.ds-bento-head` for the label and tag, `.ds-bento-stage` for the stage, and its words either directly in the cell or wrapped in `.ds-bento-body` (an `h3` and a `p`), which sits at the cell's foot. Link rows with a tag use `.ds-rows`.
- **Closer.** The last band. One short line set huge in serif, `clamp(3rem, 8vw, 6rem)`, followed by the blinking block caret. Under it, one row: a muted serif quote on the start and the credit (`Built by @hugocxl`) on the end.
- **Footer.** One hairline, then 12px muted words at both ends: `© <year> Hugo Corta` on the start, `GitHub` and `npm` on the end.
- **Docs shell.** The sidebar in the index column, sticky under the bars, its groups headed by mono labels and its links muted with a short hairline tick before each; the current page is ink with the tick in the signal. The content column holds the title, then sections at the reading measure.

### Command chip

The terminal line that installs or runs the thing, in the hero row or in a cell: a square box with a 1px `edge` border on the canvas, in mono 14px. A `$` in `muted`, the command in `ink` at 500, a blinking block caret in `muted`, and an icon-only copy button (`copy`, `aria-label="Copy the command"`) that says "Copied" through its label. In React it is [`command`](#command) (or the hero's `command`); in static markup it is `.ds-command`:

```html
<div class="ds-command">
  <span aria-hidden="true">$</span><code>npm i @hugocxl/design-system</code><span class="ds-caret" aria-hidden="true"></span>
  <button type="button" aria-label="Copy the command"><svg class="ds-icon" data-icon="copy" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></button>
</div>
```

## Geometry

Every radius token is 0: controls, fields, media, cells and the closer are square. `pill` (999px) is kept for the few round things: status dots and tag dots (6px), switch tracks and thumbs, radio dots and avatars. Hairlines are 1px: `rule` between rows, cells and bands, `edge` around controls. Targets are at least `target` (36px) tall, and icon buttons extend their hit area to 44px with padding or a pseudo-element. Focus is a 2px `ring` outline with a 2px offset.

## Elevation and depth

Pages are flat. Cells sit on `surface`, a hair off the canvas, and turn `raised` on hover; the border stays a hairline. The only translucency is the masthead once the page has scrolled (and the subnav), `material` with a 16px blur. The only shadow is `--ds-lift`, a 1px `edge` ring and a deep soft shadow, under menus, dialogs and popovers on `elevated`. No gradients, glows or inner shadows. The glyph field is the system's only texture, and it stays behind the words at low opacity.

## Motion

| Token | Value | Use |
| --- | --- | --- |
| `ease` | 150ms `cubic-bezier(.4, 0, .2, 1)` | Every hover and state change: color, background, border |
| `ease-out` | `cubic-bezier(0, 0, .2, 1)` | Things that arrive: menus, toasts |
| `settle` | 700ms `cubic-bezier(.16, 1, .3, 1)` | A band or cell settling in on first view |

- **Settle.** A section or cell may rise 8px and fade in the first time it is seen, once. The page is armed only by the script that releases it: without JavaScript, without IntersectionObserver, in print or under `prefers-reduced-motion`, content is never hidden. Mark settling elements with `.ds-settle` or `data-settle`; the components do it for you.
- **Caret.** The block caret blinks on a one-second step. Under reduced motion it holds still.
- **Glyph field.** It drifts slowly and leans towards the pointer. Under reduced motion it is drawn once and holds still.
- Never animate layout, never move text more than 8px, and never loop anything but the caret and the field.

## Product interfaces

Pages are read; product interfaces are worked in. A tool such as an editor, a console or an inspector keeps every token, role and rule above and adds what long sessions with a pointer need. [`@hugocxl/components`](https://hugocxl.github.io/stack/components/) builds it, for React and for SwiftUI; set `.dsDensity(.compact)` at the root of a desktop tool.

- **One text size.** Product interfaces set everything in sans at the reading size (13pt compact), and labels in mono. The title, once per screen, and display figures on a readout are the only exceptions.
- **One spacing unit.** Every padding and gap between elements is the unit: `space-4` regular, `space-3` compact. Rows and sections meet on a hairline.
- **Panes** fill the window edge to edge, divided by one `rule` hairline, with no corners, gaps or shadows. Inside a pane, settings sit in a grid of bordered cells, the same shared-border cells as the bento: each carries its label top-start and its control one unit below.
- **Controls** are the target height (44pt regular, 28pt compact) and square. A control you touch sits on `raised`; a well that holds a value sits on `surface` with an `edge` border.
- **States.** Hover is `raised` behind the control or row. Selected is `raised` with the words in `ink`. Disabled is 40% opacity. A destructive action is words in `error` on a hairline button, never the filled button. Selection never uses the signal.
- **Instruments.** Knobs, faders, sliders and meters are drawn in hairlines and `ink`. The signal marks only an instrument's live position: the playhead, a recording light, a lit meter segment.
- **Data marks.** Items read by kind (clips, tracks, chart series) are `surface` with the kind's hue at 16% over it and a 1px edge of the hue. This is the only place a hue tints a fill.

## Components

These twenty components make up a page's vocabulary; they are React components from [`@hugocxl/components`](https://hugocxl.github.io/stack/components/), which also has the controls, overlays, charts and app shells a product needs, each from a written recipe. The code under each one is its live specimen on the reference page, copied from `specimens/` by `pnpm run sync`. Change only text, links, vector and icon names and IDs.

### `masthead`

The top bar, `bar` tall and sticky. Transparent over the page until it scrolls, then `material` with a blur and a `rule` hairline under it. The serif wordmark goes home on the start; on the end, the site's links in muted sans 14px (`ink` on hover and when current), more items in `menu`, the page's one small square primary button (`pageLink`), the sound switch (`sound`) and the theme switch. Leave out `sound` only on a site that plays no sounds. A library with pages of its own adds `subnav` right after it.

<!-- specimen:masthead -->
```tsx
import { Masthead } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Masthead
      wordmark="Fieldwork"
      href="/"
      links={[
        { label: "Changelog", href: "/changelog" },
        { label: "Docs", href: "/docs" },
      ]}
      pageLink={{ label: "Download", href: "/download" }}
      sound={{ on: true, onChange: () => {} }}
    />
  );
}
```
<!-- /specimen -->

### `title`

The page name in serif at title size, with a muted byline under it. Every recipe except home. The heading fits on one or two lines.

<!-- specimen:title -->
```tsx
import { Title } from "@hugocxl/components/react";

export default function Specimen() {
  return <Title byline="Fieldwork team">Public testing is beginning</Title>;
}
```
<!-- /specimen -->

### `hero`

Home only, inside `HeroGrid`, which draws the glyph field behind it. One display line, its period muted (`period`); then the full-width hairline and the row of the lead (`subhead`) and the command chip (`command`) or the primary button (`primary`, which adds its `→`). No eyebrow is needed: the masthead already names the product. One field per site.

<!-- specimen:hero -->
```tsx
import { Hero, HeroGrid } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <HeroGrid seed={74}>
      <Hero period subhead="Notes, checks and releases in one quiet place. You write the change; it keeps the record." command="npm create fieldwork">
        A field journal for every deploy
      </Hero>
    </HeroGrid>
  );
}
```
<!-- /specimen -->

### `meta`

One to three small labels: status, version, date. Only a status label takes a dot, and it comes first. The page's own live state uses the signal dot; any other state uses its status tone.

<!-- specimen:meta -->
```tsx
import { Meta, Status } from "@hugocxl/components/react";

export default function Specimen() {
  return <Meta items={[<Status key="s" tone="success">Operational</Status>, <time key="d" dateTime="2026-10-05">5 October 2026</time>, "4 min read"]} />;
}
```
<!-- /specimen -->

### `page-section`

A numbered band of a home page: the mono index in the margin, the serif title and the muted lead with its key phrase in ink. Its children (cells, rows, figures) follow across the whole frame.

<!-- specimen:page-section -->
```tsx
import { PageSection } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <PageSection
      index="02 · Record"
      title="Nothing to set up."
      description={
        <>
          A release used to mean a changelog, a status page and a thread. Here <strong>one note does all three</strong>, and it stays where the work happened.
        </>
      }
    />
  );
}
```
<!-- /specimen -->

### `section`

A serif heading, then paragraphs, lists, code or a table, in the reading column. The lead section has no heading. Emphasis is the phrase in `ink`, never bold.

<!-- specimen:section -->
```tsx
import { Section } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Section heading="What is available">
      <p>
        Sessions, remote hosts and the command palette ship today. <strong>Sync arrives with the next release.</strong>
      </p>
      <ul>
        <li>Sessions survive restarts.</li>
        <li>Remote hosts connect over SSH.</li>
      </ul>
    </Section>
  );
}
```
<!-- /specimen -->

### `bento`

Square cells on 12 columns that share their hairlines. Each has a label, an optional tag (`meta`, with the signal for live), an optional stage and its words at the bottom. Fill every row.

<!-- specimen:bento -->
```tsx
import { BentoGrid, BentoTile } from "@hugocxl/components/react";
import { CollaborationVector } from "@hugocxl/vectors/react/collaboration";

export default function Specimen() {
  return (
    <BentoGrid>
      <BentoTile span={8} label="A release" title="“Persistent sessions shipped in 2.4.”" description="One note, written once, read in the changelog, the status page and the feed." />
      <BentoTile span={4} rows={2} label="The team" meta="Live" metaTone="accent" visual={<CollaborationVector />} description="Everyone sees the same record, as it is written." />
      <BentoTile span={4} label="Checks" title="Green before it ships." description="Every note links the checks that passed." />
      <BentoTile span={4} label="History" title="Every deploy, in order." description="Search back years by what changed." />
    </BentoGrid>
  );
}
```
<!-- /specimen -->

### `figure-wide`

One vector from `@hugocxl/vectors` in a square cell at 3:2, wider than the column, with its mono caption: `Fig. 01 / Name`. Add `pager` only when the figure cycles.

<!-- specimen:figure-wide -->
```tsx
import { Figure } from "@hugocxl/components/react";
import { ProductLaunchVector } from "@hugocxl/vectors/react/product-launch";

export default function Specimen() {
  return (
    <Figure caption="Fig. 01 / Product launch">
      <ProductLaunchVector />
    </Figure>
  );
}
```
<!-- /specimen -->

### `figure-grid`

Two to four vectors side by side in shared-border cells, each with a label, a serif name and one muted line.

<!-- specimen:figure-grid -->
```tsx
import { FigureGrid } from "@hugocxl/components/react";
import { CollaborationVector } from "@hugocxl/vectors/react/collaboration";
import { FastPerformanceVector } from "@hugocxl/vectors/react/fast-performance";
import { ModularDesignVector } from "@hugocxl/vectors/react/modular-design";

export default function Specimen() {
  return (
    <FigureGrid
      items={[
        { label: "Fig 0.1", media: <ModularDesignVector />, title: "Purpose-built", text: "Every part does one job." },
        { label: "Fig 0.2", media: <CollaborationVector />, title: "Shared by people and agents", text: "The same rules for both." },
        { label: "Fig 0.3", media: <FastPerformanceVector />, title: "Designed for speed", text: "Nothing waits on the page." },
      ]}
    />
  );
}
```
<!-- /specimen -->

### `index`

Rows between hairlines: a mono label (a date, a number, a kind), a serif name and one muted line. Changelogs, principles and feature lists that do not link anywhere.

<!-- specimen:index -->
```tsx
import { List } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <List
      items={[
        { label: "12 Nov 2026", title: "Persistent sessions", description: "Sessions survive restarts and reconnect where you left them." },
        { label: "28 Oct 2026", title: "Remote hosts", description: "Connect to any machine over SSH." },
      ]}
    />
  );
}
```
<!-- /specimen -->

### `links`

Numbered rows that go somewhere: the mono number, the serif name with its arrow, one muted line and a tag at the end. `prefix` numbers them as a section's points (`3.1`, `3.2`); `compact` stacks name and line inside a closer.

<!-- specimen:links -->
```tsx
import { LinkList } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <LinkList
      prefix="3"
      items={[
        { title: "Design system", description: "Tokens, type and page recipes.", href: "/design-system/", tag: "Stable", tone: "success" },
        { title: "Components", description: "Every block, live, with its code.", href: "/components/", tag: "React" },
        { title: "Sounds", description: "Recorded presses for every control.", href: "/sounds/", tag: "Live", tone: "accent" },
      ]}
    />
  );
}
```
<!-- /specimen -->

### `table`

Comparisons and specifications between hairlines. The first cell of a row is its header; figures are mono, tabular and aligned to the end. The table scrolls on its own on narrow screens.

<!-- specimen:table -->
```tsx
import { Table } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Table
      caption="Plans"
      columns={[{ label: "Plan" }, { label: "Seats", align: "end" }, { label: "Price", align: "end" }]}
      rows={[
        ["Personal", "1", "Free"],
        ["Team", "10", "$12"],
      ]}
    />
  );
}
```
<!-- /specimen -->

### `stats`

Figures people check at a glance: a serif number at title size over one muted line, in shared-border cells. Real numbers only.

<!-- specimen:stats -->
```tsx
import { Stats } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Stats
      items={[
        { value: "2,462", label: "Icons in three styles" },
        { value: "2,000", label: "Isometric illustrations" },
        { value: "55", label: "Recorded sounds" },
      ]}
    />
  );
}
```
<!-- /specimen -->

### `button`

Square, 14px sans, `target` tall. The one `primary` of a page is the white fill (ink fill in Paper); `secondary` is a hairline box in ink that turns `raised` on hover; `link` is ink words with a 4px-offset underline. When a button means "go", `arrow` adds the text `→` after the words. A page has one primary.

<!-- specimen:button -->
```tsx
import { Button, ButtonGroup } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <ButtonGroup>
      <Button arrow>Create account</Button>
      <Button variant="secondary">Read the docs</Button>
      <Button variant="link" href="/changelog">
        Changelog
      </Button>
    </ButtonGroup>
  );
}
```
<!-- /specimen -->

### `form`

Fields with a small muted label above, one muted help line below and the error in its place. Square, on `surface` with an `edge` border; focus turns the border `ink` and adds the ring. One primary button submits.

<!-- specimen:form -->
```tsx
import { Button, Stack, TextField } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Stack align="start">
      <TextField label="Email" type="email" placeholder="you@example.com" help="We only write when something ships." />
      <Button>Subscribe</Button>
    </Stack>
  );
}
```
<!-- /specimen -->

### `code`

A command or snippet in mono on `surface`, inside a hairline, with a mono Copy button at its top end that confirms the copy.

<!-- specimen:code -->
```tsx
import { CodeBlock } from "@hugocxl/components/react";

export default function Specimen() {
  return <CodeBlock code="npm install @hugocxl/design-system" />;
}
```
<!-- /specimen -->

### `command`

One shell command in a square hairline chip: the muted `$`, the command in mono ink, the blinking caret and an icon-only copy button. In the hero's row, in a cell, or alone where a page says how to start.

<!-- specimen:command -->
```tsx
import { Command } from "@hugocxl/components/react";

export default function Specimen() {
  return <Command command="npm i @hugocxl/design-system" />;
}
```
<!-- /specimen -->

### `subnav`

A library's own pages, on a second bar under the masthead: the library's name in serif ink, then its pages at the end, the current one in ink and underlined.

<!-- specimen:subnav -->
```tsx
import { Subnav } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Subnav
      name="Icons"
      href="/icons/"
      links={[
        { label: "Browse", href: "/icons/browse.html", current: true },
        { label: "Docs", href: "/icons/docs.html" },
      ]}
    />
  );
}
```
<!-- /specimen -->

### `closer`

A home page's last word before the footer: one short line set huge in serif with the blinking caret, then a muted quote and the credit. It may hold up to four compact links.

<!-- specimen:closer -->
```tsx
import { Closer } from "@hugocxl/components/react";

export default function Specimen() {
  return <Closer title="Write the first note" quote="“Ship it, then write it down.”" credit={<>Built by <a href="https://github.com/hugocxl">@hugocxl</a></>} />;
}
```
<!-- /specimen -->

### `footer`

A hairline, then small `muted` words at both ends, as wide as the frame. It is the last element on the page. On @hugocxl's own sites the footer is the same everywhere: `© <year> Hugo Corta` at the start, `GitHub` and `npm` at the end. It never lists projects or pages.

<!-- specimen:footer -->
```tsx
import { Footer } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Footer
      links={[{ label: "© 2026 Hugo Corta" }]}
      secondary={[
        { label: "GitHub", href: "https://github.com/hugocxl" },
        { label: "npm", href: "https://www.npmjs.com/~hugocxl" },
      ]}
    />
  );
}
```
<!-- /specimen -->

## Icons, vectors and sounds

The system is half of the signature; the other half is three companion libraries, and nothing else. [`@hugocxl/icons`](https://hugocxl.github.io/stack/icons/) label what people can do, [`@hugocxl/vectors`](https://hugocxl.github.io/stack/vectors/) illustrate what you mean and [`@hugocxl/sounds`](https://hugocxl.github.io/stack/sounds/) confirm what the hand did. Every home page has at least one figure and every control its sound. Icons and vectors draw in `currentColor`, so they follow the theme and never take the signal. Only an icon may take a color, from the [hues](#hues) or the [status roles](#status). No other icon set, illustration, emoji or interface sound may stand in for them.

```sh
npm install @hugocxl/design-system @hugocxl/icons @hugocxl/vectors @hugocxl/sounds
```

Import each one as a React component, one name at a time: `import { SearchIcon } from "@hugocxl/icons/react/search"` and `import { ProductLaunchVector } from "@hugocxl/vectors/react/product-launch"`. Components that take an icon (`icon`, `iconEnd`) size and color it for you.

### Icons

Use the **Stroke** style. An icon either goes before the words of a link, a button or a `meta` label, or it is the whole content of an icon button that has an `aria-label`. Give the SVG `class="ds-icon"` and `data-icon` with its name: it sizes to `1em`, takes the text color and keeps `space-2` before the words. Inside an icon button the gap is removed. Arrows that mean "go" are the text `→`, not an icon.

```html
<!-- Before words -->
<a href="/docs"><svg class="ds-icon" data-icon="book-open" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>Read the guide</a>

<!-- Alone, in an icon button -->
<button class="ds-theme" type="button" data-ds-theme aria-label="Switch theme"><svg class="ds-icon" data-icon="contrast" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></button>
```

| Place | Icon |
| --- | --- |
| Theme switch | `contrast` |
| Sound switch | `volume` while on, `volume-off` while off |
| Copy (code, command chip) | `copy` |
| Menu summary | `chevron-down` after the words |
| Pager | `arrow-left`, `arrow-right` |
| Search | `search` |
| External link | `arrow-up-right` |

- One icon per element. Before words it never replaces a word; alone it needs an `aria-label`.
- Never in headings, leads, body sentences or the footer. Icons carry `aria-hidden="true"`.
- Never in the signal color, and never draw ◐ or other symbols as text instead.

### Colored icons

An icon takes a color only when the color carries meaning: `data-color="<hue>"` marks what a thing is (a language, a tool, a file type), and `data-status="<role>"` marks a state before the words that name it (`circle-check` for `success`, `triangle-alert` for `warning`, `circle-x` for `error`, `circle-info` for `info`). Action icons are never colored, and the words beside a colored icon always say what it means.

```html
<td><svg class="ds-icon" data-icon="folder" data-color="yellow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>components</td>
```

### Vectors

Every figure is a vector from `@hugocxl/vectors`, drawn in ink at its own 4:3 proportions, in a `figure-wide`, a `figure-grid` or a cell's stage. Inline the SVG with `class="ds-vector"` and `data-vector` with its name.

```html
<figure class="ds-wide">
  <div class="ds-media"><svg class="ds-vector" data-vector="modular-design" viewBox="0 0 480 360" role="img" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round"><title>Modular design</title><!-- paths from @hugocxl/vectors --></svg></div>
  <figcaption class="ds-caption"><span class="ds-label">Fig. 02 / Modular design</span></figcaption>
</figure>
```

- Choose a vector for what it means. The [vectors browser](https://hugocxl.github.io/stack/vectors/browse.html) lists all 2,000 by use case. Name it in the caption.
- Keep the SVG's `title` and `desc`: they are its accessible name.
- Use an `<img>` only for a screenshot of the product itself.
- Never crop a vector or color it.

### Sounds

Every control sounds like the thing it is: real recordings from `@hugocxl/sounds`, the press on `pointerdown` and the release on `pointerup`. Wire it once at the root; the masthead's `sound` switch turns them all off and remembers the choice under `ds-sound`. Static pages can load `system/sounds.js` for the same map.

| Control | Sound | When |
| --- | --- | --- |
| Button | `hi75-medium` | Press and release |
| Copy, form submit | `uhk-soft` | Press and release |
| Pager, tabs | `hi75-knob` | Press and release |
| Theme switch, sound switch | `guitar-toggle-on`, `guitar-toggle-off` | The new state, on click |
| Form feedback | `tonal-on`, `synth-on`, `tonal-off` | `data-status` becomes `success`, `warning` or `error` |

- Sound confirms what the hand did. Never hover, scroll, page load or timers.
- Sound never carries information alone. Links that navigate stay silent.
- Use `data-sound` only to pick a recording that fits the object better, from the `@hugocxl/sounds` catalog.

## Accessibility

- **Contrast.** Text reaches 4.5:1: `ink` and `muted` do on `canvas` and `surface` in both themes (`muted` on the Night canvas is 5.6:1). `faint` is decoration only, never text; placeholders and the `$` prompt use `muted`. Words in the signal use `accent-text`.
- **Focus.** Every interactive element shows a 2px `ring` outline with a 2px offset on `:focus-visible`. Never remove it.
- **Targets.** Controls are at least 36px tall; icon buttons and the command chip's copy button extend their hit area to 44px.
- **Status in words.** A dot or a hue is never the only carrier of meaning.
- **Motion.** Everything works and is visible with reduced motion and without JavaScript: the caret and the field hold still, nothing settles.
- **Names.** Every icon button has an `aria-label`, every field a visible label, every image `alt` text and every vector its `title`. Decorative glyph fields and carets are `aria-hidden`.

## Do's and Don'ts

### Always

- Import `@hugocxl/components/styles.css` once and put `themeScript` in the head.
- Set `class="ds"` on the body; leave Night as the default and let the reader choose Paper.
- Follow the recipe's component order. Build every block with its component from `@hugocxl/components`; never hand-write its markup or styles.
- Use serif for what the page says, sans for how to use it, mono for labels and code.
- Number a home's sections in mono, `01 · Name`, and give each a serif title and a muted lead with its key phrase in ink.
- Write in sentence case. Keep the display line short, one sentence.
- Check the page at 320, 760, 820, 821 and 1440px wide, in Night and Paper, with reduced motion on and off.

### Never

- Never add a color, font, size, weight, radius or spacing value that is not a token.
- Never set serif or sans text in any weight but 400, and never fake bold or italic. Emphasis is ink.
- Never use the signal outside its places (a live dot, a speaker's name, the current tick, an instrument's live mark, a chart's focus), never as a fill, and never to mean "clickable".
- Never round a corner, except dots, switches, radios and avatars.
- Never separate with shadows or gaps where a hairline will do, or leave gaps between bento cells.
- Never use a hue or status color on anything but an icon, a dot or a data mark.
- Never set text at display size outside the hero and the closer.
- Never place two primary buttons on one page, or draw "go" arrows as icons.
- Never use blur outside the bars, gradients anywhere, emoji, stock photography, or icons, illustrations and sounds from outside the stack.
- Never hide content behind an animation that only JavaScript can undo.
- Never invent copy, links, numbers, quotes or logos the brief does not supply. If a required input is missing, ask for it.

### Brief an agent

Give the agent this file at a pinned commit and a page plan. A page plan is JSON that validates against `system/plan.schema.json`. It names the recipe and lists the blocks in order, with every slot filled. Validate the plan, check its sequence against the recipe, and then render each block with its component. The model's freedom stays in the plan, so the same plan and revision always produce the same page.

```json
{
  "designRevision": "<design-system commit SHA>",
  "recipe": "changelog",
  "layout": "plain",
  "blocks": [
    { "component": "masthead", "wordmark": "Fieldwork", "links": [{ "label": "Docs", "href": "/docs" }] },
    { "component": "title", "heading": "Changelog", "byline": "What shipped, newest first" },
    { "component": "index", "items": [
      { "label": "12 Nov 2026", "datetime": "2026-11-12", "title": "Persistent sessions", "text": "Sessions survive restarts." }
    ] },
    { "component": "footer", "start": [], "end": [{ "label": "GitHub", "href": "https://github.com/hugocxl" }, { "label": "npm", "href": "https://www.npmjs.com/~hugocxl" }] }
  ]
}
```

### Verify

`pnpm test` lints this file and checks that its component code matches the specimens and that the token exports match `system/ds.css`; the stack website's tests run in a browser on the reference page and every library page: computed tokens in both themes, frame geometry at 320, 760, 820, 821 and 1440px, keyboard behavior and an axe WCAG 2.2 AA scan. For a generated page, check the same things plus the recipe order. To compare screenshots, fix the browser, viewport, scale, theme, locale and motion settings, and wait for fonts and figures to load.
