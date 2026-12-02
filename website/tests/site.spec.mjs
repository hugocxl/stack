// The stack website in a browser: every page built from @hugocxl/components loads clean, shares
// one frame, opens in Night and keeps the visitor's theme and sound choices, sets its type in
// Hedvig Letters and JetBrains Mono, keeps every corner square, moves its hero and passes axe in
// both themes.
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

const homes = ["", "design-system/", "components/", "icons/", "vectors/", "sounds/", "brand/"];
const pages = [...homes, "icons/browse.html", "icons/docs.html", "vectors/browse.html", "vectors/docs.html", "sounds/listen.html", "sounds/docs.html", "components/button.html", "components/line-chart.html", "components/date-picker.html"];

// Paper is opt-in: the stored choice, as the theme switch leaves it.
const paper = (page) => page.addInitScript(() => localStorage.setItem("ds-theme", "light"));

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

test("every page shares one 70rem frame at 1440px", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  for (const path of homes) {
    await page.goto(path, { waitUntil: "networkidle" });
    const edges = await page.evaluate(() => {
      const box = (el) => el && el.getBoundingClientRect();
      const wordmark = box(document.querySelector(".dsc-masthead .dsc-wordmark"));
      const footer = box(document.querySelector(".dsc-page > .dsc-footer"));
      const content = box(document.querySelector("main .dsc-showcase, main .dsc-docs-shell"));
      return { wordmark: Math.round(wordmark.left), footer: [Math.round(footer.left), Math.round(footer.right)], content: [Math.round(content.left), Math.round(content.right)] };
    });
    expect(edges, path).toEqual({ wordmark: 160, footer: [160, 1280], content: [160, 1280] });
  }
});

test("no page scrolls sideways on a phone", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 800 });
  for (const path of pages) {
    await page.goto(path, { waitUntil: "networkidle" });
    expect(await page.evaluate(() => document.documentElement.scrollWidth), path).toBeLessThanOrEqual(375);
  }
});

test("Night is the default, even when the system asks for light", async ({ page }) => {
  await page.emulateMedia({ colorScheme: "light" });
  await page.goto("", { waitUntil: "networkidle" });
  const night = await page.evaluate(() => ({ theme: document.documentElement.dataset.theme ?? null, canvas: getComputedStyle(document.documentElement).backgroundColor }));
  // Night needs no attribute; the theme script may still mark it "dark", never "light".
  expect([null, "dark"]).toContain(night.theme);
  expect(night.canvas).toBe("rgb(13, 13, 13)");
});

test("the theme switch turns on Paper and it persists across pages", async ({ page }) => {
  await page.goto("", { waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Switch theme" }).first().click();
  expect(await page.evaluate(() => document.documentElement.dataset.theme)).toBe("light");
  expect(await page.evaluate(() => getComputedStyle(document.documentElement).backgroundColor)).toBe("rgb(250, 250, 250)");
  await page.goto("icons/", { waitUntil: "networkidle" });
  expect(await page.evaluate(() => document.documentElement.dataset.theme)).toBe("light");
  await page.getByRole("button", { name: "Switch theme" }).first().click();
  expect(await page.evaluate(() => document.documentElement.dataset.theme ?? null)).not.toBe("light");
});

test("type is Hedvig Letters and JetBrains Mono, at one weight", async ({ page }) => {
  await page.goto("", { waitUntil: "networkidle" });
  const type = await page.evaluate(async () => {
    await document.fonts.ready;
    const font = (selector) => {
      const element = document.querySelector(selector);
      const style = element && getComputedStyle(element);
      return style && { family: style.fontFamily.split(",")[0].replace(/"/g, ""), weight: style.fontWeight };
    };
    return {
      headline: font("main h1"),
      title: font("main h2"),
      body: font("main p"),
      mono: font("main code, main pre, main kbd"),
      loaded: ["Hedvig Letters Serif", "Hedvig Letters Sans", "JetBrains Mono"].filter((family) => document.fonts.check(`16px "${family}"`) && [...document.fonts].some((face) => face.family.replace(/"/g, "") === family && face.status === "loaded")),
      allo: [...document.fonts].some((face) => /allo/i.test(face.family)),
    };
  });
  expect(type.headline).toEqual({ family: "Hedvig Letters Serif", weight: "400" });
  expect(type.title).toEqual({ family: "Hedvig Letters Serif", weight: "400" });
  expect(type.body.family).toMatch(/^Hedvig Letters (Sans|Serif)$/);
  expect(type.mono?.family).toBe("JetBrains Mono");
  expect(type.loaded).toEqual(["Hedvig Letters Serif", "Hedvig Letters Sans", "JetBrains Mono"]);
  expect(type.allo).toBe(false);
});

test("no heading or paragraph is faux bold", async ({ page }) => {
  for (const path of ["", "components/", "brand/"]) {
    await page.goto(path, { waitUntil: "networkidle" });
    const bold = await page.evaluate(() =>
      [...document.querySelectorAll("main h1, main h2, main h3, main p, main strong, main em, main b, .dsc-masthead a, .dsc-button")]
        .filter((element) => !element.closest(".dsc-example, pre, code, kbd"))
        .filter((element) => !/mono/i.test(getComputedStyle(element).fontFamily) && Number(getComputedStyle(element).fontWeight) > 400)
        .map((element) => `${element.tagName.toLowerCase()}.${element.className}: ${element.textContent.trim().slice(0, 30)}`)
        .slice(0, 5),
    );
    expect(bold, path).toEqual([]);
  }
});

test("every corner is square", async ({ page }) => {
  for (const path of ["", "components/", "components/button.html"]) {
    await page.goto(path, { waitUntil: "networkidle" });
    const round = await page.evaluate(() =>
      [...document.querySelectorAll(".dsc-button, .dsc-icon-button, .dsc-field input, .dsc-search input, .dsc-card, .dsc-bento, .dsc-bento-tile, .dsc-code, pre, .dsc-example")]
        .filter((element) => getComputedStyle(element).borderTopLeftRadius !== "0px")
        .map((element) => `${element.className}: ${getComputedStyle(element).borderTopLeftRadius}`)
        .slice(0, 5),
    );
    expect(round, path).toEqual([]);
  }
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

test("the hero's glyph field moves", async ({ page }) => {
  await page.goto("", { waitUntil: "networkidle" });
  const frame = () => page.evaluate(() => {
    const canvas = document.querySelector(".dsc-hero-grid, canvas");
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
  const specimens = await page.evaluate(() => fetch("DESIGN.md").then((response) => response.text()).then((text) => (text.match(/<!--\s*specimen:/g) ?? []).length));
  expect(specimens).toBeGreaterThan(0);
  await expect(page.locator(".dsc-example")).toHaveCount(specimens);
});

for (const path of ["", "design-system/", "components/", "components/button.html", "icons/", "vectors/", "sounds/", "brand/"]) {
  for (const theme of ["night", "paper"]) {
    test(`${path || "home"} passes axe in ${theme}`, async ({ page }) => {
      if (theme === "paper") await paper(page);
      await page.goto(path, { waitUntil: "networkidle" });
      expect((await page.evaluate(() => document.documentElement.dataset.theme)) === "light").toBe(theme === "paper");
      const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze();
      expect(results.violations.map((v) => `${v.id}: ${v.nodes.length} × ${v.nodes[0]?.target.join(" ")}`)).toEqual([]);
    });
  }
}
