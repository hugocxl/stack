// Facts every page shares: addresses under the /stack base and the libraries' real numbers,
// read from their own catalogs at build time.
import { readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";

const base = import.meta.env.BASE_URL.replace(/\/$/, "");
/** An address inside the site: url("icons/browse.html") → "/stack/icons/browse.html". */
export const url = (path = "") => `${base}/${path.replace(/^\//, "")}`;

// Astro builds from website/, so the repository is one level up.
const repo = resolve(process.cwd(), "..") + "/";
export const read = (path: string) => readFileSync(repo + path, "utf8");
const json = (path: string) => JSON.parse(read(path));

export const iconCatalog: { name: string; category: string; tags: string[]; styles: string[]; defaultColor?: string }[] = json("icons/catalog.json");
export const vectorCatalog: { name: string; title: string; category: string; description?: string; tags?: string[] }[] = json(
  "vectors/packages/vectors/dist/catalog.json",
);
export const recipes: Recipe[] = readdirSync(repo + "components/recipes")
  .filter((file) => file.endsWith(".json"))
  .map((file) => json(`components/recipes/${file}`));

export type Recipe = {
  name: string;
  title: string;
  group: string;
  summary: string;
  use: string[];
  anatomy: string[];
  options: { name: string; values: string[]; default: unknown; description: string }[];
  states: string[];
  tokens: string[];
  rules: string[];
  accessibility: string[];
  platforms: { react: string | null; swift: string | null };
};

export const versions = {
  icons: json("icons/packages/icons/package.json").version as string,
  vectors: json("vectors/packages/vectors/package.json").version as string,
  // The site shows the version on npm (pages.yml passes it); the workspace copy is a placeholder.
  sounds: (process.env.SITE_VERSION || json("sounds/packages/sounds/package.json").version) as string,
  designSystem: json("design-system/package.json").version as string,
  components: json("components/packages/components/package.json").version as string,
};

const number = new Intl.NumberFormat("en");
export const counts = {
  icons: iconCatalog.length,
  vectors: vectorCatalog.length,
  sounds: readdirSync(repo + "sounds/packages/sounds/assets").filter((file) => file.endsWith(".mp3")).length,
  components: recipes.filter((recipe) => recipe.platforms.react).length,
};
export const format = (value: number) => number.format(value);

export type Section = "home" | "design-system" | "components" | "icons" | "vectors" | "sounds" | "brand";
