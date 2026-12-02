import { url } from "../../lib/site";
export const subnav = (current: "home" | "browse" | "docs") => ({
  name: "Icons",
  href: url("icons/"),
  current: current === "home",
  links: [
    { label: "Browse", href: url("icons/browse.html"), current: current === "browse" },
    { label: "Docs", href: url("icons/docs.html"), current: current === "docs" },
  ],
});
