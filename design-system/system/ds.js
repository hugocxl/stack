// Design system runtime: the glyph-field hero, copy buttons for .ds-code and .ds-command, the
// masthead's scroll state, dropdown menus, the docs sidebar scroll-spy and the settle-in motion.
import "./grid.js";

async function copy(text) {
  await navigator.clipboard.writeText(text);
}

document.addEventListener("click", async (event) => {
  const button = event.target.closest(".ds-code button");
  if (!button) return;
  const label = button.textContent;
  try {
    await copy(button.closest(".ds-code").querySelector("pre").textContent);
    button.textContent = "Copied";
  } catch {
    button.textContent = "Select to copy";
  }
  setTimeout(() => {
    button.textContent = label || "Copy";
  }, 1600);
});

// The command chip's copy button is an icon: it says "Copied" through its label.
document.addEventListener("click", async (event) => {
  const button = event.target.closest(".ds-command button");
  if (!button) return;
  const label = button.getAttribute("aria-label") || "Copy the command";
  try {
    await copy(button.closest(".ds-command").querySelector("code").textContent);
    button.setAttribute("aria-label", "Copied");
    button.toggleAttribute("data-copied", true);
  } catch {
    button.setAttribute("aria-label", "Select to copy");
  }
  setTimeout(() => {
    button.setAttribute("aria-label", label);
    button.removeAttribute("data-copied");
  }, 1600);
});

const masthead = document.querySelector("body > .ds-masthead");
if (masthead) {
  const mark = () => masthead.toggleAttribute("data-scrolled", scrollY > 0);
  mark();
  addEventListener("scroll", mark, { passive: true });
}

document.addEventListener("click", (event) => {
  for (const menu of document.querySelectorAll(".ds-menu[open]")) if (!menu.contains(event.target)) menu.open = false;
});
document.addEventListener("keydown", (event) => {
  if (event.key !== "Escape") return;
  for (const menu of document.querySelectorAll(".ds-menu[open]")) {
    menu.open = false;
    menu.querySelector("summary").focus();
  }
});

// Docs sidebar scroll-spy: marks the active section link with aria-current="location".
const sidebarLinks = [...document.querySelectorAll(".ds-docs-sidebar a[href^='#']")];
if (sidebarLinks.length) {
  const targets = sidebarLinks
    .map((link) => ({ link, el: document.getElementById(link.getAttribute("href").slice(1)) }))
    .filter((item) => item.el);

  const setActive = (id) => {
    for (const { link } of targets) {
      if (link.getAttribute("href") === `#${id}`) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    }
  };

  // At the top of the page, or arriving at an anchor, a section is current before any scrolling.
  if (targets.length) setActive(targets.find(({ el }) => `#${el.id}` === location.hash)?.el.id ?? targets[0].el.id);

  if (targets.length && "IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries.filter((e) => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible.length) setActive(visible[0].target.id);
      },
      { rootMargin: "-15% 0px -70% 0px", threshold: 0 },
    );
    for (const { el } of targets) observer.observe(el);
  }
}

// Settle: .ds-settle and [data-settle] elements rise 8px into place the first time they are seen.
// The page is only armed (data-ds-settle on <html>) when this script can also release every
// element, so without JS, without IntersectionObserver or under reduced motion nothing is hidden.
const settling = [...document.querySelectorAll(".ds-settle, [data-settle]")];
if (settling.length && "IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.toggleAttribute("data-settled", true);
        observer.unobserve(entry.target);
      }
    },
    { rootMargin: "0px 0px -8% 0px" },
  );
  for (const el of settling) observer.observe(el);
  document.documentElement.toggleAttribute("data-ds-settle", true);
}
