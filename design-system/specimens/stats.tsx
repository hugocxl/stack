import { Stats } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Stats
      items={[
        { value: "2,462", label: "Icons in three styles" },
        { value: "2,000", label: "Isometric illustrations" },
        { value: "55", label: "Recorded sounds" },
      ]}
    />
  );
}
