---
name: hugocxl
description: The personal brand of Hugo Corta (@hugocxl). Engineering first, in the manner of Apple — modern, minimal and precise — about technology and personal growth.
handle: "@hugocxl"
site: https://hugocxl.me
pillars: [engineering, craft, growth, minimalism, openness]
system:
  look: "@hugocxl/design-system"
  icons: "@hugocxl/icons"
  figures: "@hugocxl/vectors"
  sound: "@hugocxl/sounds"
---
# Brand

This is my brand: who the work is for, what it stands for, how it speaks and how it is put together. Every project I ship, from a native app to a README, follows it, so all of it reads as one body of work by one engineer.

The brand decides **what** to say and **why**. The rest of the stack decides how it looks, labels, illustrates and sounds:

| Layer | Package | Decides |
| --- | --- | --- |
| Brand | `@hugocxl/brand` (this file) | Positioning, pillars, voice, naming, wordmark, imagery and sound principles |
| Look | [`@hugocxl/design-system`](https://hugocxl.github.io/stack/design-system/) | Type (Allo), color, space, layout, components |
| Labels | [`@hugocxl/icons`](https://hugocxl.github.io/stack/icons/) | What people can do |
| Figures | [`@hugocxl/vectors`](https://hugocxl.github.io/stack/vectors/) | What an idea looks like |
| Feedback | [`@hugocxl/sounds`](https://hugocxl.github.io/stack/sounds/) | What a press feels like |

Tokens, sizes and markup live only in the design system. This file never repeats a value, so the two can never disagree.

## Positioning

**I build precise, native software and write down what I learn doing it.**

- **For** people who build things: engineers, designers who code, founders, and the agents working beside them.
- **About** software engineering, native apps, developer tools, design systems and AI agents, and the personal growth it takes to keep getting better at them.
- **Like** Apple: hardware-grade craft, nothing ornamental, every detail on purpose. Engineering is the subject, not a costume.

## Pillars

Five pillars decide every trade-off. When two conflict, the earlier one wins.

| # | Pillar | Means | Shows up as |
| --- | --- | --- | --- |
| 01 | Engineering | Show the work. Correct before clever, measured before claimed. | Numbers, specs, diagrams, source links, tests that prove the rules |
| 02 | Craft | The last 10% is the product. Details people feel before they notice. | Real recorded sounds, optical type, 44 px targets, no layout shift |
| 03 | Growth | Learn in public and compound. Every project leaves a reusable piece behind. | Changelogs, write-ups, open packages extracted from apps |
| 04 | Minimalism | Remove until it breaks, then put one thing back. | One accent, one filled button, a closed set of components |
| 05 | Openness | Default to open source and plain explanations. | MIT licenses, public repos, agent skills shipped with every package |

## Voice

Calm, plain and exact, like good documentation written by someone who cares. Confident without selling.

- **Plain words.** Say "fast" only with a number. Prefer the concrete noun: "a 226 KB font", not "a lightweight asset".
- **Short sentences.** One idea each. Lead with the point; supporting detail follows in the same paragraph.
- **Sentence case** everywhere: titles, buttons, menus, headings.
- **First person singular** on personal surfaces (my site, READMEs of my packages, posts): "I", "my". **Product voice** inside a product: address people as "you", never "we" or "the user".
- **Engineering honesty.** Name limits and trade-offs. Say what is not done yet.
- **Growth, not hustle.** Write about what changed and what I learned, not productivity slogans.

| Write | Not |
| --- | --- |
| Sessions survive restarts and reconnect where you left them. | Never lose your work again with our revolutionary session tech! |
| 55 recorded sounds, 4 to 8 samples each. | Tons of amazing sounds. |
| I rebuilt the renderer; scrolling now holds 120 fps. | We're thrilled to announce blazing-fast performance. |
| This doesn't support Windows yet. | Windows support coming soon! |

### Words to avoid

Hype and filler: *revolutionary, game-changing, blazing, seamless, magical, effortless, supercharge, unleash, leverage, robust, cutting-edge, world-class, simply, just, thrilled, excited to announce*. Exclamation marks. Emoji in product copy, docs and commit messages.

## Naming

- **Handle:** `@hugocxl` everywhere: GitHub, npm scope, social. The person is Hugo Corta; the work is `@hugocxl`.
- **Products:** one short, real or compound word that names what it does or feels like. Lowercase as a repository, capitalised as a product: `tab` / Tab, `quickshot` / Quickshot.
- **Packages:** `@hugocxl/<plain-noun>` for libraries (`icons`, `vectors`, `sounds`, `brand`), so the name is the category.
- **Releases:** `<package>-v<version>` tags; commit messages start with `Added`, `Changed`, `Removed`, `Improved` or `Fixed` and one user-facing sentence.

## Wordmark

The wordmark is the name set in type; there is no logo symbol.

- **Set** the handle (`@hugocxl`) or a product name with the design system's `wordmark` style: Allo 700, tight tracking, in `ink`.
- **Package** wordmarks keep the full name: `@hugocxl/design-system`.
- **Never** color it with the accent or a hue, outline it, add a gradient or shadow, put it on a photo, or pair it with an emoji or a symbol.
- **Clear space** around it is at least the height of its capitals.
- **Footer:** the same generic footer on every site: `© <year> Hugo Corta` at the start, `GitHub` and `npm` at the end. It never lists projects or pages; navigation belongs in the masthead.
- An app icon, where a platform requires one, is drawn from `@hugocxl/vectors` line work in `ink` on `canvas`, not from a separate logo.

## Visual identity

The look is the design system; in brand terms it is three ideas:

1. **Type leads.** Allo, an Inter-derived face set at roundness 25, carries every word, code included; there is no monospace. Compact sizes, semibold titles.
2. **Luma's palette, and one cranberry.** Luma's colors value for value: its pale canvas and cards, greys that are the ink at Luma's strengths, and its brand cranberry as the one accent, which only points at things: a phrase, a status, an annotation.
3. **The stack does the explaining.** Icons label, vectors illustrate, sounds confirm. They are central, never decoration: a page without a figure, an action without its icon, or a control without its sound is unfinished.

## Imagery

- **Figures** come from `@hugocxl/vectors`: line drawings in ink, chosen for what they mean and named in the caption.
- **Icons** come from `@hugocxl/icons`, Stroke style, in the text color.
- **Screenshots** show the real product, at its real size or larger, on the design system's surface.
- **Never** stock photography, AI-generated images, 3D renders, mascots, emoji, or illustrations from anywhere else.

## Sound

Sound is part of the identity, the way a keyboard's feel is part of a laptop.

- **Real recordings** from `@hugocxl/sounds`, never synthesized beeps or another library.
- **Tactile and quiet:** a press and its release, a switch, a tone for a result. Defaults per control are set by the design system's `system/sounds.js`.
- **Confirm, never announce:** sound follows something the hand did. Never hover, page load, marketing moments or notifications people did not ask for.
- **Always optional:** every surface with sound has a visible way to turn it off.

## Writing formats

| Format | Shape |
| --- | --- |
| README | Package name as `#`, one-line promise as `###`, one paragraph, links, then short sections with plain headings |
| Release note | One line per change, starting with Added, Changed, Removed, Improved or Fixed |
| Commit message | `<Added\|Changed\|Removed\|Improved\|Fixed>: <one user-facing sentence.>` |
| Post | A title that states the result, the problem, what I tried, what worked, numbers, what I learned |
| Bio | `Hugo Corta — <role>. Native apps, developer tools, and open-source projects.` |

## Checklist

Before anything ships under the brand:

- [ ] It says one thing, in plain words, with a number where a claim is made.
- [ ] It uses the design system unchanged, with Allo and the cranberry accent only where it points at something.
- [ ] Every figure is a vector, every labelled action has its icon, every control has its sound and sound can be turned off.
- [ ] No hype words, exclamation marks, emoji, stock or generated imagery.
- [ ] The source, license and limits are a click away.
