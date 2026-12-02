import { LinkList } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <LinkList
      items={[
        { title: "Design system", description: "Tokens and page recipes", href: "/design-system/" },
        { title: "Components", description: "Live, with code", href: "/components/" },
      ]}
    />
  );
}
