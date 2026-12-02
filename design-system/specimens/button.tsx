import { Button, ButtonGroup } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <ButtonGroup>
      <Button arrow>Create account</Button>
      <Button variant="secondary">Read the docs</Button>
      <Button variant="link" href="/changelog">
        Changelog
      </Button>
    </ButtonGroup>
  );
}
