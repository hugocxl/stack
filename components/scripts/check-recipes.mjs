// Every web recipe is built where it says it is, and nothing is built without a recipe.
// Web-only verification (React + website examples).
//
// Usage: node scripts/check-recipes.mjs
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const groups = ["foundations", "actions", "inputs", "navigation", "feedback", "instruments", "content", "layout", "blocks"];
const fields = ["name", "title", "group", "summary", "use", "anatomy", "options", "states", "tokens", "rules", "accessibility", "platforms"];
const problems = [];

const recipes = readdirSync(join(root, "recipes"))
  .filter((file) => file.endsWith(".json"))
  .map((file) => ({ file, recipe: JSON.parse(readFileSync(join(root, "recipes", file), "utf8")) }));

// 1. Shape
// Recipe tokens must exist in the design system: the published package, or the design system in
// this repository when a new design-system version ships from the same branch as the recipes.
const tokenSources = [
  join(root, "node_modules/@hugocxl/design-system/dist/tokens.css"),
  join(root, "../design-system/system/ds.css"),
].filter((file) => existsSync(file));
const tokens = new Set(tokenSources.flatMap((file) => [...readFileSync(file, "utf8").matchAll(/--ds-([\w-]+):/g)].map((m) => m[1])));
for (const { file, recipe } of recipes) {
  for (const field of fields) if (!(field in recipe)) problems.push(`${file}: missing ${field}`);
  if (`${recipe.name}.json` !== file) problems.push(`${file}: name is ${recipe.name}`);
  if (!groups.includes(recipe.group)) problems.push(`${file}: unknown group ${recipe.group}`);
  for (const token of recipe.tokens ?? []) if (!tokens.has(token)) problems.push(`${file}: --ds-${token} is not a design-system token`);
  if (!recipe.platforms?.react && !recipe.platforms?.swift) problems.push(`${file}: built nowhere`);
  for (const option of recipe.options ?? []) if (!Array.isArray(option.values)) problems.push(`${file}: option ${option.name} values is not a list`);
}

// 2. React
const react = await import(pathToFileURL(join(root, "packages/components/dist/react/index.js")).href);
const helpers = new Set(["mountGrid", "gridPresets", "MessageList", "ButtonGroup", "ReadoutGrid", "Muted", "Accent", "useTheme", "themeScript", "cx", "Statement", "BentoTile", "AvatarGroup", "ToastProvider", "useToast"]);
const reactNames = new Set(recipes.map(({ recipe }) => recipe.platforms.react).filter(Boolean));
for (const name of reactNames) if (!(name in react)) problems.push(`React: ${name} is not exported`);
for (const name of Object.keys(react)) {
  if (!reactNames.has(name) && !helpers.has(name)) problems.push(`React: ${name} is exported but no recipe names it`);
}

// 3. Website (every web recipe has live examples)
const examples = ["website/examples.tsx", "website/examples-more.tsx"].map((file) => readFileSync(join(root, file), "utf8")).join("\n");
for (const { recipe } of recipes) {
  if (!recipe.platforms.react) continue;
  const start = examples.search(new RegExp(`^  "?${recipe.name}"?: \\{`, "m"));
  if (start < 0) problems.push(`Website: no examples for ${recipe.name}`);
}

assert.deepEqual(problems, [], `Recipes and implementations disagree:\n  ${problems.join("\n  ")}`);
console.log(`${recipes.length} recipes: ${reactNames.size} web components in React, all on the website.`);
