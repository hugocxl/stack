// Build https://hugocxl.github.io/stack/ into _site/: the stack home page from website/,
// and one section per library, each built by the package's own site build.
//
//   _site/index.html        website/index.html
//   _site/design-system/    the design-system reference page, as its old Pages site served it
//   _site/icons/            icons/_site      (pnpm run build:site in icons/)
//   _site/vectors/          vectors/_site    (pnpm run build:site in vectors/)
//   _site/sounds/           sounds/_site     (pnpm run build:site in sounds/, reads SITE_VERSION)
//   _site/components/       components/_site (pnpm run build:site in components/)
//   _site/brand/            brand/website/index.html and brand/BRAND.md
//
// Usage: SITE_VERSION=<sounds version> node scripts/build-site.mjs
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const out = join(root, "_site");
const read = (path) => readFileSync(join(root, path), "utf8");
const notJunk = (path) => !path.endsWith(".DS_Store");

// ─── Sections built by their packages ───────────────────────────────────
const built = ["icons", "vectors", "sounds", "components"];
for (const name of built) {
  console.log(`\n▸ ${name}: pnpm run build:site`);
  execFileSync("pnpm", ["run", "build:site"], { cwd: join(root, name), stdio: "inherit", env: process.env });
}

rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });
for (const name of built) cpSync(join(root, name, "_site"), join(out, name), { recursive: true, filter: notJunk });
// Keep icons, vectors and sounds in the combined site on the workspace design-system stylesheet and runtime.
for (const name of ["icons", "vectors", "sounds"]) {
  const dest = join(out, name, "system");
  rmSync(dest, { recursive: true, force: true });
  cpSync(join(root, "design-system", "system"), dest, {
    recursive: true,
    filter: (path) => notJunk(path) && !path.endsWith("interface-guidelines.html"),
  });
}

// The design system served its repository root: the reference page, its assets, DESIGN.md,
// the system/ folder it documents and the published entry points.
const designSystem = ["index.html", "preview.css", "preview.js", "DESIGN.md", "LICENSE", "system", "dist", "skills"];
for (const path of designSystem) {
  const source = join(root, "design-system", path);
  if (!existsSync(source)) throw new Error(`design-system/${path} is missing`);
  cpSync(source, join(out, "design-system", path), { recursive: true, filter: notJunk });
}
// system/sounds.js imports @hugocxl/sounds through an import map that points at the copy the
// design system installs. Ship that copy with only the recordings the system plays.
const soundsSource = join(root, "design-system/node_modules/@hugocxl/sounds");
const soundsOut = join(out, "design-system/node_modules/@hugocxl/sounds");
// The quoted names in sounds.js that are recordings in the package (other strings, such as the
// storage key, are not).
const played = [...read("design-system/system/sounds.js").matchAll(/'([a-z0-9-]+)'/g)]
  .map((m) => m[1])
  .filter((name) => existsSync(join(soundsSource, "assets", `${name}.mp3`)));
cpSync(join(soundsSource, "dist"), join(soundsOut, "dist"), { recursive: true, filter: (path) => notJunk(path) && !path.endsWith(".d.ts") });
cpSync(join(soundsSource, "package.json"), join(soundsOut, "package.json"));
for (const file of ["LICENSE", "NOTICE"]) cpSync(join(soundsSource, file), join(soundsOut, file));
for (const name of new Set(played)) cpSync(join(soundsSource, "assets", `${name}.mp3`), join(soundsOut, "assets", `${name}.mp3`));

// ─── Stack home page ────────────────────────────────────────────────────
// Artwork comes from this repository's own sources, written as DESIGN.md writes it.
const inner = (svg) => svg.trim().replace(/^<svg[^>]*>/, "").replace(/<\/svg>$/, "").split("\n").map((line) => line.trim()).join("");
const icon = (name) =>
  `<svg class="ds-icon" data-icon="${name}" viewBox="0 0 16 16" fill="none" aria-hidden="true">${inner(read(`icons/icons/styles/stroke/${name}.svg`))}</svg>`;
const vector = (name) =>
  read(`vectors/figures/${name}.svg`)
    .trim()
    .replace(' xmlns="http://www.w3.org/2000/svg"', ` class="ds-vector" data-vector="${name}"`)
    .replace(/ color="[^"]*"/, "");

// Real numbers for the home page's stats, read from each library's own catalog.
const number = new Intl.NumberFormat("en");
const counts = {
  icons: JSON.parse(read("icons/catalog.json")).length,
  vectors: JSON.parse(read("vectors/packages/vectors/dist/catalog.json")).length,
  sounds: readdirSync(join(root, "sounds/packages/sounds/assets")).filter((file) => file.endsWith(".mp3")).length,
  components: readdirSync(join(root, "components/recipes"))
    .filter((file) => file.endsWith(".json"))
    .filter((file) => JSON.parse(read(`components/recipes/${file}`)).platforms.react).length,
};

function render(path) {
  const html = read(path)
    .replace(/\{\{count ([\w-]+)\}\}/g, (_, name) => {
      if (!(name in counts)) throw new Error(`${path}: no count for ${name}`);
      return number.format(counts[name]);
    })
    .replace(/\{\{(icon|vector) ([\w-]+)\}\}/g, (_, kind, name) => (kind === "icon" ? icon(name) : vector(name)));
  const unknown = html.match(/\{\{[^}]*\}\}/);
  if (unknown) throw new Error(`${path}: unknown template value ${unknown[0]}`);
  return html;
}
writeFileSync(join(out, "index.html"), render("website/index.html"));
cpSync(join(root, "website/site.css"), join(out, "site.css"));

// ─── Brand ──────────────────────────────────────────────────────────────
mkdirSync(join(out, "brand"), { recursive: true });
writeFileSync(join(out, "brand/index.html"), render("brand/website/index.html"));
cpSync(join(root, "brand/BRAND.md"), join(out, "brand/BRAND.md"));
writeFileSync(join(out, ".nojekyll"), "");

console.log(`\nBuilt _site for hugocxl.github.io/stack/ with ${["design-system", ...built, "brand"].join(", ")} and the home page.`);
