// Browser tests on the built site (run pnpm build:site at the repository root first).
import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "tests",
  use: { baseURL: "http://localhost:4431/stack/", reducedMotion: "no-preference" },
  webServer: { command: "node tests/serve.mjs", url: "http://localhost:4431/stack/", reuseExistingServer: true },
});
