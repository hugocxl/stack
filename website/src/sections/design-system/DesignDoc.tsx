// The design system's reference: DESIGN.md itself, drawn with @hugocxl/components, with every
// component's specimen running live beside its code (design-system/specimens/*.tsx).
import { ToastProvider, Status } from "@hugocxl/components/react";
import { DocBody, type Specimens } from "../DocBody";
import type { DocSection } from "../../lib/markdown";

const modules = import.meta.glob<{ default: Specimens[string]["Component"] }>("../../../../design-system/specimens/*.tsx", { eager: true });
const sources = import.meta.glob<string>("../../../../design-system/specimens/*.tsx", { eager: true, query: "?raw", import: "default" });
const specimens: Specimens = Object.fromEntries(
  Object.entries(modules).map(([path, module]) => [path.split("/").pop()!.replace(".tsx", ""), { Component: module.default, code: sources[path].replace(/\s+$/, "") }]),
);

export function DesignDoc({ sections, version }: { sections: DocSection[]; version: string }) {
  return (
    <ToastProvider>
      <DocBody
        title="@hugocxl/design-system"
        byline="The signature every @hugocxl project shares"
        meta={[<Status key="v">Version {version}</Status>, <a key="d" href="DESIGN.md" download>DESIGN.md</a>]}
        sections={sections}
        specimens={specimens}
      />
    </ToastProvider>
  );
}
