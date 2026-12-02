import { Meta, Status } from "@hugocxl/components/react";

export default function Specimen() {
  return <Meta items={[<Status key="s" tone="success">Operational</Status>, <time key="d" dateTime="2026-10-05">5 October 2026</time>, "4 min read"]} />;
}
