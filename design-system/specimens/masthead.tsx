import { Masthead } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Masthead
      wordmark="Fieldwork"
      href="/"
      links={[
        { label: "Changelog", href: "/changelog" },
        { label: "Docs", href: "/docs" },
      ]}
      pageLink={{ label: "Download", href: "/download" }}
      sound={{ on: true, onChange: () => {} }}
    />
  );
}
