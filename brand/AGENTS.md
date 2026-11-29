# Working on @hugocxl/brand

The personal brand of @hugocxl, published as the npm package `@hugocxl/brand`. It lives in
`brand/` of the hugocxl/stack monorepo, next to the design system and the libraries.

## Layout

- `BRAND.md`: the complete definition (positioning, pillars, voice, naming, wordmark, imagery,
  sound, writing formats, checklist). The source of truth.
- `skills/brand/SKILL.md`: the agent skill other projects read; it points to `BRAND.md`.
- `website/index.html`: hugocxl.github.io/stack/brand/, built by the monorepo's
  `scripts/build-site.mjs` with the design system, icons and vectors (`{{icon name}}`,
  `{{vector name}}`).
- `tests/`: `node --test` checks of `BRAND.md`, the skill and the website.

## Invariants

- The brand decides what to say and why; it never repeats a design token, size or color.
  Point to `@hugocxl/design-system` instead, so the two cannot drift.
- When you add a pillar, a section or a rule agents must follow, update the skill in the same
  commit; `tests/brand.test.mjs` checks they agree.

## Check before you commit

```sh
pnpm install   # at the monorepo root
pnpm test
```

## Releases

Every push to `main` that changes `brand/` and passes `.github/workflows/brand.yml` publishes a
new npm version and a GitHub release tagged `brand-v<version>`, then rebuilds the stack website.
