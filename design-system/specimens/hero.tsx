import { Hero, HeroGrid, Meta, Status } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <HeroGrid preset="current" seed={74}>
      <Hero
        eyebrow="Fieldwork"
        accent="every deploy."
        subhead="Notes, checks and releases in one quiet place."
        primary={{ label: "Get started", href: "/start" }}
        secondary={{ label: "Read the docs", href: "/docs" }}
      >
        A field journal for
      </Hero>
      <Meta items={[<Status key="v">Version 2.4</Status>, "macOS and Linux", "MIT license"]} />
    </HeroGrid>
  );
}
