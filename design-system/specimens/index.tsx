import { List } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <List
      items={[
        { label: "12 Nov 2026", title: "Persistent sessions", description: "Sessions survive restarts and reconnect where you left them." },
        { label: "28 Oct 2026", title: "Remote hosts", description: "Connect to any machine over SSH." },
      ]}
    />
  );
}
