import { Table } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Table
      caption="Plans"
      columns={[{ label: "Plan" }, { label: "Seats", align: "end" }, { label: "Price", align: "end" }]}
      rows={[
        ["Personal", "1", "Free"],
        ["Team", "10", "$12"],
      ]}
    />
  );
}
