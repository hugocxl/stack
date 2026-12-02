import { LinkList } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <LinkList
      prefix="3"
      items={[
        { title: "Design system", description: "Tokens, type and page recipes.", href: "/design-system/", tag: "Stable", tone: "success" },
        { title: "Components", description: "Every block, live, with its code.", href: "/components/", tag: "React" },
        { title: "Sounds", description: "Recorded presses for every control.", href: "/sounds/", tag: "Live", tone: "accent" },
      ]}
    />
  );
}
