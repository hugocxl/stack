// The brand page's words, after brand/BRAND.md. JSX lives here, in React, so the .astro page only places it.
import type { BentoTileProps, LinkListItem } from "@hugocxl/components/react";
import { url } from "../lib/site";

export const leads = {
  positioning: (
    <>
      Engineers, designers who code, founders, and the agents working beside them. About native apps, developer tools, design systems and AI agents. <strong>Engineering is the subject, not a costume</strong>: craft you can measure, nothing ornamental.
    </>
  ),
  pillars: (
    <>
      Five pillars decide every trade-off. <strong>When two conflict, the earlier one wins.</strong>
    </>
  ),
  voice: (
    <>
      Calm, plain and exact, like good documentation written by someone who cares. <strong>Short sentences, sentence case, a number wherever a claim is made.</strong> First person on personal surfaces, “you” inside a product.
    </>
  ),
  naming: (
    <>
      <strong>@hugocxl everywhere</strong>: GitHub, npm and social. Products take one short word for what they do; libraries are @hugocxl/&lt;plain-noun&gt;. The wordmark is the name set in type, with no symbol beside it.
    </>
  ),
  identity: (
    <>
      The look is the design system, called Night. In brand terms it is three ideas: <strong>type leads in one weight, Night with one signal, and the stack does the explaining</strong>.
    </>
  ),
  use: (
    <>
      Agents read BRAND.md through the skill in the package. <strong>Install it beside the rest of the stack</strong>, and every project starts from the same rules.
    </>
  ),
};

export const pillars: LinkListItem[] = [
  { title: "Engineering", description: "Show the work. Correct before clever, measured before claimed.", tag: "Numbers, specs, tests", tone: "accent" },
  { title: "Craft", description: "The last 10% is the product. Details people feel before they notice.", tag: "Sounds, type, targets" },
  { title: "Growth", description: "Learn in public and compound. Every project leaves a reusable piece behind.", tag: "Changelogs, packages" },
  { title: "Minimalism", description: "Remove until it breaks, then put one thing back.", tag: "One signal, one fill" },
  { title: "Openness", description: "Default to open source and plain explanations.", tag: "MIT, agent skills" },
].map((pillar, index) => ({ ...pillar, label: `2.${index + 1}`, href: "#pillars" }));

export const identity: BentoTileProps[] = [
  { span: 4, label: "Type", title: "Type leads, in one weight.", description: "Hedvig Letters Serif speaks, Hedvig Letters Sans explains, JetBrains Mono labels. Hierarchy is face, size and ink." },
  { span: 4, label: "Night", meta: "Live", metaTone: "accent", field: "halftone", title: "Night, and one signal.", description: "A near-black, monochrome page with Paper as its inverse. One yellow marks what is live, small and rare." },
  { span: 4, label: "Stack", title: "The stack does the explaining.", description: "Icons label, vectors illustrate, a field of mono glyphs sits behind each hero, sounds confirm every press." },
];

export const credit = (
  <>
    Built by <a href="https://github.com/hugocxl">@hugocxl</a>
  </>
);

export const brandFile = url("brand/BRAND.md");
