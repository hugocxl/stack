// The stack home's words. JSX lives here, in React, so the .astro page only places it.
import type { BentoTileProps, LinkListItem } from "@hugocxl/components/react";
import { feedback } from "@hugocxl/sounds";
import { counts, format, url } from "../lib/site";

export const hero = {
  headline: "One stack for everything I ship",
  lead: "A brand, a design system, React components, icons, vectors and sounds. I write the rules once and every project, and every agent working on it, builds from them.",
  command: "pnpm add @hugocxl/components",
};

/** The numbered sections: an index label, a serif title, a muted lead with one phrase in ink. */
export const sections = {
  brand: {
    index: "01 · Brand",
    title: "The rules come first.",
    lead: (
      <>
        Before a color or a typeface there is a voice: calm, plain and exact. <strong>Five pillars decide every trade-off</strong>, and every library below follows them.
      </>
    ),
  },
  system: {
    index: "02 · Design system",
    title: "One look, written down.",
    lead: (
      <>
        Night by default, Paper when you ask. A serif that speaks, a sans that explains and a mono that labels, <strong>square corners and hairlines instead of surfaces</strong>, and one yellow signal used rarely.
      </>
    ),
  },
  components: {
    index: "03 · Components",
    title: `${format(counts.components)} components, one recipe each.`,
    lead: (
      <>
        Every component is written down before it is built: its anatomy, states, tokens and rules. <strong>React and SwiftUI build the same recipe</strong>, so a screen reads the same on both.
      </>
    ),
  },
  icons: {
    index: "04 · Icons",
    title: "A label for every action.",
    lead: (
      <>
        {format(counts.icons)} rounded icons on one 16 px grid, <strong>in Duotone, Solid and Stroke</strong>. They name what people can do, never decorate.
      </>
    ),
  },
  vectors: {
    index: "05 · Vectors",
    title: "A picture for every state.",
    lead: (
      <>
        {format(counts.vectors)} isometric line drawings, from an empty inbox to a payment that failed. <strong>The lines take the color of the text around them</strong>, in either theme.
      </>
    ),
  },
  sounds: {
    index: "06 · Sounds",
    title: "A sound for every press.",
    lead: (
      <>
        {format(counts.sounds)} recorded switches, keys and latches, <strong>4 to 8 samples each</strong>, so the tenth click sounds as real as the first. Links stay silent.
      </>
    ),
  },
  agents: {
    index: "07 · Agents",
    title: "Agents read the same rules.",
    lead: (
      <>
        Every package ships its own skill. <strong>One command writes them into your project</strong>, and another checks the work for raw colors, missing icons and drift.
      </>
    ),
  },
};

export const pillars: LinkListItem[] = [
  { title: "Engineering", description: "Show the work. Correct before clever, measured before claimed.", tag: "First" },
  { title: "Craft", description: "The last 10% is the product: recorded sounds, optical type, 44 px targets.", tag: "Detail" },
  { title: "Growth", description: "Learn in public. Every project leaves a reusable piece behind.", tag: "Compound" },
  { title: "Minimalism", description: "Remove until it breaks, then put one thing back.", tag: "One signal" },
  { title: "Openness", description: "MIT licenses, public repositories and agent skills in every package.", tag: "MIT" },
].map((pillar, index) => ({ ...pillar, label: `1.${index + 1}`, href: url("brand/#pillars"), tone: index === 0 ? "accent" : undefined }));

export const systemCells: BentoTileProps[] = [
  { span: 8, rows: 2, label: "Night", meta: "Default", metaTone: "accent", field: "halftone", title: "Near black, white ink, grey for everything else.", description: "Paper is the exact inverse, one switch away. The system never picks it for you." },
  { span: 4, label: "Type", title: "Hedvig Letters Serif.", description: "Headlines, leads and names, at one weight. Hierarchy is size and ink, never bold." },
  { span: 4, label: "Labels", title: "JetBrains Mono.", description: "Code, commands, indices and numbers, with tabular figures." },
  { span: 4, label: "Corners", title: "Square.", description: "Only dots, switches and avatars stay round." },
  { span: 4, label: "Separation", title: "Hairlines, not surfaces.", description: "Cells share 1 px borders, with no gaps and no shadows." },
  { span: 4, label: "Signal", meta: "Live", metaTone: "accent", title: "One yellow, used rarely.", description: "The live dot, the current tick, the focus of a chart. Never a fill." },
  { span: 12, label: "Reference", href: url("design-system/"), title: "Read DESIGN.md →", description: "Tokens, type, layout, page recipes and the components every page is built from." },
];

export const iconCells: BentoTileProps[] = [
  { span: 4, label: "Browse", field: "bloom", href: url("icons/browse.html"), title: "Find the one you need →", description: "Search by name or tag, preview it in three styles and copy the import." },
  { span: 4, label: "Styles", meta: "3", title: "Duotone, Solid, Stroke.", description: "The same shapes and sizes in each, so switching never moves a pixel." },
  { span: 4, label: "Platforms", title: "Wherever you build.", description: "SVG, JavaScript, React, React Native and Swift, one import per icon." },
];

export const sounds: LinkListItem[] = [
  { title: "Keys", description: "A soft mechanical keyboard, with its own space bar and knob.", tag: "hi75-soft" },
  { title: "Buttons", description: "A controller's snappy press and release.", tag: "ps5-snappy" },
  { title: "Toggles", description: "A guitar pedal switch, on and off.", tag: "guitar-toggle-on" },
  { title: "Latches", description: "A camera door and a lock, closing.", tag: "camera-latch" },
  { title: "Haptics", description: "iOS-style feedback mapped to recordings, with vibration where the device can.", tag: `${Object.keys(feedback).length} kinds` },
].map((row, index) => ({ ...row, label: `6.${index + 1}`, href: url("sounds/listen.html") }));


export const credit = (
  <>
    Built by <a href="https://github.com/hugocxl">@hugocxl</a>
  </>
);
