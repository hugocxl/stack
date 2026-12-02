import { Closer } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Closer
      index="(05) Start"
      title="Start with your next release."
      description="Install it, then write the first note."
      links={[
        { title: "Install", description: "One command", href: "/install" },
        { title: "Read the docs", description: "Every feature", href: "/docs" },
      ]}
    />
  );
}
