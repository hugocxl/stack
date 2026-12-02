import { FigureGrid } from "@hugocxl/components/react";
import { CollaborationVector } from "@hugocxl/vectors/react/collaboration";
import { FastPerformanceVector } from "@hugocxl/vectors/react/fast-performance";
import { ModularDesignVector } from "@hugocxl/vectors/react/modular-design";

export default function Specimen() {
  return (
    <FigureGrid
      items={[
        { label: "Fig 0.1", media: <ModularDesignVector />, title: "Purpose-built", text: "Every part does one job." },
        { label: "Fig 0.2", media: <CollaborationVector />, title: "Shared by people and agents", text: "The same rules for both." },
        { label: "Fig 0.3", media: <FastPerformanceVector />, title: "Designed for speed", text: "Nothing waits on the page." },
      ]}
    />
  );
}
