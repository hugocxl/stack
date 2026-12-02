---
name: brand
description: Use @hugocxl/brand whenever you write or review anything that ships under the @hugocxl name — product and page copy, READMEs, release notes, commit messages, posts, bios, names of new projects or packages, wordmarks, imagery and sound choices. Covers positioning, the five pillars, voice and words to avoid, naming, the wordmark, imagery and sound principles, and the pre-ship checklist.
---

# @hugocxl/brand

The personal brand of Hugo Corta (@hugocxl): engineering first, in the manner of Apple —
modern, minimal and precise — about technology and personal growth. The brand decides what to
say and why; `@hugocxl/design-system` decides how it looks, and `@hugocxl/icons`,
`@hugocxl/vectors` and `@hugocxl/sounds` label, illustrate and confirm.

## Read the definition first

`BRAND.md` defines the brand completely. Read it before writing copy, naming something or
choosing imagery or sound. It ships in the package:

- In a project: `node_modules/@hugocxl/brand/BRAND.md`
- Otherwise: `../../BRAND.md` from this skill's directory

## Rules that matter most

1. **Plain and exact.** Short sentences, sentence case, a number wherever a claim is made. No
   hype words (revolutionary, seamless, blazing, magical, effortless…), no exclamation marks,
   no emoji in product copy, docs or commits.
2. **Voice by surface.** First person singular ("I") on personal surfaces; "you" inside a
   product; never "we" or "the user".
3. **Pillars decide trade-offs**, in order: engineering, craft, growth, minimalism, openness.
4. **The wordmark is type**: the name in the design system's `wordmark` style, Hedvig Letters
   Serif in its one weight (400), in ink, with no logo symbol. Never bold, the signal color, a
   gradient, a symbol or an emoji.
5. **The look is the design system's Night**: three faces in one weight, monochrome and square,
   with one yellow signal for what is live. Never describe it with colors or sizes of your own;
   point to `@hugocxl/design-system`.
6. **The stack is central**: every page has a figure from `@hugocxl/vectors`, every labelled
   action its icon from `@hugocxl/icons`, every control its sound from `@hugocxl/sounds`
   (with a way to turn sound off). Never stock, AI-generated or third-party imagery.
7. **Never repeat design tokens.** Colors, type and sizes come from
   `@hugocxl/design-system`; follow its skill for anything visual.
8. **Never invent facts**: no made-up numbers, quotes, customers or roadmap dates.

## Before you ship

Run the checklist at the end of `BRAND.md`.
