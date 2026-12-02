import { Button, ButtonGroup } from "@hugocxl/components/react";
import { ArrowRightIcon } from "@hugocxl/icons/react/arrow-right";

export default function Specimen() {
  return (
    <ButtonGroup>
      <Button>Create account</Button>
      <Button variant="secondary" iconEnd={<ArrowRightIcon />}>
        Read the docs
      </Button>
    </ButtonGroup>
  );
}
