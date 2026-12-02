import { Subnav } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Subnav
      name="Icons"
      href="/icons/"
      links={[
        { label: "Browse", href: "/icons/browse.html", current: true },
        { label: "Docs", href: "/icons/docs.html" },
      ]}
    />
  );
}
