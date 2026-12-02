import { url } from "../../lib/site";
export const subnav = (current: "home" | "listen" | "docs") => ({
  name: "Sounds",
  href: url("sounds/"),
  current: current === "home",
  links: [
    { label: "Listen", href: url("sounds/listen.html"), current: current === "listen" },
    { label: "Docs", href: url("sounds/docs.html"), current: current === "docs" },
  ],
});
