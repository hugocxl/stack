import { BentoGrid, BentoTile } from "@hugocxl/components/react";
import { CollaborationVector } from "@hugocxl/vectors/react/collaboration";

export default function Specimen() {
  return (
    <BentoGrid>
      <BentoTile span={8} label="A release" title="“Persistent sessions shipped in 2.4.”" description="One note, written once, read in the changelog, the status page and the feed." />
      <BentoTile span={4} rows={2} label="The team" meta="Live" metaTone="accent" visual={<CollaborationVector />} description="Everyone sees the same record, as it is written." />
      <BentoTile span={4} label="Checks" title="Green before it ships." description="Every note links the checks that passed." />
      <BentoTile span={4} label="History" title="Every deploy, in order." description="Search back years by what changed." />
    </BentoGrid>
  );
}
