import { Footer } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Footer
      links={[{ label: "© 2026 Hugo Corta" }]}
      secondary={[
        { label: "GitHub", href: "https://github.com/hugocxl" },
        { label: "npm", href: "https://www.npmjs.com/~hugocxl" },
      ]}
    />
  );
}
