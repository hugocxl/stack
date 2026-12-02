// The stack home's words and figures. JSX lives here, in React, so the .astro page only places it.
import { Muted, type BentoTileProps } from "@hugocxl/components/react";
import { ContextualToolbarVector } from "@hugocxl/vectors/react/contextual-toolbar";
import { DesignTokensVector } from "@hugocxl/vectors/react/design-tokens";
import { HandoffVector } from "@hugocxl/vectors/react/handoff";
import { ModularDesignVector } from "@hugocxl/vectors/react/modular-design";
import { TactileFeedbackVector } from "@hugocxl/vectors/react/tactile-feedback";
import { VectorizationVector } from "@hugocxl/vectors/react/vectorization";
import { counts, format, url } from "../lib/site";

export const titles = {
  stack: <>Six libraries. <Muted>One design language.</Muted></>,
  coverage: <>Everything a product needs. <Muted>Nothing from outside.</Muted></>,
  agents: <>Set up a project in one minute. <Muted>Agents included.</Muted></>,
  faq: <>Questions, <Muted>answered.</Muted></>,
};

export const libraries: BentoTileProps[] = [
  { span: 8, label: "01 · Foundation", meta: "Tokens · CSS · Tailwind v4", visual: <DesignTokensVector />, href: url("design-system/"), title: "@hugocxl/design-system", description: "True white and black canvases, one warm orange accent, Allo type, moving hero grids and bento tiles, as CSS, Tailwind and tokens." },
  { span: 4, label: "02 · UI", meta: "React · Web", visual: <ModularDesignVector />, href: url("components/"), title: "@hugocxl/components", description: `${format(counts.components)} typed React components, from buttons and fields to charts, pickers and page blocks.` },
  { span: 4, label: "03 · Labels", meta: "Stroke SVG", visual: <ContextualToolbarVector />, href: url("icons/"), title: "@hugocxl/icons", description: `${format(counts.icons)} rounded icons in three styles that label every action.` },
  { span: 4, label: "04 · Figures", meta: "Isometric SVG", visual: <VectorizationVector />, href: url("vectors/"), title: "@hugocxl/vectors", description: `${format(counts.vectors)} isometric line illustrations that take the color of your text.` },
  { span: 4, label: "05 · Feedback", meta: "Recorded audio", visual: <TactileFeedbackVector />, href: url("sounds/"), title: "@hugocxl/sounds", description: `${format(counts.sounds)} multi-sampled recordings that confirm every press and toggle.` },
  { span: 12, label: "06 · Brand & Voice", visual: <HandoffVector />, href: url("brand/"), title: "@hugocxl/brand", description: "Positioning, five pillars, calm engineering voice, naming, and visual rules that sit above every library in the stack." },
];
