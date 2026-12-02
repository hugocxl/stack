// The components site's data: recipes in group order and every live example, shared with the
// components package's own examples (components/website/examples*.tsx).
import recipesJson from "@hugocxl/components/recipes.json";
import { examples as baseExamples, type RecipeExamples } from "../../../../components/website/examples";
import { moreExamples } from "../../../../components/website/examples-more";
import type { Recipe } from "../../lib/site";

export const groups: { id: string; title: string; text: string }[] = [
  { id: "foundations", title: "Foundations", text: "Theme, typography, and surface tokens." },
  { id: "actions", title: "Actions", text: "Buttons in eight emphases and five sizes, icon buttons, toggles and links." },
  { id: "inputs", title: "Inputs", text: "Fields, numbers, files, comboboxes, dates, codes, switches and segmented controls." },
  { id: "navigation", title: "Navigation", text: "Tabs, menus, sidebars, popovers, context menus, pages and the command menu." },
  { id: "feedback", title: "Feedback", text: "Status, notices, banners, toasts, dialogs, alerts, tooltips, sheets and loading." },
  { id: "instruments", title: "Instruments and charts", text: "Meters, knobs, sliders, readouts, and line, area, bar, pie, radar and radial charts." },
  { id: "content", title: "Content", text: "Text, badges, avatars, stats, lists, tables, messages, carousels and code." },
  { id: "layout", title: "Layout", text: "Page and app shells, split views, action bars, primitives, mastheads and footers." },
  { id: "blocks", title: "Blocks", text: "Hero grids, section heads, cards, bento tiles, link lists and closers." },
];

const all = (recipesJson as Recipe[]).filter((recipe) => recipe.platforms.react);
export const ordered = groups.flatMap((group) => all.filter((recipe) => recipe.group === group.id));
export const swiftCount = (recipesJson as Recipe[]).filter((recipe) => recipe.platforms.swift).length;

export const examples: Record<string, RecipeExamples> = { ...baseExamples };
for (const [name, entry] of Object.entries(moreExamples)) {
  const base = examples[name];
  examples[name] = base ? { ...base, examples: [...base.examples, ...entry.examples] } : entry;
}

export const wide = new Set([
  "hero", "hero-grid", "bento-grid", "docs-shell", "accordion", "meter", "slider", "readout", "list", "table", "figure", "figure-grid",
  "code-block", "masthead", "footer", "notice", "progress", "knob", "subnav", "section-head", "stats", "link-list", "closer", "tabs",
  "card", "timeline", "steps", "toast", "file-drop", "combobox", "date-picker", "calendar", "banner", "context-menu", "carousel",
  "message", "app-shell", "split-view", "action-bar", "reorder-list", "selection-list", "line-chart", "area-chart", "bar-chart",
  "pie-chart", "number-field", "example", "columns", "page-section",
]);
