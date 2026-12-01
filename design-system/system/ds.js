// Design system runtime: procedural hero grids, .ds-code copy buttons,
// masthead scroll state, dropdown menus, and calm sidebar scroll-spy.
import "./grid.js";

document.addEventListener("click", async (event) => {
  const button = event.target.closest(".ds-code button");
  if (!button) return;
  try {
    await navigator.clipboard.writeText(button.closest(".ds-code").querySelector("pre").textContent);
    button.textContent = "Copied";
  } catch {
    button.textContent = "Select to copy";
  }
  setTimeout(() => {
    button.textContent = "Copy";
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

// Calm docs sidebar scroll-spy: marks the active section link with aria-current="location".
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
