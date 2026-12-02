// The stack home's two live parts: a cell grid of working components, and the two ways in
// (the terminal and a coding agent). Each hydrates as one island.
import { useState } from "react";
import {
  BentoGrid,
  BentoTile,
  Button,
  CodeBlock,
  Command,
  Inline,
  Kbd,
  Meter,
  SearchField,
  SegmentedControl,
  Slider,
  Stack,
  Switch,
  Tabs,
  Text,
  TextField,
} from "@hugocxl/components/react";

export function HomeComponents({ base, count }: { base: string; count: string }) {
  const [period, setPeriod] = useState("week");
  const [volume, setVolume] = useState(0.64);
  const page = (name: string) => `${base}/components/${name}.html`;
  return (
    <BentoGrid>
      <BentoTile span={8} label="Button" meta="Square" href={page("button")} title="One filled action per page." description="White on Night, ink on Paper. Everything else is a hairline or a link.">
        <Inline>
          <Button arrow>Deploy</Button>
          <Button variant="secondary">Preview</Button>
          <Button variant="ghost">Cancel</Button>
        </Inline>
      </BentoTile>
      <BentoTile span={4} label="Switch" meta="Live" metaTone="accent" href={page("switch")} title="Round only where it moves." description="Switch tracks, radio dots and avatars keep their curve.">
        <Stack>
          <Switch label="Sounds" defaultChecked />
          <Switch label="Haptics" />
        </Stack>
      </BentoTile>
      <BentoTile span={4} label="Text field" href={page("text-field")} title="Fields on the surface." description="A hairline edge that turns ink on focus.">
        <TextField label="Project" placeholder="fieldwork" />
      </BentoTile>
      <BentoTile span={4} label="Segmented control" href={page("segmented-control")} title="One choice, in place." description="Arrow keys move between the options.">
        <SegmentedControl
          label="Period"
          value={period}
          onValueChange={setPeriod}
          options={["Day", "Week", "Month"].map((label) => ({ value: label.toLowerCase(), label }))}
        />
      </BentoTile>
      <BentoTile span={4} label="Slider" href={page("slider")} title="Instruments, too." description="Meters, knobs and sliders read in mono.">
        <Slider label="Volume" value={volume} onValueChange={setVolume} format={(v) => `${Math.round(v * 100)}%`} />
      </BentoTile>
      <BentoTile span={6} label="Search field" href={page("search-field")} title="Find with the keyboard." description="A shortcut key in mono, a clear button when there is text.">
        <SearchField label="Search components" shortcut="/" />
      </BentoTile>
      <BentoTile span={6} label="Meter" href={page("meter")} title="Figures you can read at a glance." description={`${count} components, one recipe each.`}>
        <Stack>
          <Meter label="Storage" value={0.72} format={(v) => `${Math.round(v * 64)} of 64 GB`} />
          <Meter label="Input" value={0.46} variant="dots" segments={24} />
        </Stack>
      </BentoTile>
      <BentoTile span={12} label="Catalog" href={`${base}/components/`} title="Every component, live, with its code →">
        <Text variant="label">
          Press <Kbd keys="/" /> on the components page to search them.
        </Text>
      </BentoTile>
    </BentoGrid>
  );
}

export function HomeInstall() {
  return (
    <Tabs
      label="Two ways in"
      variant="box"
      items={[
        {
          value: "terminal",
          label: "The terminal",
          content: (
            <Stack>
              <Command command="pnpm add @hugocxl/design-system @hugocxl/components @hugocxl/icons" />
              <Text tone="muted" variant="small">Import @hugocxl/components/styles.css once; it brings the fonts and every token.</Text>
            </Stack>
          ),
        },
        {
          value: "agent",
          label: "Your coding agent",
          content: (
            <Stack>
              <CodeBlock prompt copyLabel="Copy the commands" code={"npx @hugocxl/ai init\nnpx @hugocxl/ai check"} />
              <Text tone="muted" variant="small">init writes each library’s skill into AGENTS.md and CLAUDE.md; check runs in CI.</Text>
            </Stack>
          ),
        },
      ]}
    />
  );
}
