import type { BentoTileProps } from "@hugocxl/components/react";
import { CodeIcon } from "@hugocxl/icons/react/code";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { LayersIcon } from "@hugocxl/icons/react/layers";
import { SearchIcon } from "@hugocxl/icons/react/search";
import { format, iconCatalog, read, versions } from "../lib/site";

export const STYLES = ["duotone", "solid", "stroke"] as const;
const categories = [...new Set(iconCatalog.map((icon) => icon.category))].sort();
export const facts = {
  count: format(iconCatalog.length),
  styles: String(STYLES.length),
  full: format(iconCatalog.filter((icon) => icon.styles.length === STYLES.length).length),
  brands: format(iconCatalog.filter((icon) => icon.category === "Brands").length),
  categories: String(categories.length),
  version: versions.icons,
};

export const leads = {
  styles: (
    <>
      Duotone adds a quiet second tone, Solid brings emphasis and Stroke keeps things light. <strong>{facts.full} icons come in all three</strong>; the {facts.brands} brand marks keep their own look.
    </>
  ),
  features: (
    <>
      Search them by name, switch styles without moving a pixel, and <strong>import one at a time</strong>, so a page ships only the icons it draws.
    </>
  ),
  coverage: (
    <>
      From navigation and files to weather, money and fitness: <strong>{facts.categories} categories on one grid</strong>.
    </>
  ),
  install: (
    <>
      One import per icon in React and React Native, <strong>plain SVG for everything else</strong>, and a Swift package for Apple platforms. The docs cover each.
    </>
  ),
};
export const credit = (
  <>
    Built by <a href="https://github.com/hugocxl">@hugocxl</a>
  </>
);
export const features: BentoTileProps[] = [
  { span: 3, icon: <SearchIcon />, label: "Search", title: "Find the one you need.", description: `Search by name or look through ${facts.categories} categories, from navigation and files to weather, money and fitness.` },
  { span: 3, icon: <LayersIcon />, label: "Styles", title: "Three matching styles.", description: "Switch between Duotone, Solid and Stroke without changing a single shape or size." },
  { span: 3, icon: <CodeIcon />, label: "Platforms", title: "Works where you build.", description: "Plain SVG, JavaScript and React, React Native and Expo, or Swift on Apple platforms." },
  { span: 3, icon: <DownloadIcon />, label: "License", meta: "MIT", metaTone: "ink", title: "Free to use.", description: "The original artwork is MIT licensed. Adapted artwork and brand marks keep their own licenses." },
];

const specimenNames = ["home", "search", "heart", "star", "bell", "calendar", "camera", "music", "cloud", "folder", "mail", "message-circle", "settings", "globe", "map-pin", "sun", "moon", "zap", "coffee", "gift", "bookmark", "clock", "compass", "sparkles"];
const source = (name: string, style: string) => (style === "duotone" ? `icons/icons/${name}.svg` : `icons/icons/styles/${style}/${name}.svg`);
export const specimen = STYLES.map((style) => ({
  name: style[0].toUpperCase() + style.slice(1),
  icons: specimenNames.map((name) => ({ name, svg: read(source(name, style)).trim().replace("<svg ", '<svg aria-hidden="true" focusable="false" ') })),
}));

export const browser = {
  icons: iconCatalog.map((icon) => [icon.name, icon.category, icon.tags.join(" "), icon.styles.length === STYLES.length ? 1 : 0, icon.defaultColor ?? null] as [string, string, string, 0 | 1, string | null]),
  categories: categories.map((name) => ({ name, count: iconCatalog.filter((icon) => icon.category === name).length })),
};
