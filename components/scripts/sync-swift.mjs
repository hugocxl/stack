// Bring the design-system tokens and fonts into the Swift sources.
//
//   Sources/Components/Tokens.swift        colors (Paper and Night), type, spacing, radii, layout, motion
//   Sources/Components/Resources/Fonts/    Hedvig Letters Serif, Hedvig Letters Sans, JetBrains Mono (+ italic)
//
// By default it reads the PUBLISHED @hugocxl/design-system the workspace installs (never the
// workspace copy), so the Swift package always matches a version people can install.
//
// Pre-release: while a design-system version is not published yet, `--from <path>` (or the
// DS_PATH environment variable) reads the tokens and fonts from a design-system folder instead,
// such as the workspace copy:
//
//   node scripts/sync-swift.mjs --from ../design-system
//   DS_PATH=../design-system node scripts/sync-swift.mjs --check
//
// Night (design system 0.4.0) was synced this way from the workspace. Once 0.4.0 is published
// and installed, the default path produces the same files again and `--from` is not needed.
//
// Usage: node scripts/sync-swift.mjs [--check] [--from <design-system folder>]
import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const args = process.argv.slice(2);
const check = args.includes("--check");
const fromIndex = args.indexOf("--from");
const from = fromIndex >= 0 ? args[fromIndex + 1] : process.env.DS_PATH;
if (fromIndex >= 0 && !from) throw new Error("--from needs a design-system folder");

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const require = createRequire(join(root, "package.json"));
const designSystem = from ? resolve(process.cwd(), from) : dirname(require.resolve("@hugocxl/design-system/package.json"));
const { version } = JSON.parse(readFileSync(join(designSystem, "package.json"), "utf8"));
const source = from ? `the design-system folder (pre-release, ${version} in its package.json)` : `@hugocxl/design-system ${version}`;
const css = readFileSync(join(designSystem, "system/ds.css"), "utf8");

// Token blocks. Night is the default on :root; Paper is :root[data-theme=light].
function block(selector) {
  const start = css.indexOf(`${selector} {`);
  if (start < 0) return null;
  const body = css.slice(css.indexOf("{", start) + 1, css.indexOf("\n}", start));
  return Object.fromEntries([...body.matchAll(/^\s*--ds-([a-z0-9-]+):\s*([^;]+);/gm)].map((m) => [m[1], m[2].trim()]));
}
const night = block(":root");
const paperOverrides = block(":root[data-theme=light]");
if (!night || !paperOverrides || !night.serif || !night.mono) {
  console.error(
    `${source} predates Night (design system 0.4.0): it has no :root[data-theme=light] block or no serif and mono faces.\n` +
      `Until 0.4.0 is published, sync from the workspace: node scripts/sync-swift.mjs --from ../design-system`,
  );
  process.exit(1);
}
const paper = { ...night, ...paperOverrides };

const camel = (name) => name.replace(/-(\w)/g, (_, c) => c.toUpperCase());
const points = (value) => {
  const match = /^(-?\d*\.?\d+)(rem|px)$/.exec(value.trim());
  if (!match) throw new Error(`Cannot convert ${value} to points`);
  return Number(match[1]) * (match[2] === "rem" ? 16 : 1);
};
const number = (value) => {
  const match = /^(-?\d*\.?\d+)(em)?$/.exec(value.trim());
  if (!match) throw new Error(`Cannot read ${value} as a number`);
  return Number(match[1]);
};
const alias = (value) => value.match(/^var\(--ds-([a-z0-9-]+)\)$/)?.[1];
const resolveVar = (vars, name) => (alias(vars[name]) ? resolveVar(vars, alias(vars[name])) : vars[name]);
const hex = (value) => {
  let match = /^#([0-9a-f]{3})$/i.exec(value);
  if (match) value = `#${[...match[1]].map((c) => c + c).join("")}`;
  match = /^#([0-9a-f]{6})([0-9a-f]{2})?$/i.exec(value);
  if (!match) throw new Error(`Unexpected color ${value}`);
  return `0x${match[1].toUpperCase()}${(match[2] ?? "ff").toUpperCase()}`;
};
const isColor = (name) => /^#[0-9a-f]+$/i.test(resolveVar(night, name) ?? "");
const pick = (prefix) => Object.keys(night).filter((name) => name.startsWith(prefix));
const family = (stack) => stack.split(",")[0].trim().replace(/^"|"$/g, "");
const seconds = (value) => {
  const match = /^(\d*\.?\d+)(ms|s)/.exec(value.trim());
  if (!match) throw new Error(`Cannot read a duration from ${value}`);
  return Number(match[1]) / (match[2] === "ms" ? 1000 : 1);
};

const colorLines = Object.keys(night)
  .filter(isColor)
  .map((role) => `    public static let ${camel(role)} = DSColorToken(light: ${hex(resolveVar(paper, role))}, dark: ${hex(resolveVar(night, role))})`);

// A clamp() is fluid on the web; native screens take its smallest and largest sizes.
const sizeLines = pick("size-").map((name) => {
  const value = night[name];
  const id = camel(name.slice(5));
  const clamp = /^clamp\(([^,]+),.*,([^,]+)\)$/.exec(value);
  if (clamp) return `    public static let ${id} = DSFluidSize(min: ${points(clamp[1])}, max: ${points(clamp[2])})`;
  return `    public static let ${id} = DSFluidSize(min: ${points(value)}, max: ${points(value)})`;
});
const leadingLines = pick("leading-").map((name) => `    public static let ${camel(name.slice(8))}: CGFloat = ${number(night[name])}`);
const trackingLines = pick("tracking-").map((name) => `    public static let ${camel(name.slice(9))}: CGFloat = ${number(night[name])}`);
const spaceLines = pick("space-").map((name) => `    public static let s${name.slice(6)}: CGFloat = ${points(night[name])}`);
const radiusLines = pick("radius-").map((name) => `    public static let ${camel(name.slice(7))}: CGFloat = ${points(night[name])}`);
const layout = ["target", "bar", "measure", "wide", "showcase", "index"].filter((name) => night[name]);
const layoutDocs = {
  target: "The smallest interactive target, as drawn.",
  bar: "The height of the masthead.",
  measure: "The reading column.",
  wide: "A wide column, for tables and figures.",
  showcase: "The widest content, for landing pages.",
  index: "The index column of a section: its mono label beside the content.",
};
const layoutLines = layout.flatMap((name) => [`    /// ${layoutDocs[name]}`, `    public static let ${name}: CGFloat = ${points(night[name])}`]);

const swift = `// Generated by components/scripts/sync-swift.mjs from ${from ? `the workspace design-system ${version} (pre-release)` : `@hugocxl/design-system ${version}`}. Do not edit.
import CoreGraphics

/// The Paper (light) and Night (dark) values of one color role, as 0xRRGGBBAA. Night is the
/// design system's default appearance.
public struct DSColorToken: Sendable, Hashable {
    /// Paper, the light appearance.
    public let light: UInt32
    /// Night, the dark and default appearance.
    public let dark: UInt32
}

/// Every color role of the design system.
public enum DSColorTokens {
${colorLines.join("\n")}
}

/// The three faces: serif speaks, sans explains, mono labels. Each has one weight, 400.
public enum DSFontTokens {
    public static let serif = "${family(night.serif)}"
    public static let sans = "${family(night.sans)}"
    public static let mono = "${family(night.mono)}"
}

/// A type size in points: fluid on the web between \`min\` and \`max\`, fixed when they match.
public struct DSFluidSize: Sendable, Hashable {
    public let min: CGFloat
    public let max: CGFloat
}

/// The type sizes, in points (1rem = 16pt).
public enum DSTypeSize {
${sizeLines.join("\n")}
}

/// Line heights, as multiples of the type size.
public enum DSLeading {
${leadingLines.join("\n")}
}

/// Letter spacing, in em.
public enum DSTracking {
${trackingLines.join("\n")}
}

/// The ten spacing steps, in points (1rem = 16pt).
public enum DSSpace {
${spaceLines.join("\n")}
}

/// Corner radii, in points. Everything is square; only dots, switch tracks and thumbs are round.
public enum DSRadius {
${radiusLines.join("\n")}
}

/// Layout sizes, in points.
public enum DSLayout {
${layoutLines.join("\n")}
}

/// Motion, in seconds.
public enum DSMotion {
    /// Every transition.
    public static let ease: Double = ${seconds(night.ease)}
    /// Sections and cards settling in on first view.
    public static let settle: Double = ${seconds(night.settle ?? night.ease)}
}
`;

const outputs = [[join(root, "Sources/Components/Tokens.swift"), swift]];
const fontsIn = join(designSystem, "system/fonts");
const fontsOut = join(root, "Sources/Components/Resources/Fonts");
const fonts = readdirSync(fontsIn).filter((file) => /\.(woff2|txt)$/.test(file));

const stale = [];
for (const [path, content] of outputs) {
  const current = existsSync(path) ? readFileSync(path, "utf8") : null;
  if (current === content) continue;
  if (check) stale.push(path);
  else writeFileSync(path, content);
}
mkdirSync(fontsOut, { recursive: true });
for (const font of fonts) {
  const from = join(fontsIn, font);
  const target = join(fontsOut, font);
  if (existsSync(target) && readFileSync(target).equals(readFileSync(from))) continue;
  if (check) stale.push(target);
  else copyFileSync(from, target);
}
for (const file of readdirSync(fontsOut)) {
  if (fonts.includes(file)) continue;
  if (check) stale.push(join(fontsOut, file));
  else rmSync(join(fontsOut, file));
}
if (stale.length) {
  console.error(`Out of date with ${source}; run node scripts/sync-swift.mjs${from ? ` --from ${from}` : ""}:\n  ${stale.join("\n  ")}`);
  process.exit(1);
}
console.log(check ? `Swift tokens and fonts match ${source}.` : `Synced Swift tokens and fonts from ${source}.`);
