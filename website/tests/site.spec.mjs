// The stack website in a browser: every page built from @hugocxl/components loads clean, shares
// one frame, keeps the visitor's theme and sound choices, moves its hero and passes axe.
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

const homes = ["", "design-system/", "components/", "icons/", "vectors/", "sounds/", "brand/"];
const pages = [...homes, "icons/browse.html", "icons/docs.html", "vectors/browse.html", "vectors/docs.html", "sounds/listen.html", "sounds/docs.html", "components/button.html", "components/line-chart.html", "components/date-picker.html"];

for (const path of pages) {
  test(`${path || "home"} loads without errors and hydrates`, async ({ page }) => {
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.message));
    page.on("console", (message) => message.type() === "error" && errors.push(message.text()));
    const response = await page.goto(path, { waitUntil: "networkidle" });
    expect(response.status()).toBe(200);
    await expect(page.locator(".dsc-page > astro-island .dsc-masthead")).toBeVisible();
    await expect(page.locator(".dsc-page > .dsc-footer")).toBeVisible();
    expect(errors).toEqual([]);
  });
}

test("every page shares one 75rem frame at 1440px", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  for (const path of homes) {
    await page.goto(path, { waitUntil: "networkidle" });
    const edges = await page.evaluate(() => {
      const box = (el) => el && el.getBoundingClientRect();
      const wordmark = box(document.querySelector(".dsc-masthead .dsc-wordmark"));
      const footer = box(document.querySelector(".dsc-page > .dsc-footer"));
      const content = box(document.querySelector(".dsc-hero-banner-inner, .dsc-docs-shell, .dsc-showcase"));
      return { wordmark: Math.round(wordmark.left), footer: [Math.round(footer.left), Math.round(footer.right)], content: [Math.round(content.left), Math.round(content.right)] };
    });
    expect(edges, path).toEqual({ wordmark: 120, footer: [120, 1320], content: [120, 1320] });
  }
});

test("no page scrolls sideways on a phone", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 800 });
  for (const path of pages) {
    await page.goto(path, { waitUntil: "networkidle" });
    expect(await page.evaluate(() => document.documentElement.scrollWidth), path).toBeLessThanOrEqual(375);
  }
});

test("the theme switch persists across pages", async ({ page }) => {
  await page.goto("", { waitUntil: "networkidle" });
  const before = await page.evaluate(() => document.documentElement.dataset.theme);
  await page.getByRole("button", { name: "Switch theme" }).first().click();
  const after = await page.evaluate(() => document.documentElement.dataset.theme);
  expect(after).not.toBe(before);
  await page.goto("icons/", { waitUntil: "networkidle" });
  expect(await page.evaluate(() => document.documentElement.dataset.theme)).toBe(after);
});

test("the sound switch turns sound off and remembers it", async ({ page }) => {
  await page.goto("", { waitUntil: "networkidle" });
  const sound = page.locator(".dsc-masthead button[aria-label='Sound']");
  await expect(sound).toHaveAttribute("aria-pressed", "true");
  await sound.click();
  await expect(sound).toHaveAttribute("aria-pressed", "false");
  await page.goto("brand/", { waitUntil: "networkidle" });
  await expect(page.locator(".dsc-masthead button[aria-label='Sound']")).toHaveAttribute("aria-pressed", "false");
});

test("the hero grid moves", async ({ page }) => {
  await page.goto("", { waitUntil: "networkidle" });
  const frame = () => page.evaluate(() => {
    const canvas = document.querySelector(".dsc-hero-grid");
    const data = canvas.getContext("2d").getImageData(0, 0, canvas.width, canvas.height).data;
    let hash = 0;
    for (let i = 3; i < data.length; i += 64) hash = (hash * 31 + data[i]) | 0;
    return hash;
  });
  const first = await frame();
  await page.waitForTimeout(800);
  expect(await frame()).not.toBe(first);
});

test("the icon browser searches and opens an icon", async ({ page }) => {
  await page.goto("icons/browse.html", { waitUntil: "networkidle" });
  await page.getByRole("searchbox").fill("calendar check");
  const cells = page.locator(".dsc-glyph-cell");
  expect(await cells.count()).toBeGreaterThan(0);
  expect(await cells.count()).toBeLessThan(20);
  await cells.first().click();
  await expect(page.getByRole("dialog")).toBeVisible();
  await expect(page.getByRole("dialog").locator("pre")).toContainText("@hugocxl/icons/react");
});

test("the vector browser opens a vector from its address", async ({ page }) => {
  await page.goto("vectors/browse.html#empty-inbox", { waitUntil: "networkidle" });
  await expect(page.getByRole("dialog")).toBeVisible();
  await expect(page.getByRole("dialog")).toContainText("Empty inbox");
});

test("the design-system page runs every DESIGN.md specimen", async ({ page }) => {
  await page.goto("design-system/", { waitUntil: "networkidle" });
  await expect(page.locator(".dsc-example")).toHaveCount(17);
});

for (const path of ["", "design-system/", "components/button.html", "icons/"]) {
  for (const theme of ["light", "dark"]) {
    test(`${path || "home"} passes axe in ${theme}`, async ({ page }) => {
      await page.emulateMedia({ colorScheme: theme });
      await page.goto(path, { waitUntil: "networkidle" });
      const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze();
      expect(results.violations.map((v) => `${v.id}: ${v.nodes.length} × ${v.nodes[0]?.target.join(" ")}`)).toEqual([]);
    });
  }
}
