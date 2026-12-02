// Server-render every React component and check the markup the recipes ask for.
import assert from "node:assert/strict";
import test from "node:test";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import * as C from "@hugocxl/components/react";

const html = (element) => renderToStaticMarkup(element);

test("button variants, icons and links", () => {
  assert.match(html(h(C.Button, null, "Go")), /<button[^>]*class="dsc-button"[^>]*data-variant="primary"[^>]*type="button"|type="button"[^>]*class="dsc-button"/);
  assert.match(html(h(C.Button, { variant: "ghost" }, "Go")), /data-variant="ghost"/);
  const link = html(h(C.Button, { href: "/docs", target: "_blank" }, "Docs"));
  assert.match(link, /^<a /);
  assert.match(link, /rel="noopener noreferrer"/);
  assert.match(html(h(C.Button, { icon: h("svg", { className: "x" }) }, "Go")), /class="dsc-icon x"/);
});

test("icon buttons always have a label", () => {
  const markup = html(h(C.IconButton, { label: "Close", icon: h("svg") }));
  assert.match(markup, /aria-label="Close"/);
  assert.match(markup, /title="Close"/);
});

test("text fields tie the label, help and error to the input", () => {
  const markup = html(h(C.TextField, { id: "email", label: "Email", error: "Add the rest" }));
  assert.match(markup, /<label class="dsc-field-label" for="email">Email<\/label>/);
  assert.match(markup, /aria-invalid="true"/);
  assert.match(markup, /aria-describedby="email-help"/);
  assert.match(markup, /id="email-help"[^>]*data-status="error"/);
  assert.match(html(h(C.TextField, { label: "Message", multiline: true })), /<textarea/);
});

test("checkbox, switch and radio use native inputs", () => {
  assert.match(html(h(C.Checkbox, { label: "Notes" })), /type="checkbox"/);
  assert.match(html(h(C.Switch, { label: "Sounds" })), /role="switch"/);
  const radios = html(h(C.RadioGroup, { label: "Plan", value: "b", onValueChange() {}, options: [{ value: "a", label: "A" }, { value: "b", label: "B" }] }));
  assert.equal((radios.match(/type="radio"/g) ?? []).length, 2);
  assert.match(radios, /<legend>Plan<\/legend>/);
  assert.match(radios, /checked="" value="b"/);
});

test("segmented control is a radio group with one tab stop", () => {
  const markup = html(h(C.SegmentedControl, { label: "Period", value: "w", onValueChange() {}, options: [{ value: "d", label: "Day" }, { value: "w", label: "Week" }] }));
  assert.match(markup, /role="radiogroup" aria-label="Period"/);
  assert.equal((markup.match(/tabindex="0"/g) ?? []).length, 1);
  assert.match(markup, /aria-checked="true" tabindex="0"[^>]*>Week/);
});

test("status and notice carry their tone and role", () => {
  assert.match(html(h(C.Status, { tone: "success" }, "Live")), /data-tone="success"/);
  assert.match(html(h(C.Notice, { tone: "error", title: "Failed" })), /role="alert"/);
  assert.match(html(h(C.Notice, { tone: "info", title: "Heads up" })), /role="status"/);
});

test("status is the tag: a dot and words, in ink, the live signal or a status hue", () => {
  assert.equal(html(h(C.Status, { tone: "ink" }, "On device")), '<span class="dsc-status" data-tone="ink" data-appearance="label"><span class="dsc-status-dot" aria-hidden="true"></span>On device</span>');
  assert.match(html(h(C.Status, { appearance: "mono", pulse: true }, "v0.4.0")), /data-tone="accent" data-appearance="mono" data-pulse=""/);
  // Notices show a status dot and the state's name above the title; the icon is opt-in.
  const notice = html(h(C.Notice, { tone: "warning", title: "Check the token" }));
  assert.match(notice, /<p class="dsc-notice-label"><span class="dsc-status-dot" aria-hidden="true"><\/span>Warning<\/p><p class="dsc-notice-title">Check the token<\/p>/);
  assert.doesNotMatch(html(h(C.Notice, { title: "x", label: false })), /dsc-notice-label/);
  assert.match(html(h(C.Notice, { tone: "error", title: "x", mark: "icon" })), /^<div[^>]*data-mark="icon"[^>]*><svg/);
  assert.match(html(h(C.Banner, { tone: "info" }, "Released")), /<span class="dsc-status-dot" aria-hidden="true"><\/span><p class="dsc-banner-text">Released/);
  assert.match(html(h(C.Meter, { value: 0.5 })), /data-tone="ink"/);
});

test("command chips and code blocks copy only the command", () => {
  const chip = html(h(C.Command, { command: "pnpm add @hugocxl/components" }));
  assert.match(chip, /^<div class="dsc-command"><span class="dsc-command-prompt" aria-hidden="true">\$<\/span><code class="dsc-command-text">pnpm add @hugocxl\/components<\/code><span class="dsc-command-caret" aria-hidden="true"><\/span><button type="button" class="dsc-command-copy" aria-label="Copy the command" title="Copy the command"><svg/);
  assert.match(chip, /<span class="dsc-visually-hidden" aria-live="polite"><\/span><\/div>$/);
  const bare = html(h(C.Command, { command: "ls", prompt: false, caret: false, copyable: false, size: "sm" }));
  assert.equal(bare, '<div class="dsc-command" data-size="sm"><code class="dsc-command-text">ls</code></div>');
  const code = html(h(C.CodeBlock, { code: "pnpm i\npnpm test", prompt: true, label: "Shell", copyLabel: "Copy the command" }));
  assert.match(code, /<span class="dsc-code-label">Shell<\/span>/);
  assert.equal((code.match(/<span class="dsc-code-prompt" aria-hidden="true">\$ <\/span>/g) ?? []).length, 2);
  assert.match(code, /<button type="button" class="dsc-code-copy" aria-live="polite"><svg[^>]*class="dsc-icon"[^>]*>.*<\/svg>Copy the command<\/button>/);
});

test("go-links and buttons end in a text arrow", () => {
  assert.match(html(h(C.Button, { arrow: true }, "Open docs")), /Open docs<span class="dsc-arrow" aria-hidden="true">→<\/span><\/button>/);
  assert.match(html(h(C.Link, { href: "/a", arrow: true }, "Read")), /Read<span class="dsc-arrow" aria-hidden="true">→<\/span><\/a>/);
  const external = html(h(C.Link, { href: "https://x.dev", external: true }, "x"));
  assert.match(external, /target="_blank"/);
  assert.match(external, /<span class="dsc-link-external" aria-hidden="true">↗<\/span><span class="dsc-visually-hidden">\(opens in a new tab\)<\/span>/);
  assert.match(html(h(C.List, { items: [{ title: "Docs", href: "/docs" }] })), /<span class="dsc-list-trailing"><span class="dsc-arrow" aria-hidden="true">→<\/span><\/span>/);
  assert.match(html(h(C.Text, { variant: "eyebrow" }, "01 · Listen")), /^<p class="dsc-text" data-variant="eyebrow">01 · Listen<\/p>$/);
});

test("Night is the default theme; only a stored choice turns the page to Paper", () => {
  // Night carries no attribute: the script only ever sets Paper, from a stored choice.
  assert.match(C.themeScript, /==="light"\)document\.documentElement\.dataset\.theme="light"/);
  assert.doesNotMatch(C.themeScript, /"dark"/);
  assert.doesNotMatch(C.themeScript, /prefers-color-scheme/);
});

test("progress exposes its value", () => {
  assert.match(html(h(C.Progress, { value: 0.5, label: "Upload" })), /aria-valuenow="50"/);
  assert.doesNotMatch(html(h(C.Progress, { label: "Working" })), /aria-valuenow/);
});

test("content components", () => {
  assert.match(html(h(C.Title, { byline: "Team" }, "Name")), /<hgroup class="dsc-title"><h1>Name<\/h1><p>Team<\/p><\/hgroup>/);
  const hero = html(h(C.Hero, { eyebrow: "Fieldwork", accent: "every day.", subhead: "Notes.", primary: { label: "Download", href: "/download" }, secondary: { label: "Docs", href: "/docs" } }, "Ship"));
  assert.match(hero, /<section class="dsc-hero"><p class="dsc-eyebrow">Fieldwork<\/p><h1 class="dsc-hero-headline">Ship <span class="dsc-accent">every day.<\/span><\/h1>/);
  assert.match(hero, /<div class="dsc-hero-foot"><p class="dsc-hero-subhead">Notes.<\/p><div class="dsc-actions">/);
  assert.match(hero, /<a class="dsc-button" data-variant="primary" href="\/download">Download<span class="dsc-arrow" aria-hidden="true">→<\/span><\/a>/);
  assert.match(hero, /<a class="dsc-more" href="\/docs">Docs<span class="dsc-arrow" aria-hidden="true">→<\/span><\/a>/);
  // The Night hero: a muted period and the command chip on the right of the row.
  const night = html(h(C.Hero, { period: true, subhead: "Components.", command: "pnpm add @hugocxl/components" }, "Build calm interfaces"));
  assert.match(night, /<h1 class="dsc-hero-headline">Build calm interfaces<span class="dsc-hero-period">.<\/span><\/h1>/);
  assert.match(night, /<div class="dsc-actions"><div class="dsc-command">/);
  // The statement is a deprecated alias that draws the hero's headline.
  assert.match(html(h(C.Statement, { accent: "every day." }, "Ship")), /<h1 class="dsc-hero-headline">Ship <span class="dsc-accent">every day.<\/span><\/h1>/);
  assert.match(html(h(C.Section, { heading: "About" }, "x")), /<section class="dsc-section"><h2>About<\/h2>/);
  const table = html(h(C.Table, { columns: [{ label: "A" }, { label: "B" }], rows: [["r", "1"]] }));
  assert.match(table, /<th scope="row"[^>]*>r<\/th>/);
  const list = html(h(C.List, { items: [{ title: "Billing", href: "/billing" }] }));
  assert.match(list, /<a class="dsc-list-action" href="\/billing">/);
  assert.match(html(h(C.FigureGrid, { items: [{ media: h("svg"), title: "A" }, { media: h("svg"), title: "B" }] })), /--dsc-cols:2/);
});

test("page shell", () => {
  const markup = html(
    h(C.Page, { masthead: h(C.Masthead, { wordmark: "Fieldwork", links: [{ label: "Docs", href: "/docs" }] }), footer: h(C.Footer, { links: [{ label: "Docs", href: "/docs" }] }) }, "content"),
  );
  assert.match(markup, /class="dsc-page" data-layout="plain"/);
  assert.match(markup, /<main><article class="dsc-column dsc-opening">content<\/article><\/main>/);
  assert.match(markup, /aria-label="Switch theme"/);
});

test("masthead and footer follow the design system's nav bar and footer", () => {
  const icon = h("svg");
  const masthead = html(
    h(C.Masthead, {
      wordmark: "@hugocxl",
      href: "../",
      links: [{ label: "Brand", href: "../brand/", icon, current: true }],
      menu: { label: "Libraries", icon, items: [{ label: "Icons", href: "../icons/", icon, description: "Label what people can do" }] },
      pageLink: { label: "GitHub", href: "https://github.com/hugocxl" },
      sound: { on: false, onChange() {} },
    }),
  );
  assert.match(masthead, /^<header class="dsc-masthead"><a class="dsc-wordmark" href="..\/">@hugocxl<\/a><nav aria-label="Main">/);
  assert.match(masthead, /<a href="..\/brand\/" aria-current="page"><svg class="dsc-icon"><\/svg>Brand<\/a>/);
  assert.match(masthead, /<details class="dsc-menu"><summary><svg class="dsc-icon"><\/svg>Libraries<svg[^>]*class="dsc-icon"/);
  assert.match(masthead, /<div class="dsc-menu-panel"><a href="..\/icons\/"><svg class="dsc-icon"><\/svg><strong>Icons<\/strong><small>Label what people can do<\/small><\/a>/);
  assert.match(masthead, /<\/nav><a class="dsc-masthead-link" href="https:\/\/github.com\/hugocxl">GitHub<span class="dsc-arrow" aria-hidden="true">→<\/span><\/a>/);
  assert.match(masthead, /aria-label="Sound" aria-pressed="false"/);
  assert.match(masthead, /aria-label="Switch theme"/);
  const footer = html(h(C.Footer, { links: [{ label: "© 2026 Hugo Corta" }], secondary: [{ label: "npm", href: "https://www.npmjs.com/~hugocxl" }] }));
  assert.equal(footer, '<footer class="dsc-footer"><ul><li>© 2026 Hugo Corta</li></ul><ul><li><a href="https://www.npmjs.com/~hugocxl">npm</a></li></ul></footer>');
});

test("instruments expose their values", () => {
  const meter = html(h(C.Meter, { label: "CPU", value: 0.68, segments: 10 }));
  assert.match(meter, /role="meter"[^>]*aria-valuenow="68"/);
  assert.equal((meter.match(/data-lit=""/g) ?? []).length, 7);
  const knob = html(h(C.Knob, { label: "Tone", defaultValue: 30 }));
  assert.match(knob, /role="slider"[^>]*aria-valuemin="0"[^>]*aria-valuemax="100"[^>]*aria-valuenow="30"/);
  const slider = html(h(C.Slider, { label: "EV", min: -3, max: 3, step: 0.5, value: 1, format: (v) => `+${v}` }));
  assert.match(slider, /aria-valuetext="\+1"/);
  assert.match(slider, /class="dsc-slider-pointer" style="left:66.66/);
  const slide = html(h(C.SlideSwitch, { label: "Output", defaultValue: "cue", options: [{ value: "main", label: "Main" }, { value: "cue", label: "Cue" }] }));
  assert.match(slide, /role="radiogroup"/);
  assert.match(slide, /aria-checked="true" tabindex="0"[^>]*>.*Cue/);
  assert.match(html(h(C.Readout, { label: "ISO", value: 250, onPress() {}, selected: true })), /<button[^>]*aria-pressed="true"/);
  assert.match(html(h(C.Readout, { label: "Lens", value: "24", unit: "mm", dim: true })), /data-dim=""/);
});

test("navigation components carry their landmarks and current state", () => {
  const subnav = html(h(C.Subnav, { name: "Icons", links: [{ label: "Browse", href: "/browse", current: true }] }));
  assert.match(subnav, /<nav aria-label="Icons" class="dsc-subnav">/);
  assert.match(subnav, /href="\/browse" aria-current="page"/);
  const crumbs = html(h(C.Breadcrumb, { items: [{ label: "Projects", href: "/p" }, { label: "Settings" }] }));
  assert.match(crumbs, /aria-label="Breadcrumb"/);
  assert.match(crumbs, /<span aria-current="page">Settings<\/span>/);
  const pages = html(h(C.Pagination, { page: 5, pages: 12, onPageChange() {} }));
  assert.match(pages, /aria-current="page" aria-label="Page 5"/);
  assert.match(pages, /aria-label="Page 1"/);
  assert.match(pages, /aria-label="Page 12"/);
  assert.match(pages, /…/);
  const tabs = html(h(C.Tabs, { label: "View", items: [{ value: "a", label: "A", content: "One" }, { value: "b", label: "B", content: "Two" }] }));
  assert.match(tabs, /role="tablist" aria-label="View"/);
  assert.equal((tabs.match(/role="tab"/g) ?? []).length, 2);
  assert.equal((tabs.match(/tabindex="0"/g) ?? []).length, 2); // the selected tab and its panel
  assert.match(tabs, /role="tabpanel"[^>]*>One/);
  assert.doesNotMatch(tabs, />Two</);
  const menu = html(h(C.Menu, { ariaLabel: "More", icon: h("svg"), items: [{ label: "Rename" }] }));
  assert.match(menu, /aria-haspopup="menu"/);
  assert.match(menu, /aria-expanded="false"/);
  assert.match(menu, /aria-label="More"/);
});

test("display components", () => {
  assert.match(html(h(C.Badge, { tone: "success" }, "Live")), /class="dsc-badge" data-tone="success"><span class="dsc-status-dot"/);
  assert.match(html(h(C.Badge, { onRemove() {} }, "Design")), /aria-label="Remove Design"/);
  assert.match(html(h(C.Kbd, { keys: ["⌘", "K"] })), /<kbd class="dsc-kbd-group"><kbd class="dsc-kbd">⌘<\/kbd><kbd class="dsc-kbd">K<\/kbd><\/kbd>/);
  const avatar = html(h(C.Avatar, { name: "Ana Lima" }));
  assert.match(avatar, /role="img" aria-label="Ana Lima"/);
  assert.match(avatar, />AL</);
  assert.match(html(h(C.AvatarGroup, { people: [{ name: "A B" }, { name: "C D" }, { name: "E F" }], max: 2 })), /aria-label="1 more"/);
  assert.match(html(h(C.Stats, { items: [{ value: "3", label: "Regions" }] })), /<strong>3<\/strong><span>Regions<\/span>/);
  assert.match(html(h(C.SpecList, { items: [{ label: "Size", value: "4 MB" }] })), /<dt>Size<\/dt><dd>4 MB<\/dd>/);
  const steps = html(h(C.Steps, { current: 1, steps: [{ label: "One" }, { label: "Two" }, { label: "Three" }] }));
  assert.match(steps, /data-state="done"/);
  assert.match(steps, /data-state="current" aria-current="step"/);
  assert.match(html(h(C.Spinner, {})), /role="status" aria-label="Loading"/);
  assert.match(html(h(C.Skeleton, {})), /aria-hidden="true"/);
  assert.match(html(h(C.Card, { title: "GitHub", href: "/gh" })), /<h3><a href="\/gh">GitHub<\/a><\/h3>/);
  const links = html(h(C.LinkList, { items: [{ title: "Docs", href: "/docs" }] }));
  assert.match(links, /<span class="dsc-links-label">01<\/span>/);
  const closer = html(h(C.Closer, { title: "Start", links: [{ title: "A", href: "/a" }, { title: "B", href: "/b" }] }));
  assert.match(closer, /class="dsc-closer"/);
  assert.match(closer, /data-size="compact"/);
  assert.match(html(h(C.SectionHead, { index: "(01) Approach", title: "Hello" })), /<p class="dsc-section-index">\(01\) Approach<\/p><div><h2>Hello<\/h2>/);
  assert.match(html(h(C.EmptyState, { title: "Nothing yet" })), /class="dsc-empty-title">Nothing yet/);
});

test("inputs and overlays", () => {
  const search = html(h(C.SearchField, { label: "Search" }));
  assert.match(search, /role="search"/);
  assert.match(search, /<label class="dsc-visually-hidden"/);
  assert.match(search, /type="search"/);
  const otp = html(h(C.OtpField, { label: "Code", length: 4 }));
  assert.match(otp, /<legend class="dsc-field-label">Code<\/legend>/);
  assert.equal((otp.match(/<input/g) ?? []).length, 4);
  assert.match(otp, /autoComplete="one-time-code"|autocomplete="one-time-code"/);
  const tip = html(h(C.Tooltip, { content: "Share" }, h("button", null, "S")));
  assert.match(tip, /<button aria-describedby="([^"]+)">S<\/button><span role="tooltip" id="\1"/);
  assert.match(html(h(C.Toast, { tone: "error", title: "Failed" })), /role="alert"/);
  assert.match(html(h(C.Toast, { tone: "success", title: "Saved" })), /role="status"/);
  assert.match(html(h(C.Sheet, { open: false, onClose() {}, title: "Filters" })), /<dialog class="dsc-sheet" data-side="end" aria-labelledby/);
});

test("buttons take eight emphases, five sizes and a loading state", () => {
  assert.match(html(h(C.Button, { variant: "destructive", size: "lg" }, "Delete")), /data-variant="destructive"[^>]*data-size="lg"/);
  assert.doesNotMatch(html(h(C.Button, null, "Go")), /data-size/);
  const loading = html(h(C.Button, { loading: true }, "Saving"));
  assert.match(loading, /aria-busy="true"/);
  assert.match(loading, /disabled=""/);
  assert.match(loading, /class="dsc-spinner"/);
  assert.match(html(h(C.Button, { href: "/x", disabled: true }, "Go")), /tabindex="-1"/);
  assert.match(html(h(C.IconButton, { label: "Copy", icon: h("svg"), size: "sm", variant: "secondary" })), /data-variant="secondary"[^>]*data-size="sm"/);
});

test("toggles say whether they are pressed", () => {
  assert.match(html(h(C.Toggle, { label: "Bold", icon: h("svg"), defaultPressed: true })), /aria-pressed="true"[^>]*aria-label="Bold"/);
  const group = html(h(C.ToggleGroup, { label: "Formatting", defaultValue: ["b"], items: [{ value: "b", label: "Bold" }, { value: "i", label: "Italic" }] }));
  assert.match(group, /role="group" aria-label="Formatting"/);
  assert.equal((group.match(/aria-pressed="true"/g) ?? []).length, 1);
});

test("fields take sizes, affixes and the underline variant", () => {
  const field = html(h(C.TextField, { label: "Width", size: "lg", trailing: "px", variant: "underline" }));
  assert.match(field, /data-size="lg"/);
  assert.match(field, /data-variant="underline"/);
  assert.match(field, /class="dsc-field-affix">px/);
  assert.match(html(h(C.Checkbox, { label: "All", indeterminate: true })), /aria-checked="mixed"/);
  assert.match(html(h(C.Switch, { label: "Sounds", size: "sm" })), /data-size="sm"/);
});

test("number fields are spinbuttons with their limits", () => {
  const markup = html(h(C.NumberField, { label: "Seats", defaultValue: 3, min: 1, max: 5 }));
  assert.match(markup, /role="spinbutton"/);
  assert.match(markup, /aria-valuenow="3"/);
  assert.match(markup, /aria-valuemin="1"/);
  assert.match(markup, /aria-label="Increase"/);
});

test("pickers wire up their popups", () => {
  const combo = html(h(C.Combobox, { label: "Country", options: [{ value: "es", label: "Spain" }], defaultValue: "es" }));
  assert.match(combo, /role="combobox"/);
  assert.match(combo, /aria-expanded="false"/);
  assert.match(combo, /value="Spain"/);
  const calendar = html(h(C.Calendar, { defaultValue: new Date(2026, 11, 1) }));
  assert.match(calendar, /role="grid"/);
  assert.equal((calendar.match(/role="gridcell"/g) ?? []).length, 42);
  assert.match(calendar, /aria-pressed="true"/);
  assert.match(html(h(C.DatePicker, { label: "Due" })), /aria-haspopup="dialog"/);
});

test("alert dialogs, banners and file drops", () => {
  assert.match(html(h(C.AlertDialog, { open: false, title: "Delete?", confirmLabel: "Delete", destructive: true, onCancel() {}, onConfirm() {} })), /role="alertdialog"[\s\S]*data-variant="destructive"/);
  assert.match(html(h(C.Banner, { tone: "warning" }, "Delayed")), /role="alert"/);
  assert.match(html(h(C.FileDrop, { label: "Files" })), /type="file"/);
});

test("navigation additions", () => {
  const sidebar = html(h(C.Sidebar, { label: "Main", sections: [{ items: [{ label: "Home", href: "/", current: true }, { label: "Projects", items: [{ label: "A", href: "/a" }] }] }] }));
  assert.match(sidebar, /<nav[^>]*aria-label="Main"/);
  assert.match(sidebar, /aria-current="page"/);
  assert.match(sidebar, /aria-expanded="false"/);
  assert.match(html(h(C.PageIndicator, { count: 3, value: 1 })), /aria-label="Pages: 2 of 3"/);
  assert.match(html(h(C.Tabs, { label: "T", variant: "pill", orientation: "vertical", items: [{ value: "a", label: "A", content: "x" }] })), /aria-orientation="vertical"/);
});

test("patterns", () => {
  assert.match(html(h(C.Carousel, { label: "Features" }, h("p", null, "1"), h("p", null, "2"))), /aria-roledescription="carousel"/);
  assert.match(html(h(C.MessageList, { label: "Chat" }, h(C.Message, { direction: "out" }, "Hi"))), /role="log"[\s\S]*data-direction="out"/);
  assert.equal(html(h(C.ActionBar, { count: 0, onClear() {} }, "x")), "");
  assert.match(html(h(C.ActionBar, { count: 2, noun: ["file", "files"], onClear() {} }, "x")), /2 files selected/);
  assert.match(html(h(C.SplitView, { label: "Resize", start: "a", end: "b" })), /role="separator"[^>]*aria-valuenow="40"/);
  const reorder = html(h(C.ReorderList, { label: "Steps", items: [{ id: "a", label: "One" }], onReorder() {} }));
  assert.match(reorder, /aria-label="Move One"/);
  const selection = html(h(C.SelectionList, { label: "Files", items: [{ id: "a", label: "A" }, { id: "b", label: "B" }], value: ["a"], onValueChange() {} }));
  assert.match(selection, /aria-checked="mixed"/);
});

test("charts are labelled figures with a data table", () => {
  const series = [{ key: "a", label: "A" }, { key: "b", label: "B" }];
  const data = [{ label: "Mon", a: 1, b: 2 }, { label: "Tue", a: 3, b: 4 }];
  for (const Chart of [C.LineChart, C.AreaChart, C.BarChart, C.RadarChart]) {
    const markup = html(h(Chart, { label: "Visits", series, data }));
    assert.match(markup, /<figure class="dsc-chart[^"]*" aria-label="Visits"/);
    assert.match(markup, /<table class="dsc-visually-hidden"><caption>Visits<\/caption>/);
    assert.match(markup, /class="dsc-chart-legend"/);
  }
  const pie = html(h(C.PieChart, { label: "Plans", data: [{ label: "Free", value: 3 }, { label: "Pro", value: 1 }] }));
  assert.match(pie, /75%/);
  assert.match(html(h(C.Sparkline, { label: "Rising", values: [1, 2, 3] })), /role="img" aria-label="Rising"/);
});

test("page building blocks render on the server", () => {
  assert.match(html(h(C.Showcase, null, "x")), /^<div class="dsc-showcase">x<\/div>$/);
  const section = html(h(C.PageSection, { id: "styles", index: "(01) Styles", title: "Three styles." }, "x"));
  assert.match(section, /<section id="styles" class="dsc-page-section">/);
  assert.match(section, /\(01\) Styles/);
  assert.match(html(h(C.BentoTile, { span: 3, label: "01", meta: "SVG", title: "Icons", href: "/icons/" })), /data-span="3"[\s\S]*dsc-bento-head[\s\S]*href="\/icons\/"/);
  assert.match(html(h(C.Swatch, { color: "#0071e3" })), /background:#0071e3[\s\S]*<code>#0071e3<\/code>/);
  assert.match(html(h(C.Inline, { gap: 2, justify: "between" }, "a")), /class="dsc-inline"[^>]*data-justify="between"[^>]*style="--dsc-gap:var\(--ds-space-2\)"/);
  assert.match(html(h(C.Columns, { min: "10rem" }, "a")), /--dsc-min:10rem/);
  assert.match(html(h(C.Example, { code: "<Button />" }, h(C.Button, null, "Go"))), /role="tablist"[\s\S]*class="dsc-example-stage"/);
  const glyphs = html(h(C.GlyphGrid, { label: "Icons", items: [{ name: "bold", glyph: h("svg") }], onSelect() {} }));
  assert.match(glyphs, /aria-label="Icons"/);
  assert.match(glyphs, /<button type="button" class="dsc-glyph-cell" aria-label="bold">/);
  assert.match(html(h(C.Prose, { html: "<p>Hi</p>" })), /^<div class="dsc-prose"><p>Hi<\/p><\/div>$/);
});

test("night blocks: numbered rows, closer, cell grid, tabs and highlighted charts", () => {
  const rows = html(h(C.LinkList, { prefix: "3", items: [{ title: "Voice turns", href: "/v", description: "Out loud.", tag: "Always on", tone: "accent" }] }));
  assert.match(rows, /<span class="dsc-links-label">3\.1<\/span><strong>Voice turns<span class="dsc-links-arrow" aria-hidden="true">→<\/span><\/strong><small>Out loud\.<\/small>/);
  assert.match(rows, /class="dsc-links-tag" data-tone="accent"><span class="dsc-links-dot" aria-hidden="true"><\/span>Always on/);
  const closer = html(h(C.Closer, { title: "Give it a body", quote: "“Hey.”", credit: "Built by @hugocxl" }));
  assert.match(closer, /<h2 class="dsc-closer-title">Give it a body<span class="dsc-caret dsc-closer-caret" aria-hidden="true"><\/span><\/h2>/);
  assert.match(closer, /class="dsc-closer-quote">“Hey\.”[\s\S]*class="dsc-closer-credit">Built by @hugocxl/);
  assert.doesNotMatch(html(h(C.Closer, { title: "Done", caret: false })), /dsc-closer-caret/);
  assert.match(html(h(C.BentoTile, { label: "The body", meta: "Live", metaTone: "accent", title: "A face." })), /class="dsc-bento-tag" data-tone="accent"><span class="dsc-bento-dot" aria-hidden="true"><\/span>Live/);
  assert.match(html(h(C.HeroGrid, { preset: "current" }, "x")), /<canvas class="dsc-hero-grid" data-preset="current" aria-hidden="true">/);
  assert.match(html(h(C.Tabs, { label: "Ways in", variant: "box", items: [{ value: "a", label: "The terminal", content: "x" }] })), /data-variant="box"/);
  assert.match(html(h(C.Breadcrumb, { items: [{ label: "Docs", href: "/d" }, { label: "Tabs" }] })), /class="dsc-breadcrumb-sep" aria-hidden="true">\/</);
  assert.match(html(h(C.CommandMenu, { open: false, onClose() {}, items: [] })), /<dialog class="dsc-dialog dsc-command-menu"/);
  const series = [{ key: "a", label: "A" }, { key: "b", label: "B" }];
  assert.match(html(h(C.Sparkline, { label: "x", values: [1, 2] })), /class="dsc-sparkline"/);
  assert.equal(Object.keys(C.gridPresets).length, 8);
  assert.ok(C.gridPresets.current.blobs.length > 0);
  for (const Chart of [C.LineChart, C.BarChart]) assert.match(html(h(Chart, { label: "V", series, data: [{ label: "Mon", a: 1, b: 2 }], highlight: "b" })), /class="dsc-chart-legend"/);
});
