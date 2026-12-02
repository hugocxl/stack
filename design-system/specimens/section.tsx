import { Muted, Section } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Section heading="What is available">
      <p>
        Sessions, remote hosts and the command palette ship today. <Muted>Sync arrives with the next release.</Muted>
      </p>
      <ul>
        <li>Sessions survive restarts.</li>
        <li>Remote hosts connect over SSH.</li>
      </ul>
    </Section>
  );
}
