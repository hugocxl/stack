import { Button, Stack, TextField } from "@hugocxl/components/react";

export default function Specimen() {
  return (
    <Stack align="start">
      <TextField label="Email" type="email" placeholder="you@example.com" help="We only write when something ships." />
      <Button>Subscribe</Button>
    </Stack>
  );
}
