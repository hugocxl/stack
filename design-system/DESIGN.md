---
version: alpha
name: Design system
description: "The personal design system of @hugocxl, built on an Apple and suiss.app/ui foundation: true white and true black canvases, quiet borderless bento surfaces, warm Orange primary actions, Allo typography, pill controls, full-width procedural hero grids, and icons, vectors and sounds from the @hugocxl stack."
colors:
  primary: "#c2410c"
  light:
    canvas: "#ffffff"
    ink: "#1d1d1f"
    muted: "#6e6e73"
    faint: "#86868b"
    rule: "#d2d2d7"
    surface: "#f5f5f7"
    edge: "#f5f5f7"
    accent: "#ea580c"
    accent-text: "#c2410c"
    action: "#c2410c"
    on-action: "#ffffff"
    secondary: "#0000000a"
    hover: "#0000000f"
    material: "#ffffffcc"
    elevated: "#ffffff"
    red: "#d70015"
    orange: "#c93400"
    yellow: "#8f6400"
    green: "#248a3d"
    blue: "#0071e3"
    purple: "#8944ab"
    barney: "#9b42cc"
    cranberry: "#d30f45"
    teal: "#248a3d"
    sky: "#0071e3"
    violet: "#8944ab"
    pink: "#d30f45"
    brown: "#c93400"
    success: "#248a3d"
    warning: "#8f6400"
    error: "#d70015"
    destructive: "#d70015"
    info: "#0071e3"
    neutral: "#6e6e73"
  dark:
    canvas: "#000000"
    ink: "#f5f5f7"
    muted: "#86868b"
    faint: "#6e6e73"
    rule: "#262628"
    surface: "#141415"
    edge: "#141415"
    accent: "#ff6b2b"
    accent-text: "#ff7a3d"
    action: "#ff6b2b"
    on-action: "#000000"
    secondary: "#ffffff14"
    hover: "#ffffff1a"
    material: "#000000cc"
    elevated: "#1c1c1e"
    red: "#ff453a"
    orange: "#ff9f0a"
    yellow: "#ffd60a"
    green: "#30d158"
    blue: "#0a84ff"
    purple: "#bf5af2"
    barney: "#da8fff"
    cranberry: "#ff375f"
    teal: "#30d158"
    sky: "#0a84ff"
    violet: "#bf5af2"
    pink: "#ff375f"
    brown: "#ff9f0a"
    success: "#30d158"
    warning: "#ffd60a"
    error: "#ff453a"
    destructive: "#ff453a"
    info: "#0a84ff"
    neutral: "#86868b"
typography:
  display:
    fontFamily: Allo
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: -0.032em
  title:
    fontFamily: Allo
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: -0.025em
  lead:
    fontFamily: Allo
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.45
  reading:
    fontFamily: Allo
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
  heading:
    fontFamily: Allo
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.28
    letterSpacing: -0.015em
  small:
    fontFamily: Allo
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
  control:
    fontFamily: Allo
    fontSize: 15px
    fontWeight: 500
  nav:
    fontFamily: Allo
    fontSize: 13px
    fontWeight: 500
  label:
    fontFamily: Allo
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
  code:
    fontFamily: Allo
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.65
  wordmark:
    fontFamily: Allo
    fontSize: 15px
    fontWeight: 700
    letterSpacing: -0.03em
rounded:
  control: 999px
  field: 10px
  media: 18px
  bento: 20px
  pill: 999px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 20px
  space-6: 32px
  space-7: 40px
  space-8: 56px
  space-9: 80px
  space-10: 128px
  paragraph: 16px
  section: 56px
  figure: 40px
  target: 40px
  measure: 44rem
  wide: 56rem
  showcase: 75rem
components:
  button:
    backgroundColor: "{colors.light.action}"
    textColor: "{colors.light.on-action}"
    typography: "{typography.control}"
    rounded: "{rounded.control}"
    height: "{spacing.target}"
    padding: "{spacing.space-4}"
  button-dark:
    backgroundColor: "{colors.dark.action}"
    textColor: "{colors.dark.on-action}"
    typography: "{typography.control}"
    rounded: "{rounded.control}"
  media:
    backgroundColor: "{colors.light.surface}"
    rounded: "{rounded.media}"
  media-dark:
    backgroundColor: "{colors.dark.surface}"
    rounded: "{rounded.media}"
  code:
    backgroundColor: "{colors.light.surface}"
    textColor: "{colors.light.ink}"
    typography: "{typography.code}"
    rounded: "{rounded.media}"
  label:
    textColor: "{colors.light.muted}"
    typography: "{typography.label}"
  label-dark:
    textColor: "{colors.dark.muted}"
    typography: "{typography.label}"
  status-dot:
    backgroundColor: "{colors.light.accent}"
    rounded: "{rounded.pill}"
  status-dot-dark:
    backgroundColor: "{colors.dark.accent}"
    rounded: "{rounded.pill}"
  status-dot-success:
    backgroundColor: "{colors.light.success}"
    rounded: "{rounded.pill}"
  status-dot-warning:
    backgroundColor: "{colors.light.warning}"
    rounded: "{rounded.pill}"
  status-dot-error:
    backgroundColor: "{colors.light.error}"
    rounded: "{rounded.pill}"
  status-dot-info:
    backgroundColor: "{colors.light.info}"
    rounded: "{rounded.pill}"
  hero-accent:
    textColor: "{colors.light.accent-text}"
    typography: "{typography.display}"
  hero-accent-dark:
    textColor: "{colors.dark.accent-text}"
    typography: "{typography.display}"
  page:
    backgroundColor: "{colors.light.canvas}"
    textColor: "{colors.light.ink}"
    typography: "{typography.reading}"
  page-dark:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.ink}"
    typography: "{typography.reading}"
  hero-eyebrow:
    typography: "{typography.lead}"
  bar:
    backgroundColor: "{colors.light.material}"
    textColor: "{colors.light.muted}"
    typography: "{typography.nav}"
  bar-dark:
    backgroundColor: "{colors.dark.material}"
    textColor: "{colors.dark.muted}"
    typography: "{typography.nav}"
  menu:
    backgroundColor: "{colors.light.elevated}"
    rounded: "{rounded.media}"
  menu-dark:
    backgroundColor: "{colors.dark.elevated}"
    rounded: "{rounded.media}"
  tile:
    backgroundColor: "{colors.light.surface}"
    rounded: "{rounded.media}"
  card-edge:
    backgroundColor: "{colors.light.edge}"
  card-edge-dark:
    backgroundColor: "{colors.dark.edge}"
  tile-dark:
    backgroundColor: "{colors.dark.surface}"
    rounded: "{rounded.media}"
  hairline:
    backgroundColor: "{colors.light.rule}"
  hairline-dark:
    backgroundColor: "{colors.dark.rule}"
  placeholder:
    textColor: "{colors.light.faint}"
    typography: "{typography.reading}"
  placeholder-dark:
    textColor: "{colors.dark.faint}"
    typography: "{typography.reading}"
---
## Overview

This is the personal design system of @hugocxl: the signature shared by every @hugocxl project, so each one reads as part of the same body of work. The brand behind it, engineering, technology and personal growth told in a modern, minimal voice, is defined in [`@hugocxl/brand`](https://hugocxl.github.io/stack/brand/); this file is how that brand looks, reads and sounds.

The foundation is Apple's product pages and [suiss.app/ui](https://suiss.app/ui): a true white page (true black in dark mode), quiet borderless `surface` tiles on a 12px bento gap, Allo type at Apple's sizes, pill controls and one warm orange accent. Every library home opens with a procedural grid hero and continues in numbered sections, `(01) Label` beside a large headline whose second sentence is muted, and ends with a closer band before the footer.

This file and [index.html](index.html) define the system completely. Anything not described here is not part of the system. When you build a page:

1. Pick a recipe from [Page recipes](#page-recipes). The recipe sets the layout and the order of components.
2. For each block, copy the component markup from [Components](#components) exactly. Change only text, links, vector and icon names and IDs.
3. Check the result against [Do's and Don'ts](#dos-and-donts).

Files: `system/ds.css` (all styles), `system/theme.js` (theme, loaded in the head), `system/ds.js` (copy buttons, loaded as a module), `system/sounds.js` (the sound of every control, loaded as a module; see [Sound](#sounds)), `system/fonts/`, `system/images/gray-folds.png` (field texture) and `system/plan.schema.json` (page plan schema). They ship together in the npm package `@hugocxl/design-system`. The package also ships the tokens alone for other stacks, generated from `system/ds.css`: `@hugocxl/design-system/tailwind` (Tailwind v4), `/tailwind-preset` (Tailwind v3), `/tokens.css` and `/fonts.css` (plain CSS), `pkg:@hugocxl/design-system/scss` (Sass) and `/tokens` or `/tokens.json` (JavaScript). In Tailwind, use the token utilities (`bg-canvas`, `text-ink`, `text-reading`, `p-space-5`, `rounded-media`, `max-w-measure`) and never Tailwind's default palette, sizes or radii. Figures come from [`@hugocxl/vectors`](#vectors), icons from [`@hugocxl/icons`](#icons) and sounds from [`@hugocxl/sounds`](#sounds); no other artwork or audio is part of the system.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Page title</title>
  <link rel="stylesheet" href="system/ds.css">
  <script src="system/theme.js"></script>
  <script type="module" src="system/ds.js"></script>
  <script type="importmap">{ "imports": { "@hugocxl/sounds": "/node_modules/@hugocxl/sounds/dist/index.js" } }</script>
  <script type="module" src="system/sounds.js"></script>
</head>
<body class="ds" data-layout="plain">
  <!-- masthead -->
  <main>
    <article class="ds-column ds-opening">
      <!-- hero or title, meta, sections, figures, form … in recipe order -->
    </article>
  </main>
  <!-- footer -->
</body>
</html>
```

## Colors

An Apple neutral palette with one warm orange accent. Use colors only through these roles. The CSS custom property is `--ds-<role>`, and each one switches with `data-theme` on `<html>`.

| Role | Light | Dark | Use |
| --- | --- | --- | --- |
| `canvas` | `#ffffff` | `#000000` | Page background |
| `ink` | `#1d1d1f` | `#f5f5f7` | Text, titles, icons |
| `muted` | `#6e6e73` | `#86868b` | Bylines, labels, nav links, subheads, supporting sentences |
| `faint` | `#86868b` | `#6e6e73` | Placeholder text only |
| `rule` | `#d2d2d7` | `#262628` | Hairlines between rows, sections and panes |
| `surface` | `#f5f5f7` | `#141415` | Tiles, figures, code, fields, the closer band |
| `edge` | `#f5f5f7` | `#141415` | The edge of a surface; the same as surface, so tiles stay borderless |
| `accent` | `#ea580c` | `#ff6b2b` | The status dot (`.ds-dot`), annotation leaders, the focus ring, a focused field |
| `accent-text` | `#c2410c` | `#ff7a3d` | One hero phrase (`.ds-accent`) and annotations (`.ds-note`) |
| `action` | `#c2410c` | `#ff6b2b` | The one filled button |
| `on-action` | `#ffffff` | `#000000` | Words on the filled button |
| `material` | `#ffffffcc` | `#000000cc` | The fixed nav bars, blurred over the page |
| `elevated` | `#ffffff` | `#1c1c1e` | Menus, dialogs and popovers |

Text in the accent uses the deeper `accent-text`, because `accent` on white is for marks, not words. The filled button uses `action`, the deepest of the three, so its words in `on-action` reach 4.5:1.

**Orange points at things.** The accent marks what the author wants you to look at, and nothing else: one `.ds-accent` phrase of two or three words at the end of the hero headline, one `.ds-dot` before a status label in `meta`, annotations on figures (`.ds-note`), the keyboard focus ring and a faint glow at the top of the page. It never means "clickable": links and both buttons are ink. Never color body text, headings, backgrounds, rules or figures with it, and use at most three annotations per figure.

### Hues

Eight hues color marks: [colored icons](#colored-icons) and status dots. They are Apple's system colors, tuned so every hue reaches 3:1, the WCAG minimum for non-text marks, on both `canvas` and `surface` in both themes.

| Hue | Light | Dark | For example |
| --- | --- | --- | --- |
| `red` | `#d70015` | `#ff453a` | npm, Ruby, YAML, errors |
| `orange` | `#c93400` | `#ff9f0a` | HTML, Rust, Swift, RSS |
| `yellow` | `#8f6400` | `#ffd60a` | JavaScript, folders, archives, warnings |
| `green` | `#248a3d` | `#30d158` | Shell, tables, Vue, success |
| `blue` | `#0071e3` | `#0a84ff` | TypeScript, Go, React, Docker, information |
| `purple` | `#8944ab` | `#bf5af2` | CSS, ESLint, WebAssembly |
| `barney` | `#9b42cc` | `#da8fff` | Vite, Astro, fonts, MCP |
| `cranberry` | `#d30f45` | `#ff375f` | GraphQL, Sass, images |

The earlier hue names still resolve, so icons colored before keep a color: `teal` is green, `sky` is blue, `violet` is purple, `pink` is cranberry and `brown` is orange. Use the eight names in new work.

Grey is not a hue: an uncolored icon takes the text color, and `neutral` covers the grey status.

- Hues color marks only: an icon (`.ds-icon`) or a dot (`.ds-dot`). Never text, links, buttons, backgrounds, rules, figures or vectors.
- A hue names a kind of thing, the same one everywhere: a language, a tool, a file type or a brand. Never pick a hue for decoration or variety.
- The hues are not the accent. `blue` is a file-type and `info` color, and it never replaces `accent`.

### Status

Five roles give a hue a meaning. Each is an alias, `--ds-<role>`, so it follows the theme.

| Role | Hue | Light | Dark | Means |
| --- | --- | --- | --- | --- |
| `success` | `green` | `#248a3d` | `#30d158` | Done, live, passing, confirmed |
| `warning` | `yellow` | `#8f6400` | `#ffd60a` | Needs attention soon but still works |
| `error` | `red` | `#d70015` | `#ff453a` | Failed, down, invalid, blocked |
| `info` | `blue` | `#0071e3` | `#0a84ff` | Scheduled, planned, worth knowing |
| `neutral` | `muted` | `#6e6e73` | `#86868b` | Inactive: draft, paused, archived |

Set `data-status` on a `.ds-dot`, a `.ds-icon` or the form's `.ds-feedback` and it takes the role's color. A `.ds-dot` without `data-status` stays the accent.

| Status label | Role | Mark |
| --- | --- | --- |
| Live, Stable, Operational, Shipped, Paid, Sent | `success` | dot, or `circle-check` |
| Degraded, Deprecated, Expiring, Limited | `warning` | dot, or `triangle-alert` |
| Down, Failed, Removed, Overdue, Invalid | `error` | dot, or `circle-x` |
| Planned, Scheduled, Maintenance, Preview | `info` | dot, or `circle-info` |
| Draft, Paused, Archived, Unlisted | `neutral` | dot |
| Beta, New (the page's own status in `meta`) | accent | `.ds-dot` without `data-status` |

- Color never carries a status alone. The words always name it, and the dot or icon goes before them.
- Status text stays `ink`, or `muted` where the component already uses it. Only the mark takes the color.
- One status per element and one mark per status: a dot or an icon, never both.
- A status mark goes where a status label goes: a `meta` label, an `index` label, a table cell or the form feedback line.

## Typography

[Allo](https://allo.joshpuckett.me) for every word, code included: the system has no monospace face. It is bundled as a variable WOFF2 file under the SIL Open Font License. Allo is drawn from Inter, the face Luma falls back to; the system fixes its roundness at 25 and keeps its weight and optical size variable. Code is set in Allo with tabular, slashed figures so columns of numbers still line up. Sizes are Luma's, fixed rather than fluid. Use three weights: 400 for reading and labels, 500 for controls, navigation and the eyebrow, and 600 for the display, titles, headings, card titles and `<strong>`. The wordmark alone uses 700.

| Style | Size | Weight | Line height | Tracking | Use |
| --- | --- | --- | --- | --- | --- |
| display | `clamp(2.25rem, 1.5rem + 3vw, 3.5rem)` (36–56px) | 600 | 1.05 | −0.025em | The hero headline only. The largest text on any page. |
| title | 32px | 600 | 1.15 | −0.02em | `title` |
| lead | 18px | 400, muted | 1.45 | 0 | The byline, the hero's eyebrow (500) and subhead |
| heading | 20px | 600 | 1.3 | −0.01em | Section `h2`; item `h3` at reading size, 600 |
| reading | 16px | 400 | 1.5 | 0 | Body text |
| small | 14px | 400 | 1.45 | 0 | Card text, table cells, help, feedback, annotations |
| control | 15px | 500 | 1 | 0 | Buttons |
| nav | 14px | 500 | — | 0 | Nav bar links |
| label | 14px, tabular figures | 400, muted | 1.4 | 0 | Dates, versions, figure captions, table headings, the footer |
| code | 14px, tabular and slashed figures | 400 | 1.6 | 0 | Code blocks and inline code |

Supporting sentences follow the main thought in the same paragraph, wrapped in `<span class="ds-muted">`. Write in sentence case.

## Layout

Set the layout with `data-layout` on `<body class="ds">`. There are two layouts:

- **`plain`** is the default for every page, home included. The column is centered, and the hero, wide figures and tiles are centered on it. Nothing sits beside the content.
- **`field`** is an optional signature for a personal home page, such as hugocxl.me, and nowhere else. The column and the hero align to the left gutter and a fixed textured panel fills the right side at `clamp(30vw, 100vw − 2 × gutter − 47.6rem, 40vw)`, inset 12px with the media radius. At 760px and below the field becomes a 12px strip. Never use it on product, library or documentation sites.

The column (`.ds-column`) is 44rem (704px). Wide figures (`.ds-wide`) extend to `min(main width, 56rem)`, and the showcase (`.ds-showcase`) that holds a library home's sections, bento tiles and closer is 75rem. The nav bars are 44px tall, and their items line up with the showcase edge on wide screens. The gutter is `clamp(1rem, 4vw, 2rem)`. The opening padding is `clamp(40px, 6vw, 80px)`.

Use only these ten spacing steps:

| Token | Value | Role |
| --- | --- | --- |
| `space-1` | 4px | — |
| `space-2` | 8px | List items, label gaps, title to byline, button gaps |
| `space-3` | 12px | Table cell padding, gaps between buttons |
| `space-4` | 16px | Between paragraphs, between tiles, section heading to text |
| `space-5` | 20px | Card padding, title to meta |
| `space-6` | 32px | Hero to actions |
| `space-7` | 40px | Around wide figures, meta to lead, form top |
| `space-8` | 56px | Between sections, hero to its figure |
| `space-9` | 80px | Above the footer |
| `space-10` | 128px | — |

### Page recipes

A recipe fixes the layout and the component order. `?` means optional, `+` one or more, `*` zero or more and `|` one of. The first `section` after `title` or `meta` has no heading and acts as the lead. Leave out an optional component when the brief has no content for it.

| Recipe | Layout | Sequence |
| --- | --- | --- |
| `home` | plain (field on a personal site) | `masthead subnav? hero (figure-wide \| figure-grid) (section \| figure-wide \| figure-grid \| stats \| links)* form? closer? footer` |
| `article` | plain | `masthead title meta section figure-wide? section+ form? footer` |
| `docs` | plain | `masthead subnav? title meta? section (section \| figure-wide)* footer` |
| `changelog` | plain | `masthead title section? index footer` |
| `pricing` | plain | `masthead title section index table? section* button footer` |
| `contact` | plain | `masthead title section form footer` |

`masthead` goes before `<main>` and `footer` after it. All other components go inside `<article class="ds-column ds-opening">`, in order. The example home page in [index.html](index.html#recipes) is the reference output.

## Product interfaces

Pages are read; product interfaces are worked in. A tool such as an editor, a console or an inspector keeps every token, role and rule above and adds what long sessions with a pointer need. The [`@hugocxl/components`](https://hugocxl.github.io/stack/components/) library builds all of it for SwiftUI; set `.dsDensity(.compact)` at the root of a desktop tool.

### Density

Two densities set the same system at two sizes. Never mix them in one window.

| Density | Reading | Small | Label | Title | Control | Target | For |
| --- | --- | --- | --- | --- | --- | --- | --- |
| regular | 17pt (16px web) | 0.8× | 13px | 1.4× | 16 | 44 | Pages, documents and touch screens |
| compact | 13pt | 11pt | 10pt | 17pt | 13 | 28 | Pointer-driven desktop tools |

**One text size.** Product interfaces set everything at the reading size: body, controls, field values, property labels, help, labels and figures. Styles differ by face, weight, case and tone, never by size. Two exceptions, each with a reason: the title, once per screen, and display figures read at a distance on a screen or a readout. A smaller or larger size anywhere else needs the same kind of reason, written down.

**One spacing unit.** A product interface is laid out on one unit: `space-4` (16pt) regular, `space-3` (12pt) compact. Every padding, margin and gap between elements is the unit: a cell's padding, the gap between a label and its control, between controls in a row, between a title and its tools. Rows and sections add nothing between them; they meet on a hairline. Smaller steps live only inside a component, such as the gap between an icon and its words.

**Control height.** Every single-line control is exactly the control height, the target: 44pt regular, 28pt compact. That covers buttons, icon buttons, selects, text and search fields, menu triggers, segmented controls, slider tracks, the rows of switches, checkboxes and radios, a rack's tab and the readout of a transport. Never make a control taller or shorter, so any row of mixed controls lines up. Only content grows: a multiline field, a row with a description, a key that shows a picture.

### Workspace

A product window is one canvas divided into panes, like an instrument panel.

- **Panes** fill the window edge to edge. They have no corners, no fill of their own, no gap and no shadow. One `rule` hairline divides neighbours.
- **Cartesian grid.** Everything inside a pane is split by a grid of bordered cells, like a camera's settings screen. Hairlines run edge to edge between rows and columns and meet the pane's edges. Each cell is padded by the unit and carries its label top-left, with its content one unit below. A cell takes the whole row unless it spans fewer columns; the last cell of a row stretches to its end, so every row is whole. No gutters: spacing lives inside cells.
- **Section.** Every group of settings is the same section: a three-column grid whose first row is the header cell (the name in ink, its reset and power tools at the trailing end), then one cell per parameter. Knobs take one column each, three to a row; selects, fields, key grids, switches and notes take the row. A sub-group is a label cell across the row. Sections follow one another with no space between them. The same section serves inspectors, settings and dialogs: never invent a different one.
- **Pane header**: an optional muted icon, the pane's name as a `label`, and its tools at the trailing end, over a hairline. A pane's name is never a title.
- **Toolbar**: one row above the workspace with leading, centered and trailing groups of ghost icon buttons, divided by short hairlines, over a hairline. The window's one filled button lives here or in a dialog.
- **Inspector**: a stack of sections. A property row in a grid becomes a cell, its label top-left and its control below. Controls hide their own label; the cell names them.
- **Empty pane**: a vector from `@hugocxl/vectors`, a heading, one muted sentence and the action that fills it, left aligned.
- **Media viewers** that people judge color in keep a fixed dark neutral surround in both themes instead of `surface`. Words and marks drawn over that surround use the dark theme's tokens.

### States

| State | Mark |
| --- | --- |
| Hover | `surface` behind the control or row |
| Selected row | `surface` behind, words and icon in `ink` |
| Open pane, toggle on | The cap stays pressed into its well, words and icon in `ink` |
| Pressed | The cap sinks: no rest shadow, the inner shadow |
| Focus | 2px `accent` outline with a 3px offset |
| Disabled | 40% opacity |
| Destructive action | words in `error` on a hairline button; never the filled button |

Selection and on states never use the accent.

### Instruments

The accent marks the live position of an instrument, one mark per instrument: the slider's pointer, the knob's dot, a timeline's playhead, a recording light. It does not count toward the page's accent budget, and it never fills, labels or selects anything.

Sliders that change a document group a whole gesture (drag, reset or typed value) into one undo step. Double-clicking the track resets to the default; double-clicking the reading types an exact value.

**Knobs first.** Every continuous numeric parameter is a knob: amounts, levels, times, ratios, frequencies. A knob in a grid cell shows its name top-left, the dial centred below and its reading under the dial. Sliders stay for scrubbing time or position along a line; faders only where a level is ridden live.

Instruments come from hardware and audio plugins:

- **Knob**: a disc in a ring of ticks, or in a hairline arc drawn over in ink up to the value. Centered knobs grow both ways from twelve o'clock for values around zero. Drag up or right to turn, double-click to reset, double-click the reading to type.
- **Fader**: upright, as on a console, for levels people ride: a well that fills with ink from the bottom. A vertical LED meter may stand beside it to show a live level.
- **Slider**: a hairline track drawn over in ink up to a small round thumb, for a value inside a property row.
- **Meter**: LED segments in an inset strip, horizontal or upright, lit in the accent or a status tone.
- **Rack**: a hairline frame that holds the instruments of one processor, named in a notch cut into its top edge. With pages, the tab steps through them and dots show where you are. Racks hold instruments only and never nest.

### Displays

What an instrument shows is drawn apart from what you touch.

- **Screen**: an LCD. Dark glass in a well, in both themes, with its type and marks lit in the accent. Labels are dim, values lit. Mode tabs run along its top, the picked one lit. Levels over time are columns of LED segments. Screens show live readouts, levels and status, never forms.
- **Data table**: a light well of rows in tabular figures under a header and a dashed rule. The row the instrument is on (playing, rendering, focused) is lit in the accent between two dashes, like a cursor.
- **Drum**: a select for an ordered list, like a hardware roller. A short column of options fades away from the picked one, which is lit between two accent marks. Drag, scroll or click a neighbour to turn it.
- **LEDs**: a hardware selector may show a dot under each position, lit under the picked one.

On a screen, in a data table and on a drum, the accent is the light of the display, the same way it is the live mark of an instrument.

### Editorial

Product sheets and the quieter parts of an app take after a printed product catalogue:

- **Space first.** Let a section breathe: `space-8` between sections, one idea each, the figure or product on `surface` with nothing else around it.
- **Eyebrows.** A section may open with a short `muted` label, an icon before it, spaced at 0.1em, above a one-line title.
- **Specifications.** Facts people check are a spec list: a `muted` label beside its value, one fact per row, between hairlines. Never a paragraph of figures.
- **Features.** Two to four features read across in a row: an icon, a short name in 600, one muted sentence.

### Data marks

Items people read by kind at a glance, such as clips in a timeline, tracks or chart series, are data marks: `surface` with the kind's hue at 16% over it and a 1px edge of the hue. This is the only place a hue tints a fill. The words on a mark stay `ink` and say what it is; selection is a 2px `ink` edge. The same kind keeps the same hue everywhere.

### Sound

Product interfaces use the same roles as pages (see [Sound](#sounds)) and add the rest of the [`@hugocxl/sounds`](https://hugocxl.github.io/stack/sounds/) pairings: `guitar-toggle-on` and `guitar-toggle-off` for a switch or checkbox, `hi75-knob` for a detent, segment, tab or slider step, `lock-open` and `lock-closed` for a dialog, menu or popover, and `tonal-on`, `synth-on` or `tonal-off` for the result of an action. Sound never carries information alone, never plays for hover or anything people did not do, and people can always turn it off.

## Elevation & Depth

Pages are flat: group content with space, `rule` hairlines and borderless `surface` tiles, never with shadows or gradients. Only the fixed nav bars are translucent and blurred, and only menus and dialogs float, on `elevated` with the lift shadow. Controls are quietly physical, after minimal audio plugins: a pale chassis, controls drawn in hairlines and ink that sit a hair above it, and almost no colour.

### Material

| Part | What it is | How it is drawn |
| --- | --- | --- |
| Chassis | `canvas`, the body everything is built on | Flat. Panes, sections and text sit on it. |
| Cap | Something you touch: a button, an icon button, a knob, a slider thumb, a switch knob, the picked segment, a select | A hair above: `plate` fill, a hairline and one soft shadow |
| Well | Something that holds a value: a text field, a fader, a switch or segmented track, a meter, a checkbox | A shade below: `well` fill and a hairline, no shadow |
| Screen | Media and data people look into: a viewer, a timeline, a graph | Flat, edge to edge, no padding or radius in a product interface |

| Token | Light | Dark |
| --- | --- | --- |
| `plate` | `#fcfcfb` | `#1f1f1f` |
| `well` | `#efefee` | `#171717` |
| Rest shadow (under a cap) | black at 6%, 3px blur, 1px down | black at 35%, 3px blur, 1px down |
| Lift (dialogs and menus) | black at 10%, 24px blur, 12px down | black at 45%, 24px blur, 12px down |

- **Restraint.** One soft shadow under a cap, a hairline around everything. No sheen, no highlights, no inner shadows, no gradients, no glow.
- **Pressing sinks.** A pressed cap loses its shadow and takes the well's shade. A toggle that is on, and a toolbar button whose pane is open, stay pressed in.
- **Caps are small.** Only controls sit up. Never raise a pane, a section, text or a figure.
- **Instruments are drawn in ink**: a knob's arc and pointer, a slider's track, a fader's bar. The accent lights only what is live: the playhead, recording, a lit screen, an LED.

## Shapes

Radii, as on Apple's pages: a full pill for buttons, icon buttons, chips and the pager, 10px for fields, 18px for figures, code and cards, and 20px for bento tiles and the closer. Hairlines are 1px `rule`. Interactive targets are at least 40 × 40px. Focus is a 2px `accent` outline with a 2px offset.

## Components

These seventeen components make up the whole vocabulary. Each markup block below is copied from the live specimen in `index.html` by `pnpm run sync`, so it is exactly what the reference renders. Keep every class and attribute.

### `masthead`

The stack bar, fixed at the top: 44px tall, on `material` with a 20px blur, so the page reads through it as it scrolls under, its items lined up with the showcase edge. A `rule` hairline appears under it once the page has scrolled; `system/ds.js` sets `data-scrolled`. The wordmark goes home. Then a `nav` of the stack's libraries, each an icon from `@hugocxl/icons` before its words, 13px medium in `muted`, `ink` on hover and when current (`aria-current="page"`); below 920px only the icons show. A site with more items than fit puts them in a **menu**, a `<details class="ds-menu">` whose summary reads like an item with `chevron-down` after its words, and whose panel is an `elevated` card with the lift shadow. At the end of the bar: one page link, the sound switch with the `volume` and `volume-off` icons and the theme button with the `contrast` icon. It is the first element in the body. Leave out the sound switch only on a page that does not load `system/sounds.js`. A library with pages of its own adds the **local nav** (`<nav class="ds-subnav">`) right after it: the library's name in ink, then its pages at the end, the current one marked with `aria-current="page"`.

```html
<details class="ds-menu">
  <summary><svg class="ds-icon" data-icon="blocks" …></svg>Libraries<svg class="ds-icon" data-icon="chevron-down" …></svg></summary>
  <div class="ds-menu-panel">
    <a href="/icons/"><svg class="ds-icon" data-icon="shapes" …></svg><strong>Icons</strong><small>Label what people can do</small></a>
  </div>
</details>
```

`system/ds.js` closes an open menu on a click outside it and on Escape. Below 640px the items show only their icons (their words stay for screen readers), and below 400px the page link steps out, so the bar always stays one row.

<!-- specimen:masthead -->
```html
<header class="ds-masthead">
  <a class="ds-wordmark" href="/">Fieldwork</a>
  <nav aria-label="Main">
    <a href="/changelog"><svg class="ds-icon" data-icon="calendar" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>Changelog</a>
    <a href="/docs"><svg class="ds-icon" data-icon="book-open" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>Docs</a>
  </nav>
  <a href="/download">Download</a>
  <button class="ds-sound" type="button" data-ds-sound aria-label="Sound" aria-pressed="true"><svg class="ds-icon" data-icon="volume" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg><svg class="ds-icon" data-icon="volume-off" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></button>
  <button class="ds-theme" type="button" data-ds-theme aria-label="Switch theme"><svg class="ds-icon" data-icon="contrast" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></button>
</header>
```
<!-- /specimen -->

### `title`

The page name in ink with a muted byline. Use it on every recipe except home. The heading fits on one line.

<!-- specimen:title -->
```html
<hgroup class="ds-title">
  <h1>Public testing is beginning</h1>
  <p>Fieldwork team</p>
</hgroup>
```
<!-- /specimen -->

### `hero`

Home only, as a library's opening: the product name as a muted eyebrow, one headline sentence at display size (optionally ending with an accent phrase of two or three words), one muted subhead sentence, then the primary button and a secondary button (`.ds-more`) with the `arrow-right` icon after its words. On a library home it sits in `.ds-hero-banner` over a procedural grid canvas, with a `meta` row after the actions.

<!-- specimen:hero -->
```html
<section class="ds-hero">
  <p class="ds-eyebrow">Fieldwork</p>
  <h1>Field notes for teams that ship <span class="ds-accent">every day.</span></h1>
  <p>Every deploy becomes a note your team reads in a minute.</p>
  <p class="ds-actions"><a class="ds-button" href="/download">Download for macOS</a><a class="ds-more" href="/docs">View the docs<svg class="ds-icon" data-icon="arrow-right" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></a></p>
</section>
```
<!-- /specimen -->

### `meta`

One to three small grey labels: status, version, date. Only a status label takes `.ds-dot`, and it comes first. The page's own status (Beta, New) uses the accent dot. A state from [Status](#status) sets `data-status` on the dot, as in `<span class="ds-dot" data-status="success" aria-hidden="true"></span>Operational`. Dates use `<time datetime>`.

<!-- specimen:meta -->
```html
<ul class="ds-meta">
  <li class="ds-label"><span class="ds-dot" aria-hidden="true"></span>Beta</li>
  <li class="ds-label"><time datetime="2026-10-05">5 October 2026</time></li>
</ul>
```
<!-- /specimen -->

### `section`

A muted `h2` followed by paragraphs, lists, `code` or `table`. The lead section has no `h2`. Give a section an `id` when the page links to it.

<!-- specimen:section -->
```html
<section class="ds-section" id="what-is-available">
  <h2>What is available</h2>
  <p>Initially, testing is limited to the macOS application. <span class="ds-muted">Linux and Windows follow once the first wave is stable.</span></p>
  <p>Read the <a href="/docs">documentation</a> for setup.</p>
</section>
```
<!-- /specimen -->

### `figure-wide`

A card: one [vector](#vectors) or, for a product screenshot, an `<img>` on the surface at 3:2 with a hairline edge and 12px corners, and a caption that reads `Fig. NN / Name`. A vector keeps its `title`; an image needs `alt`. Add the pager, with `arrow-left` and `arrow-right` icons, only when the figure cycles.

**Annotations.** Up to three `.ds-note` spans inside `.ds-media` point at details, in the accent with a leader line. Place each with `--x` and `--y` (percentages of the canvas, the leader's start) and `data-side="left"` to put the words before the leader. Keep each to a few words. Annotations hide below 34rem, so they never carry the only copy of a fact.

<!-- specimen:figure-wide -->
```html
<figure class="ds-wide">
  <div class="ds-media"><svg class="ds-vector" data-vector="how-it-works" viewBox="0 0 480 360" role="img" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round"><title>How it works</title><!-- paths from @hugocxl/vectors --></svg><span class="ds-note" style="--x: 66%; --y: 22%">Every deploy, one note</span><span class="ds-note" data-side="left" style="--x: 30%; --y: 74%">Written from the diff</span></div>
  <figcaption class="ds-caption"><span class="ds-label">Fig. 01 / How it works</span></figcaption>
</figure>
```
<!-- /specimen -->

### `figure-grid`

Two to four [vectors](#vectors) separated by hairlines. Each has a `Fig 0.N` label, a title of up to four words and one sentence. Set `data-columns` to the item count. The grid stacks when its container is narrower than 34rem.

<!-- specimen:figure-grid -->
```html
<ul class="ds-grid ds-wide" data-columns="3">
  <li>
    <span class="ds-label">Fig 0.1</span>
    <svg class="ds-vector" data-vector="modular-design" viewBox="0 0 480 360" role="img" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round"><title>Modular design</title><!-- paths from @hugocxl/vectors --></svg>
    <h3>Purpose-built</h3>
    <p>Shaped by the practices of teams who ship daily.</p>
  </li>
  <li>
    <span class="ds-label">Fig 0.2</span>
    <svg class="ds-vector" data-vector="handoff" viewBox="0 0 480 360" role="img" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round"><title>Handoff</title><!-- paths from @hugocxl/vectors --></svg>
    <h3>Shared by people and agents</h3>
    <p>From the first draft to the merged change.</p>
  </li>
  <li>
    <span class="ds-label">Fig 0.3</span>
    <svg class="ds-vector" data-vector="fast-performance" viewBox="0 0 480 360" role="img" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round"><title>Fast performance</title><!-- paths from @hugocxl/vectors --></svg>
    <h3>Designed for speed</h3>
    <p>Less noise, more momentum, every release.</p>
  </li>
</ul>
```
<!-- /specimen -->


### `index`

Rows divided by hairlines for changelogs, steps, plans and principles. The label is a number (`01`), a date or a price.

<!-- specimen:index -->
```html
<ol class="ds-index">
  <li><span class="ds-label"><time datetime="2026-11-12">12 Nov 2026</time></span><div><h3>Persistent sessions</h3><p>Sessions survive restarts and reconnect where you left them.</p></div></li>
  <li><span class="ds-label"><time datetime="2026-10-28">28 Oct 2026</time></span><div><h3>Remote hosts</h3><p>Connect to any machine running the server.</p></div></li>
</ol>
```
<!-- /specimen -->

### `table`

Comparisons and specifications. Column headings use `scope="col"` and row headings use `scope="row"`. Always wrap the table in `.ds-table-scroll` with `tabindex="0"` so it can be scrolled by keyboard.

<!-- specimen:table -->
```html
<div class="ds-table-scroll" tabindex="0">
  <table class="ds-table">
    <thead><tr><th scope="col">Plan</th><th scope="col">Price</th><th scope="col">Hosts</th></tr></thead>
    <tbody>
      <tr><th scope="row">Personal</th><td>Free</td><td>3</td></tr>
      <tr><th scope="row">Team</th><td>€12 per seat / month</td><td>Unlimited</td></tr>
    </tbody>
  </table>
</div>
```
<!-- /specimen -->

### `button`

The primary button is the single filled action on a page: a pill in `action` with words in `on-action` and 15px medium words. Use `<a>` for navigation and `<button type="button">` for an in-place action. The secondary button beside it, `<a class="ds-more">`, is a pill wash of `secondary` with `ink` words and the `arrow-right` icon after them. Every other action is a link.

<!-- specimen:button -->
```html
<a class="ds-button" href="/download">Download for macOS</a>
```
<!-- /specimen -->

### `form`

A visible 14px label, the field (the surface with a `rule` edge and 10px corners that turns `accent` while focused) with an icon submit button (`corner-down-left` to send or `arrow-right` to go, with an `aria-label`), optional help text and a live feedback line.

| State | Result |
| --- | --- |
| Idle | Placeholder in `faint`, feedback empty |
| Invalid submit | Value kept, `aria-invalid="true"` on the input (an `error` border and a wavy `error` underline), `data-status="error"` on the feedback, the fix written in the feedback line |
| Editing after an error | `aria-invalid` and `data-status` removed, feedback cleared |
| Pending | Submit disabled, no `data-status`, feedback reads “Sending…” |
| Success | `data-status="success"` on the feedback, which confirms in one sentence. Focus stays on the input. |
| Failure | Value kept, `data-status="error"` on the feedback, which explains the failure and how to retry |

With `data-status`, the feedback line starts with a dot in the status color. Its text stays `ink`.

<!-- specimen:form -->
```html
<form class="ds-form" action="/waitlist" method="post">
  <label for="waitlist-email">Sign up to secure your place in the waitlist</label>
  <div class="ds-input">
    <input type="email" id="waitlist-email" name="email" placeholder="you@example.com" required autocomplete="email" aria-describedby="waitlist-help waitlist-feedback">
    <button type="submit" aria-label="Join the waitlist"><svg class="ds-icon" data-icon="corner-down-left" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></button>
  </div>
  <p class="ds-help" id="waitlist-help">We’ll let you know when the beta is available.</p>
  <output class="ds-feedback" id="waitlist-feedback" aria-live="polite"></output>
</form>
```
<!-- /specimen -->

### `code`

A command or snippet on the surface with a Copy button. `system/ds.js` handles the copy. `tabindex="0"` on `pre` keeps long lines scrollable by keyboard.

<!-- specimen:code -->
```html
<div class="ds-code"><pre tabindex="0"><code>brew install fieldwork</code></pre><button type="button">Copy</button></div>
```
<!-- /specimen -->

### `footer`

A hairline, then small `muted` words at both ends, as wide as the showcase. It is the last element in the body, after `</main>`. On @hugocxl's own sites the footer is generic and identical everywhere: `© <year> Hugo Corta` at the start, `GitHub` and `npm` at the end. It never lists projects or pages; the masthead and the closer do that.

<!-- specimen:footer -->
```html
<footer class="ds-footer">
  <ul><li><a href="/press">Press kit</a></li></ul>
  <ul><li><a href="/privacy">Privacy</a></li><li><a href="https://x.com/fieldwork">@fieldwork</a></li></ul>
</footer>
```
<!-- /specimen -->

### `subnav`

The local nav: a library's own pages on a second 44px bar, sticky under the masthead and on the same material. The library's name leads in `ink` at reading size; its pages follow at the end in `muted`, the current one in `ink` and underlined, marked with `aria-current="page"`. Use it only on a site with two or more pages of its own, right after the masthead.

<!-- specimen:subnav -->
```html
<nav class="ds-subnav" aria-label="Fieldwork">
  <a href="/" aria-current="page">Fieldwork</a>
  <a href="/notes">Notes</a>
  <a href="/docs">Docs</a>
</nav>
```
<!-- /specimen -->

### `stats`

Figures people check at a glance: a number at title size in 600 over one `muted` line, in columns of at least 12rem between `rule` hairlines. Two to four stats in a row, inside a section. Every number comes from the brief; never round up or invent one.

<!-- specimen:stats -->
```html
<ul class="ds-stats">
  <li><strong>2,462</strong><span>Icons on one 16 px grid</span></li>
  <li><strong>3</strong><span>Styles: Duotone, Solid and Stroke</span></li>
  <li><strong>33</strong><span>Categories, from navigation to fitness</span></li>
</ul>
```
<!-- /specimen -->

### `links`

The numbered list of where to go next, on the section head's two columns: a `label`, then a name at title size in 600 with one `muted` line, and `arrow-up-right` in a hairline circle at the end. The whole row is the link. `data-size="compact"` drops the label and sets names at heading size, for the closer. Below 820px the label moves above the name.

<!-- specimen:links -->
```html
<ol class="ds-links">
  <li><a href="/notes"><span class="ds-label">01</span><span><strong>Notes</strong><small>What shipped and why</small></span><svg class="ds-icon" data-icon="arrow-up-right" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></a></li>
  <li><a href="/docs"><span class="ds-label">02</span><span><strong>Docs</strong><small>Connect a repository</small></span><svg class="ds-icon" data-icon="arrow-up-right" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></a></li>
</ol>
```
<!-- /specimen -->

### `closer`

The page's last word before the footer, on a library home: a `surface` band with the bento radius. On the left, a section index, a headline at the section head's size and one `muted` sentence; on the right, two to four compact `links`. It never holds the page's filled button. Below 820px the two halves stack.

<!-- specimen:closer -->
```html
<section class="ds-closer" aria-labelledby="closer-title">
  <div>
    <p class="ds-section-index">(04) Next</p>
    <h2 id="closer-title">Start with your next release.</h2>
    <p>Connect a repository and the first note arrives with it.</p>
  </div>
  <ol class="ds-links" data-size="compact">
    <li><a href="/docs"><span><strong>Read the docs</strong><small>Connect a repository</small></span><svg class="ds-icon" data-icon="arrow-up-right" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></a></li>
    <li><a href="/notes"><span><strong>See a note</strong><small>A real release, summarised</small></span><svg class="ds-icon" data-icon="arrow-up-right" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></a></li>
  </ol>
</section>
```
<!-- /specimen -->

## Icons, vectors and sounds

The system is half of the signature; the other half is three companion libraries, and nothing else. [`@hugocxl/icons`](https://hugocxl.github.io/stack/icons/) label what people can do, [`@hugocxl/vectors`](https://hugocxl.github.io/stack/vectors/) illustrate what you mean and [`@hugocxl/sounds`](https://hugocxl.github.io/stack/sounds/) confirm what the hand did. A page without them is not finished: every home page has at least one figure, every action an icon where the table below names one, and every control its sound. Icons and vectors draw in `currentColor`, so they follow the theme and never touch the accent. Only an icon may take a color, from the [hues](#hues) or the [status roles](#status). No other icon set, illustration, emoji, symbol character or interface sound may stand in for them.

```sh
npm install @hugocxl/design-system @hugocxl/icons @hugocxl/vectors @hugocxl/sounds
```

In the markup above, `<!-- paths from @hugocxl/icons -->` and `<!-- paths from @hugocxl/vectors -->` mark where the SVG's own content goes. Copy it from the package: the JavaScript export of each name is the SVG as a string, and the React components render it directly.

### Icons

Use the **Stroke** style. An icon either goes before the words of a link, the `button` or a `meta` label, or it is the whole content of an icon button that has an `aria-label`. Give the SVG `class="ds-icon"` and `data-icon` with its name: it sizes to `1em`, takes the text color and keeps `space-2` before the words. Inside an icon button the gap is removed.

```html
<!-- Before words -->
<a href="/docs"><svg class="ds-icon" data-icon="book-open" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>Read the guide</a>
<a class="ds-button" href="/browse"><svg class="ds-icon" data-icon="search" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>Browse icons</a>
<li class="ds-label"><svg class="ds-icon" data-icon="calendar" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg><time datetime="2026-11-18">18 November 2026</time></li>

<!-- Alone, in an icon button -->
<button class="ds-theme" type="button" data-ds-theme aria-label="Switch theme"><svg class="ds-icon" data-icon="contrast" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg></button>
```

```jsx
import { BookOpenIcon } from '@hugocxl/icons/react/stroke';

<a href="/docs"><BookOpenIcon className="ds-icon" />Read the guide</a>
```

| Place | Icon |
| --- | --- |
| Theme button | `contrast` |
| Nav bar items | One icon before the words of each item; `chevron-down` after the words of a menu's summary |
| Sound switch | `volume` while on, `volume-off` while off |
| Pager | `arrow-left`, `arrow-right` |
| Form submit | `corner-down-left` to send, `arrow-right` to go |
| Search | `search` |
| External link | `arrow-up-right` |
| Secondary button (`.ds-more`) | `arrow-right`, after the words |

- One icon per element. Before words it never replaces a word (only `.ds-more` puts its arrow after them); alone it needs an `aria-label`. The sound switch holds both of its icons and shows the one for its state.
- Only in links, the button, meta labels and icon buttons, plus [colored icons](#colored-icons) in index labels and table cells. Never in headings, the statement, body sentences or the footer.
- Icons carry `aria-hidden="true"`. The React components add it unless they receive an `aria-label`.
- Never in the accent color, and never draw arrows, ◐ or other symbols as text instead.

### Colored icons

An icon takes a color only when the color carries meaning, in one of two ways:

- **Kind.** `data-color="<hue>"` marks what a thing is: a language, a tool, a file type or a brand, such as `folder` in `yellow` or `terminal` in `green`. Use the hue the icon library assigns to the icon, so the same thing has the same color everywhere. These icons label items in a list, an `index` label or a table cell.
- **Status.** `data-status="<role>"` marks a state, before the words that name it: `circle-check` for `success`, `triangle-alert` for `warning`, `circle-x` for `error`, `circle-info` for `info`.

```html
<!-- Kind: what the item is -->
<td><svg class="ds-icon" data-icon="folder" data-color="yellow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>components</td>

<!-- Status: the state, named by the words after it -->
<li class="ds-label"><svg class="ds-icon" data-icon="circle-check" data-status="success" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- paths from @hugocxl/icons --></svg>Operational</li>
```

Colored icons can use the Duotone style, whose second layer is the same color at lower opacity, as well as Stroke. Everything else follows the icon rules above.

- Action icons, such as those in links, the button and icon buttons, are never colored. They take the text color.
- One color per icon, from the tokens. Never a hex value, a gradient or the accent.
- The words beside a colored icon always say what it means. Color alone never does.

### Vectors

Every figure is a vector from `@hugocxl/vectors`. It fills `figure-wide` and each `figure-grid` item, drawn in ink at its own 4:3 proportions. Inline the SVG, replace its root `xmlns` attribute with `class="ds-vector"` and `data-vector` with its name, and remove its `color` attribute.

```html
<figure class="ds-wide">
  <div class="ds-media"><svg class="ds-vector" data-vector="modular-design" viewBox="0 0 480 360" role="img" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round"><title>Modular design</title><!-- paths from @hugocxl/vectors --></svg></div>
  <figcaption class="ds-caption"><span class="ds-label">Fig. 02 / Modular design</span></figcaption>
</figure>
```

```jsx
import { ModularDesignVector } from '@hugocxl/vectors/react/modular-design';

<div className="ds-media"><ModularDesignVector className="ds-vector" /></div>
```

- Choose a vector for what it means. The [vectors browser](https://hugocxl.github.io/stack/vectors/browse.html) lists all 2,000 by use case. Name it in the caption.
- Keep the SVG's `title` and `desc`: they are its accessible name.
- Use an `<img>` only for a screenshot of the product itself.
- Never crop a vector, color it with the accent or place it on the field.
- Use the `field` layout only on a personal home page.

### Sounds

Every control of the system sounds like the thing it is. `system/sounds.js` plays real, multi-sampled recordings from `@hugocxl/sounds`: the press on `pointerdown` and the release on `pointerup`, so a held button sounds held. It needs `@hugocxl/sounds` to resolve, from a bundler (`import "@hugocxl/design-system/sounds.js"`) or the import map in the page head above.

| Control | Sound | When |
| --- | --- | --- |
| `button` | `hi75-medium` | Press and release |
| Copy, form submit | `uhk-soft` | Press and release |
| Pager, tabs | `hi75-knob` | Press and release |
| Theme switch, sound switch | `guitar-toggle-on`, `guitar-toggle-off` | The new state, on click |
| Form feedback | `tonal-on`, `synth-on`, `tonal-off` | `data-status` becomes `success`, `warning` or `error` |

```html
<!-- Another recording for one element, or none -->
<button class="ds-button" type="button" data-sound="camera-latch">Capture</button>
<a class="ds-button" href="/download" data-sound="none">Download</a>
```

- Sound confirms what the hand did: a press, a switch, a result. Never hover, scroll, page load, timers or anything people did not do.
- Sound never carries information alone. Every state is also shown and written.
- Links that navigate stay silent; the page that opens is the confirmation.
- The masthead's sound switch (`[data-ds-sound]`) turns every sound off, and the choice is kept in `localStorage` under `ds-sound`.
- Use `data-sound` only to pick a recording that fits the object better, with the same one everywhere that object appears, and only names from the `@hugocxl/sounds` catalog.

## Do's and Don'ts

### Always

- Load `system/ds.css` and `system/theme.js` in the head, and `system/ds.js` and `system/sounds.js` as modules.
- Set `class="ds"` and the recipe's `data-layout` on the body.
- Follow the recipe's component order. Copy component markup exactly and change only text, links, vector and icon names and IDs.
- Write in sentence case. Keep the title to one line and the statement to one sentence.
- Put supporting sentences in `.ds-muted`, inline after the main thought.
- Keep every vector's `title`, give every icon button an `aria-label`, every image `alt` text and every field a visible label.
- Check the page at 320, 760, 761 and 1440px wide in both themes.

### Never

- Never add a class, color, font, size, weight, radius or spacing value that is not a token.
- Never use the accent outside its places (one hero phrase, one status dot, annotations, the focus ring), and never to mean "clickable". In a product interface the live mark of an instrument is the only addition.
- Never use a hue or status color on anything but an icon, a dot or a data mark, or let color alone say what something is or what state it is in.
- Never set text larger than the title outside the hero, or bolder than 600 (the wordmark is the exception).
- Never use blur or translucency outside the fixed nav bar. Never use gradients other than the page glow, or shadows outside the material: a cap's rest shadow and highlight, a well's inner shadow, or the lift under dialogs and menus (`--ds-lift`). Never use emoji, stock photography, symbol characters as icons, icons and illustrations from outside `@hugocxl/icons` and `@hugocxl/vectors`, or interface sounds from outside `@hugocxl/sounds`. Icons use the Stroke style.
- Never place two filled buttons on one page.
- Never center or justify text. Only the column itself is centered.
- Never invent copy, links, numbers, quotes or logos the brief does not supply. If a required input is missing, ask for it.

### Brief an agent

Give the agent this file at a pinned commit and a page plan. A page plan is JSON that validates against `system/plan.schema.json`. It names the recipe and layout and lists the blocks in order, with every slot filled. Validate the plan, check its sequence against the recipe, and then render each block from its component markup. The model's freedom stays in the plan, so the same plan and revision always produce the same page.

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
    { "component": "footer", "start": [{ "label": "Press kit", "href": "/press" }], "end": [] }
  ]
}
```

### Verify

`pnpm test` lints this file, checks that its markup matches the specimens, and runs browser tests on the reference: computed tokens in both themes, column and figure geometry at 320, 760, 761 and 1440px, the accent budget, keyboard behavior and an axe WCAG 2.2 AA scan. For a generated page, check the same things plus the recipe order. To compare screenshots, fix the browser, viewport, scale, theme, locale and motion settings, and wait for fonts and figures to load.
