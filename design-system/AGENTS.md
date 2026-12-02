# Working on @hugocxl/design-system

The design system shared by every @hugocxl project, published as the npm package
`@hugocxl/design-system`. The `design-system/` folder of the hugocxl/stack monorepo is the package; its reference page is
hugocxl.github.io/stack/design-system/, rendered by the stack website. The look is Night (dark by
default, Paper with `data-theme="light"`): read `DESIGN.md` before changing anything visual.

## Layout

- `DESIGN.md`: the complete definition agents read, and the reference page: the stack website
  renders it with `@hugocxl/components`. Its component code is copied from `specimens/` by
  `pnpm run sync`; never edit those blocks by hand.
- `specimens/<component>.tsx`: one React specimen per component in `DESIGN.md`. The reference page
  runs each one live beside its code.
- `system/ds.css`: every token, and the CSS the tokens are exported from. `system/grid.js` is
  generated from the React HeroGrid engine by `components/scripts/sync-grid.mjs`.
- `dist/`: token exports (Tailwind v3 and v4, CSS, Sass, JS, JSON) generated from
  `system/ds.css` by `pnpm run build`. Never edit them by hand.
- `system/plan.schema.json`: the page plan schema. `skills/design-system/SKILL.md`: the agent
  skill (below).

## Check before you commit

```sh
pnpm install
pnpm run sync && pnpm run build
pnpm test               # DESIGN.md lint, specimen and export drift, skill check
```

The reference page's browser tests (tokens, frame, theme, sound, axe) run on the stack website:
`pnpm build:site && pnpm test:site` at the repository root.

## The agent skill

`skills/design-system/SKILL.md` is what agents in other projects read; it points them to
`DESIGN.md` for the full definition. It ships in the npm package and is installed into
projects by [@hugocxl/stack](https://github.com/hugocxl/stack). When you add a recipe, an
export path or a rule agents must not break, update the skill in the same commit;
`scripts/check-skill.mjs` checks its export paths, its recipes and that it describes the current look.

## Releases

Every push to `main` that changes `design-system/` and passes `.github/workflows/design-system.yml`
publishes a new npm version (`0.4.<n>`, from `scripts/prepare-release.mjs`) and a GitHub release tagged `design-system-v<version>`, then
rebuilds the stack website and the other sites that use the design system. Work on a branch and merge when it is
ready. Write commit messages as a short imperative sentence.
