// hugocxl.github.io/stack: every page of the stack, rendered to static HTML from
// @hugocxl/components. Interactive parts hydrate as React islands.
import { defineConfig } from "astro/config";
import react from "@astrojs/react";

export default defineConfig({
  site: "https://hugocxl.github.io",
  base: "/stack",
  outDir: "../_site",
  // browse.astro → browse.html, so the addresses of the old static sites keep working.
  build: { format: "preserve", assets: "_assets" },
  trailingSlash: "ignore",
  integrations: [react()],
  devToolbar: { enabled: false },
  server: { port: 4330 },
  vite: {
    // design-system/specimens/*.tsx import the libraries without installing them: resolve them,
    // and React, from this app, so every page has one copy of each.
    resolve: { dedupe: ["react", "react-dom", "@hugocxl/components", "@hugocxl/icons", "@hugocxl/vectors", "@hugocxl/sounds"] },
  },
});
