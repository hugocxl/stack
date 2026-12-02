import { url } from "../../lib/site";
export const subnav = (current: "home" | "browse" | "docs") => ({
  name: "Vectors",
  href: url("vectors/"),
  current: current === "home",
  links: [
    { label: "Browse", href: url("vectors/browse.html"), current: current === "browse" },
    { label: "Docs", href: url("vectors/docs.html"), current: current === "docs" },
  ],
});
