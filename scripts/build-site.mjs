// Build https://hugocxl.github.io/stack/ into _site/: every page rendered by Astro from
// website/ with @hugocxl/components, then the files those pages link to.
//
//   _site/                       website/src/pages (Astro)
//   _site/icons/svg/             the icons' SVG files, by style, and colored copies
//   _site/vectors/figures/       the vectors' SVG files
//   _site/sounds/assets/         the sounds' MP3 sprites
//   _site/components/swift/      the SwiftUI captures shown beside the React examples
//   _site/design-system/         DESIGN.md, LICENSE, system/, dist/ and skills/ for static use
//   _site/brand/BRAND.md
//
// Usage: node scripts/build-site.mjs
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const out = join(root, "_site");
const read = (path) => readFileSync(join(root, path), "utf8");
const notJunk = (path) => !path.endsWith(".DS_Store");
const run = (command, args, cwd) => {
  console.log(`\n▸ ${cwd}: ${command} ${args.join(" ")}`);
  execFileSync(command, args, { cwd: join(root, cwd), stdio: "inherit", env: process.env });
};

// ─── Packages the pages import, then the pages ──────────────────────────
run("pnpm", ["run", "build"], "components");
run("pnpm", ["run", "build"], "sounds");
run("pnpm", ["exec", "astro", "build"], "website");

// ─── Icons: every SVG by style, and colored copies for "Assigned" ───────
const icons = JSON.parse(read("icons/catalog.json"));
const { defaultColor } = await import(pathToFileURL(join(root, "icons/packages/icons/colors.js")).href);
for (const style of ["duotone", "solid", "stroke"]) {
  const from = style === "duotone" ? "icons/icons" : `icons/icons/styles/${style}`;
  const to = join(out, "icons/svg", style);
  mkdirSync(to, { recursive: true });
  for (const file of readdirSync(join(root, from))) if (file.endsWith(".svg")) cpSync(join(root, from, file), join(to, file));
  const colored = join(out, "icons/svg/colored", style);
  mkdirSync(colored, { recursive: true });
  for (const icon of icons.filter((item) => item.defaultColor && item.styles.includes(style))) {
    const attributes = `color="${defaultColor(icon.name, "light")}" style="color-scheme: light dark; color: ${defaultColor(icon.name)}"`;
    writeFileSync(join(colored, `${icon.name}.svg`), read(`${from}/${icon.name}.svg`).trim().replace("<svg ", `<svg aria-hidden="true" focusable="false" ${attributes} `) + "\n");
  }
}

// ─── Vectors, sounds, Swift captures, brand ─────────────────────────────
cpSync(join(root, "vectors/figures"), join(out, "vectors/figures"), { recursive: true, filter: notJunk });
cpSync(join(root, "sounds/packages/sounds/assets"), join(out, "sounds/assets"), { recursive: true, filter: notJunk });
cpSync(join(root, "components/website/swift"), join(out, "components/swift"), { recursive: true, filter: notJunk });
cpSync(join(root, "brand/BRAND.md"), join(out, "brand/BRAND.md"));

// ─── Design system files for static sites and agents ────────────────────
for (const path of ["DESIGN.md", "LICENSE", "system", "dist", "skills"]) {
  const source = join(root, "design-system", path);
  if (!existsSync(source)) throw new Error(`design-system/${path} is missing`);
  cpSync(source, join(out, "design-system", path), { recursive: true, filter: notJunk });
}

// ─── Old addresses keep working ─────────────────────────────────────────
const redirect = (from, to, label) => {
  mkdirSync(dirname(join(out, from)), { recursive: true });
  writeFileSync(
    join(out, from),
    `<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>${label}</title>\n<link rel="canonical" href="https://hugocxl.github.io/stack/${to}">\n<script>location.replace('/stack/${to}' + location.hash);</script>\n<meta http-equiv="refresh" content="0;url=/stack/${to}">\n</head><body><a href="/stack/${to}">${label}</a></body></html>\n`,
  );
};
redirect("icons/icons.html", "icons/browse.html", "Browse the icons");
redirect("icons/guide.html", "icons/docs.html", "Read the docs");
writeFileSync(join(out, ".nojekyll"), "");

const pages = readdirSync(out, { recursive: true }).filter((path) => String(path).endsWith(".html")).length;
console.log(`\nBuilt _site for hugocxl.github.io/stack/: ${pages} pages from @hugocxl/components, and their assets.`);
