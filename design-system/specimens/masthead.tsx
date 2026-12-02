import { Masthead } from "@hugocxl/components/react";
import { BookOpenIcon } from "@hugocxl/icons/react/book-open";
import { CalendarIcon } from "@hugocxl/icons/react/calendar";

export default function Specimen() {
  return (
    <Masthead
      wordmark="Fieldwork"
      href="/"
      links={[
        { label: "Changelog", href: "/changelog", icon: <CalendarIcon /> },
        { label: "Docs", href: "/docs", icon: <BookOpenIcon /> },
      ]}
      pageLink={{ label: "Download", href: "/download" }}
      sound={{ on: true, onChange: () => {} }}
    />
  );
}
