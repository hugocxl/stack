// The components home: a live bento of real components, then every recipe as a live tile.
// It hydrates as one island, because every tile on it is a working component.
import { useState } from "react";
import {
  Accordion,
  AvatarGroup,
  Badge,
  BentoGrid,
  BentoTile,
  Button,
  Closer,
  CodeBlock,
  Hero,
  HeroGrid,
  IconButton,
  Inline,
  Kbd,
  Meta,
  Meter,
  Muted,
  PageSection,
  Pagination,
  SearchField,
  SectionHead,
  SegmentedControl,
  Showcase,
  Slider,
  SpecList,
  Stack,
  Stats,
  Status,
  Steps,
  Switch,
  ThemeToggle,
  ToastProvider,
  Tooltip,
  useToast,
} from "@hugocxl/components/react";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { PencilIcon } from "@hugocxl/icons/react/pencil";
import { ShareIcon } from "@hugocxl/icons/react/share";
import { examples, groups, ordered, swiftCount, wide } from "./data";

const page = (base: string, name: string) => `${base}/components/${name}.html`;

function Live() {
  const toast = useToast();
  const [period, setPeriod] = useState("week");
  const [volume, setVolume] = useState(0.64);
  const [current, setCurrent] = useState(3);
  return (
    <BentoGrid>
      <BentoTile span={6} rows={2} label="stats.tsx" title={String(ordered.length)} description="components, each from a written recipe">
        <SpecList items={groups.map((group) => ({ label: group.title, value: String(ordered.filter((recipe) => recipe.group === group.id).length) }))} />
      </BentoTile>
      <BentoTile span={3} label="switch.tsx" visual={<Switch label="Sounds" defaultChecked />} />
      <BentoTile
        span={3}
        label="tooltip.tsx"
        visual={
          <Inline>
            <Tooltip content="Edit"><IconButton label="Edit" icon={<PencilIcon />} /></Tooltip>
            <Tooltip content="Share"><IconButton label="Share" icon={<ShareIcon />} /></Tooltip>
            <Tooltip content="Download"><IconButton label="Download" icon={<DownloadIcon />} /></Tooltip>
          </Inline>
        }
      />
      <BentoTile
        span={6}
        label="segmented-control.tsx"
        visual={
          <SegmentedControl
            label="Period"
            value={period}
            onValueChange={setPeriod}
            options={["Day", "Week", "Month", "Year"].map((label) => ({ value: label.toLowerCase(), label }))}
          />
        }
      />
      <BentoTile span={4} label="avatar.tsx" visual={<AvatarGroup people={[{ name: "Ana Lima" }, { name: "Li Wei" }, { name: "Sam Okafor" }, { name: "Mara Jensen" }, { name: "Yuki Sato" }]} max={4} />} />
      <BentoTile
        span={4}
        label="button.tsx"
        visual={
          <Inline>
            <Button onClick={() => toast({ tone: "success", title: "Saved.", description: "Every change is in." })}>Save</Button>
            <Button variant="secondary">Cancel</Button>
          </Inline>
        }
      />
      <BentoTile span={4} label="slider.tsx" visual={<Slider label="Volume" value={volume} onValueChange={setVolume} format={(v) => `${Math.round(v * 100)}%`} />} />
      <BentoTile
        span={6}
        label="search-field.tsx"
        visual={
          <Stack>
            <SearchField label="Search components" shortcut="/" />
            <Inline>
              <Badge tone="success">Stable</Badge>
              <Badge>React</Badge>
              <Badge>SwiftUI</Badge>
              <Kbd keys={["⌘", "K"]} />
            </Inline>
          </Stack>
        }
      />
      <BentoTile
        span={6}
        label="steps.tsx"
        visual={
          <Stack>
            <Steps current={1} steps={[{ label: "Account" }, { label: "Workspace" }, { label: "Invite" }]} />
            <Pagination page={current} pages={9} onPageChange={setCurrent} />
          </Stack>
        }
      />
      <BentoTile
        span={8}
        label="meter.tsx"
        visual={
          <Stack>
            <Meter label="Storage" value={0.72} format={(v) => `${Math.round(v * 64)} of 64 GB`} />
            <Meter label="Input" value={0.46} variant="dots" segments={24} />
          </Stack>
        }
      />
      <BentoTile span={4} label="theme.tsx" title="Light and dark." description="Every token has a dark twin. This switches the whole page.">
        <ThemeToggle />
      </BentoTile>
    </BentoGrid>
  );
}

function Catalog({ base }: { base: string }) {
  return (
    <>
      {groups.map((group) => {
        const items = ordered.filter((recipe) => recipe.group === group.id);
        if (!items.length) return null;
        return (
          <section key={group.id} id={`group-${group.id}`} className="dsc-page-section">
            <SectionHead as="h3" index={String(items.length).padStart(2, "0")} title={group.title} description={group.text} />
            <BentoGrid>
              {items.map((recipe) => {
                const entry = examples[recipe.name];
                const specimen = entry?.card ? entry.card() : entry?.examples[0]?.render();
                return (
                  <BentoTile
                    key={recipe.name}
                    span={wide.has(recipe.name) ? 8 : 4}
                    label={String(ordered.indexOf(recipe) + 1).padStart(2, "0")}
                    meta={recipe.platforms.react ? `<${recipe.platforms.react} />` : undefined}
                    title={<a href={page(base, recipe.name)}>{recipe.title}</a>}
                    description={recipe.summary}
                    visual={specimen}
                  />
                );
              })}
            </BentoGrid>
          </section>
        );
      })}
    </>
  );
}

export function ComponentsHome({ base }: { base: string }) {
  const first = ordered[0]?.name ?? "button";
  return (
    <ToastProvider>
      <HeroGrid preset="current" seed={2147}>
        <Hero
          eyebrow="@hugocxl/components"
          accent="every product."
          subhead={`${ordered.length} typed React components on @hugocxl/design-system: inputs, navigation, feedback, charts and page blocks, each written as a recipe first.`}
          primary={{ label: "Browse components", href: page(base, first) }}
          secondary={{ label: "Install", href: "#install" }}
        >
          One component library for
        </Hero>
        <Meta items={[<Status key="s">Web</Status>, `${ordered.length} components`, `${groups.length} groups`, "MIT license"]} />
      </HeroGrid>
      <Showcase>
        <PageSection id="live" index="(01) Interface" title={<>Every piece is live. <Muted>Try them.</Muted></>} description="No screenshots: these are the components themselves, running on this page.">
          <Live />
        </PageSection>
        <PageSection id="catalog" index="(02) Library" title={<>{groups.length} groups. <Muted>One design language.</Muted></>} description="Open any tile for its states, options, tokens and the code to copy.">
          <Catalog base={base} />
        </PageSection>
        <PageSection id="coverage" index="(03) Coverage" title={<>Written once. <Muted>Built twice.</Muted></>} description="Every component starts as a platform-neutral recipe: its anatomy, states, tokens, rules and accessibility.">
          <Stats
            items={[
              { value: String(ordered.length), label: "React components with live examples" },
              { value: String(swiftCount), label: "SwiftUI components from the same recipes" },
              { value: String(groups.length), label: "Groups, from foundations to page blocks" },
              { value: "0", label: "Raw colors, sizes or radii: tokens only" },
            ]}
          />
        </PageSection>
        <PageSection id="install" index="(04) Install" title="One package. One stylesheet." description="The stylesheet brings Allo, every token and every component style. These pages are built with it, rendered by Astro.">
          <CodeBlock code="pnpm add @hugocxl/components @hugocxl/icons" />
          <CodeBlock code={`import "@hugocxl/components/styles.css";\nimport { Button, Tabs, Toast } from "@hugocxl/components/react";`} />
        </PageSection>
        <PageSection id="faq" index="(05) Questions" title={<>Questions, <Muted>answered.</Muted></>}>
          <Accordion
            items={[
              { question: "Does it need Tailwind CSS?", answer: "No. Import @hugocxl/components/styles.css once. Tailwind v4 projects can also import @hugocxl/design-system/tailwind for the same tokens as utilities." },
              { question: "Does it render on the server?", answer: "Yes. Every component renders to HTML with react-dom/server, so Astro, Next.js and other static renderers work; interactive ones hydrate in the browser." },
              { question: "Is there a SwiftUI version?", answer: "Yes, for most recipes: the Components library of the hugocxlStack Swift package builds the same recipes in SwiftUI." },
            ]}
          />
        </PageSection>
        <Closer
          index="(06) Start"
          title="Start building."
          description="Read a recipe, copy the code, and every page stays in one language."
          links={[
            { title: "Browse components", description: `${ordered.length} components, live`, href: page(base, first) },
            { title: "Design system", description: "Tokens and page recipes", href: `${base}/design-system/` },
            { title: "Icons", description: "Label every action", href: `${base}/icons/` },
          ]}
        />
      </Showcase>
    </ToastProvider>
  );
}
