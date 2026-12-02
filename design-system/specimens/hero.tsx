import { Hero, HeroGrid } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <HeroGrid seed={74}>
      <Hero period subhead="Notes, checks and releases in one quiet place. You write the change; it keeps the record." command="npm create fieldwork">
        A field journal for every deploy
      </Hero>
    </HeroGrid>
  );
}
