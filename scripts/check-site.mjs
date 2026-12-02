// Check the stack website in _site/ as it is served at https://hugocxl.github.io/stack/.
//
// 1. Every page is built from @hugocxl/components: no hand-written design-system markup.
// 2. Every local link, anchor and asset on every page resolves inside _site/.
// 3. Every page has the stack bar with all six libraries and its own section current, and the
//    footer; at most one filled button and one accent phrase.
// 4. No page links to the old per-library sites or repositories, which no longer exist.
// 5. Night is the only default: no file sets the retired Allo typeface or styles a
//    [data-theme=dark] that no longer exists (Paper is [data-theme=light]).
//
// Usage: node scripts/check-site.mjs (after scripts/build-site.mjs)
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const site = join(root, "_site");
const base = "https://hugocxl.github.io/stack/";
assert.ok(existsSync(join(site, "index.html")), "_site/index.html is missing: run pnpm build:site first");

// jsdom is a dev dependency of icons; the root has none of its own.
const { JSDOM } = createRequire(join(root, "icons/package.json"))("jsdom");

// ─── 2. Links, anchors and assets ───────────────────────────────────────
const files = readdirSync(site, { recursive: true }).map(String).filter((path) => statSync(join(site, path)).isFile());
const served = new Set(files);
const pages = files.filter((path) => path.endsWith(".html"));
const documents = new Map();
const documentOf = (path) => {
  if (!documents.has(path)) documents.set(path, new JSDOM(readFileSync(join(site, path), "utf8")).window.document);
  return documents.get(path);
};

// The served file for a URL inside the site, or null for a URL outside it.
function target(url) {
  if (!url.href.startsWith(base)) return null;
  let path = decodeURIComponent(url.pathname.slice(new URL(base).pathname.length));
  if (path === "" || path.endsWith("/")) path += "index.html";
  return path;
}

// Example markup in the design-system reference (specimens and the example page) links to an
// imaginary product's /docs, /download and so on; it is content, not navigation.
const example = ".dsc-example, .dsc-bento-stage, pre, code";
const missing = [];
let links = 0;
let assets = 0;
for (const page of pages) {
  const doc = documentOf(page);
  const pageUrl = new URL(page.replace(/(^|\/)index\.html$/, "$1"), base);
  const refs = [
    ...[...doc.querySelectorAll("a[href]")].map((element) => ({ element, value: element.getAttribute("href"), kind: "link" })),
    ...[...doc.querySelectorAll("[src], link[href]")].map((element) => ({
      element,
      value: element.getAttribute("src") ?? element.getAttribute("href"),
      kind: "asset",
    })),
  ];
  for (const { element, value, kind } of refs) {
    if (/^(mailto:|data:|javascript:)/.test(value) || element.closest(example)) continue;
    const url = new URL(value, pageUrl);
    if (!/^https?:$/.test(url.protocol)) continue;
    const path = target(url);
    if (path === null) {
      if (!/^https?:/.test(value)) missing.push(`${page}: ${value} leaves hugocxl.github.io/stack/`);
      continue;
    }
    kind === "link" ? links++ : assets++;
    if (!served.has(path)) {
      missing.push(`${page}: missing ${value} (${path})`);
      continue;
    }
    const hash = decodeURIComponent(url.hash.slice(1));
    if (kind === "link" && hash && path.endsWith(".html") && !documentOf(path).getElementById(hash)) {
      // The browsers open #<name> from their own data, not from an element id.
      if (!/^(icons|vectors)\/browse\.html$/.test(path)) missing.push(`${page}: missing anchor ${value}`);
    }
  }
}
assert.deepEqual(missing, [], `Broken links and assets:\n${missing.join("\n")}`);

// ─── 1 and 3. Components, the stack bar and the budgets ─────────────────
const sections = ["", "design-system/", "components/", "icons/", "vectors/", "sounds/", "brand/"];
const redirect = (doc) => doc.querySelector('meta[http-equiv="refresh"]');
let navigated = 0;
for (const page of pages) {
  const doc = documentOf(page);
  if (redirect(doc) || page.startsWith("design-system/system/")) continue;
  const section = page.includes("/") ? page.split("/")[0] + "/" : "";
  const handWritten = [...doc.querySelectorAll('[class^="ds-"], [class*=" ds-"]')].filter((element) => !element.closest(example));
  assert.deepEqual(handWritten.map((element) => element.className).slice(0, 3), [], `${page}: design-system markup instead of components`);
  const bar = doc.querySelector(".dsc-page > astro-island .dsc-masthead, .dsc-page > .dsc-masthead");
  assert.ok(bar, `${page}: no stack bar`);
  const pageUrl = new URL(page, base);
  const links = [...bar.querySelectorAll(":scope > .dsc-wordmark, nav a")];
  const reached = new Set(links.map((a) => target(new URL(a.getAttribute("href"), pageUrl))));
  for (const path of sections) assert.ok(reached.has(`${path}index.html`), `${page}: the stack bar does not reach ${path || "home"}`);
  const current = [...bar.querySelectorAll("nav a[aria-current]")].map((a) => target(new URL(a.getAttribute("href"), pageUrl)));
  assert.deepEqual(current, section ? [`${section}index.html`] : [], `${page}: current section`);
  assert.ok(doc.querySelector(".dsc-page > .dsc-footer"), `${page}: no footer`);
  const outside = (selector) => [...doc.querySelectorAll(selector)].filter((element) => !element.closest(".dsc-example, .dsc-bento-stage, .dsc-dialog"));
  assert.ok(outside('.dsc-button[data-variant="primary"]').length <= 1, `${page}: more than one filled button`);
  assert.ok(outside(".dsc-accent").length <= 1, `${page}: more than one accent phrase`);
  navigated++;
}

// ─── 4. No old addresses ────────────────────────────────────────────────
const old = /hugocxl\.github\.io\/(design-system|icons|vectors|sounds)\b|github(usercontent)?\.com\/hugocxl\/(design-system|icons|vectors|sounds)\b/;
const stale = [];
for (const path of files.filter((path) => /\.(html|js|css|json|md|txt|svg)$/.test(path))) {
  const text = readFileSync(join(site, path), "utf8");
  const match = text.match(old);
  if (match) stale.push(`${path}: ${match[0]}`);
}
assert.deepEqual(stale, [], `Old site or repository addresses:\n${stale.join("\n")}`);

// ─── 5. The Night look only ─────────────────────────────────────────────
const retired = [];
for (const path of files.filter((path) => /\.(html|css|js)$/.test(path) && !path.startsWith("design-system/system/") && !path.startsWith("design-system/dist/"))) {
  const text = readFileSync(join(site, path), "utf8");
  const match = text.match(/font-family:\s*["']?Allo\b|data-theme=["']?dark\b/);
  if (match) retired.push(`${path}: ${match[0]}`);
}
assert.deepEqual(retired, [], `The retired look:\n${retired.join("\n")}`);

console.log(
  `Stack site verified: ${pages.length} pages, ${links} local links and ${assets} assets resolve, ${navigated} pages built from the components with the stack bar, no old addresses, Night only.`,
);
