import "@hugocxl/components/styles.css";
import "./site.css";
import { useEffect, useState, type ReactNode } from "react";
import { createRoot } from "react-dom/client";
import {
  Accordion,
  Avatar,
  AvatarGroup,
  Badge,
  Breadcrumb,
  Button,
  Closer,
  CodeBlock,
  DocsShell,
  Footer,
  Hero,
  HeroGrid,
  IconButton,
  Kbd,
  List,
  Masthead,
  Meta,
  Meter,
  Muted,
  Page,
  Pagination,
  SearchField,
  Section,
  SectionHead,
  SegmentedControl,
  Slider,
  Stats,
  Status,
  Steps,
  Subnav,
  Switch,
  Table,
  Tabs,
  ThemeToggle,
  ToastProvider,
  Title,
  Tooltip,
  useToast,
} from "@hugocxl/components/react";
import recipes from "@hugocxl/components/recipes.json";
import { ArrowLeftIcon } from "@hugocxl/icons/react/arrow-left";
import { ArrowRightIcon } from "@hugocxl/icons/react/arrow-right";
import { AudioLinesIcon } from "@hugocxl/icons/react/audio-lines";
import { BlocksIcon } from "@hugocxl/icons/react/blocks";
import { FingerprintIcon } from "@hugocxl/icons/react/fingerprint";
import { PenToolIcon } from "@hugocxl/icons/react/pen-tool";
import { ShapesIcon } from "@hugocxl/icons/react/shapes";
import { SwatchPaletteIcon } from "@hugocxl/icons/react/swatch-palette";
import { ShareIcon } from "@hugocxl/icons/react/share";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { PencilIcon } from "@hugocxl/icons/react/pencil";
import { examples } from "./examples.js";

type Recipe = {
  name: string;
  title: string;
  group: string;
  summary: string;
  use: string[];
  anatomy: string[];
  options: { name: string; values: unknown[]; default: unknown; description: string }[];
  states: string[];
  tokens: string[];
  rules: string[];
  accessibility: string[];
  platforms: { react: string | null; swift: string | null };
};

// Web-only for now: display every recipe implemented in React.
const all = (recipes as Recipe[]).filter((recipe) => Boolean(recipe.platforms.react));

const groups: { id: string; title: string; text: string }[] = [
  { id: "foundations", title: "Foundations", text: "Theme, typography, and surface tokens." },
  { id: "actions", title: "Actions", text: "Pill buttons, icon buttons, and links." },
  { id: "inputs", title: "Inputs", text: "Fields, search, codes, selects, switches and segmented controls." },
  { id: "navigation", title: "Navigation", text: "Tabs, menus, breadcrumbs, pages and the command menu." },
  { id: "feedback", title: "Feedback", text: "Status, notices, toasts, tooltips, sheets, steps and loading." },
  { id: "instruments", title: "Instruments", text: "Tactile meters, knobs, sliders, and readouts." },
  { id: "content", title: "Content", text: "Text, badges, avatars, stats, lists, tables, timelines and code." },
  { id: "layout", title: "Layout", text: "Page shells, mastheads, docs sidebars, and footers." },
  { id: "blocks", title: "Blocks", text: "Hero grids, section heads, cards, bento tiles, link lists and closers." },
];

const ordered = groups.flatMap((group) => all.filter((recipe) => recipe.group === group.id));

function useRoute() {
  const read = () => window.location.hash.replace(/^#\/?/, "");
  const [route, setRoute] = useState(read);
  useEffect(() => {
    const onChange = () => {
      const next = read();
      setRoute(next);
      // In-page anchors on the home page scroll to their section; component pages open at the top.
      requestAnimationFrame(() => {
        const target = next && document.getElementById(next);
        if (target) target.scrollIntoView();
        else window.scrollTo(0, 0);
      });
    };
    window.addEventListener("hashchange", onChange);
    return () => window.removeEventListener("hashchange", onChange);
  }, []);
  return route;
}

const wideCards = new Set([
  "hero",
  "hero-grid",
  "bento-grid",
  "docs-shell",
  "accordion",
  "meter",
  "slider",
  "readout",
  "list",
  "table",
  "figure",
  "figure-grid",
  "code-block",
  "masthead",
  "footer",
  "notice",
  "progress",
  "knob",
  "subnav",
  "section-head",
  "stats",
  "link-list",
  "closer",
  "tabs",
  "card",
  "timeline",
  "steps",
  "toast",
]);

function Card({ recipe, number }: { recipe: Recipe; number: number }) {
  const entry = examples[recipe.name];
  const first = entry?.examples[0];
  const wide = wideCards.has(recipe.name);
  const fill = !entry?.card && first?.fill;
  return (
    <section className="site-card" data-span={wide ? 2 : undefined} aria-labelledby={`card-${recipe.name}`}>
      <a className="site-card-head" href={`#/${recipe.name}`} id={`card-${recipe.name}`}>
        <span className="site-card-number">{String(number).padStart(2, "0")}</span>
        {recipe.title}
      </a>
      <div className="site-card-body" data-fill={fill ? "" : undefined}>
        {entry?.card ? entry.card() : first?.render()}
      </div>
    </section>
  );
}

function buildSidebar(activeName?: string) {
  return groups
    .map((group) => ({
      title: group.title,
      items: all
        .filter((recipe) => recipe.group === group.id)
        .map((recipe) => ({
          label: recipe.title,
          href: `#/${recipe.name}`,
          active: recipe.name === activeName,
        })),
    }))
    .filter((g) => g.items.length > 0);
}

function LiveShowcase() {
  const toast = useToast();
  const [period, setPeriod] = useState("week");
  const [volume, setVolume] = useState(0.64);
  const [page, setPage] = useState(3);
  return (
    <div className="site-live">
      <article className="site-live-tile" data-span="6" data-rows="2">
        <span className="site-live-label">stats.tsx</span>
        <div className="site-live-stage" data-align="start">
          <p className="site-live-number">{all.length}</p>
          <p className="dsc-muted">components, each from a written recipe</p>
          <ul className="site-live-groups">
            {groups.map((group) => (
              <li key={group.id}>
                <span>{group.title}</span>
                <span className="dsc-muted">{all.filter((recipe) => recipe.group === group.id).length}</span>
              </li>
            ))}
          </ul>
        </div>
      </article>
      <article className="site-live-tile" data-span="3">
        <span className="site-live-label">switch.tsx</span>
        <div className="site-live-stage"><Switch label="Sounds" defaultChecked /></div>
      </article>
      <article className="site-live-tile" data-span="3">
        <span className="site-live-label">tooltip.tsx</span>
        <div className="site-live-stage">
          <div className="site-row">
            <Tooltip content="Edit"><IconButton label="Edit" icon={<PencilIcon />} /></Tooltip>
            <Tooltip content="Share"><IconButton label="Share" icon={<ShareIcon />} /></Tooltip>
            <Tooltip content="Download"><IconButton label="Download" icon={<DownloadIcon />} /></Tooltip>
          </div>
        </div>
      </article>
      <article className="site-live-tile" data-span="6">
        <span className="site-live-label">segmented-control.tsx</span>
        <div className="site-live-stage">
          <SegmentedControl
            label="Period"
            value={period}
            onValueChange={setPeriod}
            options={[
              { value: "day", label: "Day" },
              { value: "week", label: "Week" },
              { value: "month", label: "Month" },
              { value: "year", label: "Year" },
            ]}
          />
        </div>
      </article>
      <article className="site-live-tile" data-span="4">
        <span className="site-live-label">avatar.tsx</span>
        <div className="site-live-stage">
          <AvatarGroup people={[{ name: "Ana Lima" }, { name: "Li Wei" }, { name: "Sam Okafor" }, { name: "Mara Jensen" }, { name: "Yuki Sato" }]} max={4} />
        </div>
      </article>
      <article className="site-live-tile" data-span="4">
        <span className="site-live-label">button.tsx</span>
        <div className="site-live-stage">
          <div className="site-row">
            <Button onClick={() => toast({ tone: "success", title: "Saved.", description: "Every change is in." })}>Save</Button>
            <Button variant="secondary">Cancel</Button>
          </div>
        </div>
      </article>
      <article className="site-live-tile" data-span="4">
        <span className="site-live-label">slider.tsx</span>
        <div className="site-live-stage" data-fill="">
          <Slider label="Volume" value={volume} onValueChange={setVolume} format={(v) => `${Math.round(v * 100)}%`} />
        </div>
      </article>
      <article className="site-live-tile" data-span="6">
        <span className="site-live-label">search-field.tsx</span>
        <div className="site-live-stage" data-fill="">
          <SearchField label="Search components" shortcut="/" />
          <div className="site-row">
            <Badge tone="success">Stable</Badge>
            <Badge>React</Badge>
            <Badge>SwiftUI</Badge>
            <Kbd keys={["⌘", "K"]} />
          </div>
        </div>
      </article>
      <article className="site-live-tile" data-span="6">
        <span className="site-live-label">steps.tsx</span>
        <div className="site-live-stage" data-fill="">
          <Steps current={1} steps={[{ label: "Account" }, { label: "Workspace" }, { label: "Invite" }]} />
          <Pagination page={page} pages={9} onPageChange={setPage} />
        </div>
      </article>
      <article className="site-live-tile" data-span="8">
        <span className="site-live-label">meter.tsx</span>
        <div className="site-live-stage" data-fill="">
          <Meter label="Storage" value={0.72} format={(v) => `${Math.round(v * 64)} of 64 GB`} />
          <Meter label="Input" value={0.46} variant="dots" segments={24} />
        </div>
      </article>
      <article className="site-live-tile" data-span="4">
        <span className="site-live-label">theme.tsx</span>
        <div className="site-live-stage" data-align="start">
          <p className="site-live-title">Light and dark.</p>
          <p className="dsc-muted">Every token has a dark twin. This switches the whole page.</p>
          <ThemeToggle />
        </div>
      </article>
    </div>
  );
}

function Home() {
  const first = ordered[0]?.name ?? "button";
  return (
    <div className="site-showcase">
      <HeroGrid preset="pixel-matrix" seed={31}>
        <Hero
          eyebrow="@hugocxl/components"
          accent="every product."
          subhead={`${all.length} typed React components on @hugocxl/design-system: inputs, navigation, feedback, content and page blocks, each written as a recipe first.`}
          primary={{ label: "Browse components", href: `#/${first}` }}
          secondary={{ label: "Install", href: "#install" }}
        >
          One component library for
        </Hero>
        <Meta items={[<Status key="s">Web</Status>, `${all.length} components`, `${groups.length} groups`, "MIT license"]} />
      </HeroGrid>

      <section className="site-section" id="live">
        <SectionHead
          index="(01) Interface"
          title={<>Every piece is live. <Muted>Try them.</Muted></>}
          description="No screenshots: these are the components themselves, running on this page."
        />
        <LiveShowcase />
      </section>

      <section className="site-section" id="catalog">
        <SectionHead
          index="(02) Library"
          title={<>{groups.length} groups. <Muted>One design language.</Muted></>}
          description="Open any card for its states, options, tokens and the code to copy."
        />
        {groups.map((group) => {
          const items = ordered.filter((recipe) => recipe.group === group.id);
          if (!items.length) return null;
          return (
            <div key={group.id} className="site-group" id={`group-${group.id}`}>
              <div className="site-group-head">
                <h3>{group.title}</h3>
                <p className="dsc-muted">{group.text}</p>
                <span className="dsc-muted">{String(items.length).padStart(2, "0")}</span>
              </div>
              <div className="site-grid">
                {items.map((recipe) => (
                  <Card key={recipe.name} recipe={recipe} number={ordered.indexOf(recipe) + 1} />
                ))}
              </div>
            </div>
          );
        })}
      </section>

      <section className="site-section" id="coverage">
        <SectionHead index="(03) Coverage" title={<>Written once. <Muted>Built twice.</Muted></>} description="Every component starts as a platform-neutral recipe: its anatomy, states, tokens, rules and accessibility." />
        <Stats
          items={[
            { value: String(all.length), label: "React components with live examples" },
            { value: String((recipes as Recipe[]).filter((recipe) => recipe.platforms.swift).length), label: "SwiftUI components from the same recipes" },
            { value: String(groups.length), label: "Groups, from foundations to page blocks" },
            { value: "0", label: "Raw colors, sizes or radii: tokens only" },
          ]}
        />
      </section>

      <section className="site-section" id="install">
        <SectionHead index="(04) Install" title="One package. One stylesheet." description="The stylesheet brings Allo, every token and every component style." />
        <CodeBlock code="pnpm add @hugocxl/components @hugocxl/icons" />
        <CodeBlock code={`import "@hugocxl/components/styles.css";\nimport { Button, Tabs, Toast } from "@hugocxl/components/react";`} />
      </section>

      <section className="site-section" id="faq">
        <SectionHead index="(05) Questions" title={<>Questions, <Muted>answered.</Muted></>} />
        <Accordion
          items={[
            {
              question: "Does it need Tailwind CSS?",
              answer: "No. Import @hugocxl/components/styles.css once. Tailwind v4 projects can also import @hugocxl/design-system/tailwind for the same tokens as utilities.",
            },
            {
              question: "Is there a SwiftUI version?",
              answer: "Yes, for most recipes: the Components library of the hugocxlStack Swift package builds the same recipes in SwiftUI.",
            },
            {
              question: "How do the HeroGrid presets work?",
              answer: "HeroGrid draws a small noise field of dots, squares, crosses or rings on a canvas, follows the theme, pauses off-screen and holds still under reduced motion.",
            },
          ]}
        />
      </section>

      <Closer
        index="(06) Start"
        title="Start building."
        description="Read a recipe, copy the code, and every page stays in one language."
        links={[
          { title: "Browse components", description: `${all.length} components, live`, href: `#/${first}` },
          { title: "Design system", description: "Tokens and page recipes", href: "../design-system/" },
          { title: "Icons", description: "Label every action", href: "../icons/" },
        ]}
      />
    </div>
  );
}

function ComponentPage({ recipe }: { recipe: Recipe }) {
  const entry = examples[recipe.name];
  const index = ordered.findIndex((item) => item.name === recipe.name);
  const previous = ordered[index - 1];
  const next = ordered[index + 1];

  return (
    <div className="site-docs">
    <DocsShell sidebar={buildSidebar(recipe.name)}>
      <Breadcrumb
        className="site-breadcrumb"
        items={[{ label: "Components", href: "#/" }, { label: groups.find((group) => group.id === recipe.group)?.title ?? recipe.group, href: `#group-${recipe.group}` }, { label: recipe.title }]}
      />
      <div className="site-doc-header">
        <Title byline={recipe.summary}>{recipe.title}</Title>
        <div className="site-doc-nav-btns">
          {previous ? (
            <IconButton label={`Previous: ${previous.title}`} icon={<ArrowLeftIcon />} onClick={() => { window.location.hash = `#/${previous.name}`; }} />
          ) : null}
          {next ? (
            <IconButton label={`Next: ${next.title}`} icon={<ArrowRightIcon />} onClick={() => { window.location.hash = `#/${next.name}`; }} />
          ) : null}
        </div>
      </div>

      <Meta
        items={[
          groups.find((group) => group.id === recipe.group)?.title ?? recipe.group,
          recipe.platforms.react ? `React: <${recipe.platforms.react} />` : "Web",
        ]}
      />

      {entry?.examples.map((example) => (
        <Section key={example.title} heading={example.title}>
          <Tabs
            label={example.title}
            items={[
              {
                value: "preview",
                label: "Preview",
                content: (
                  <div className="site-stage" data-fill={example.fill ? "" : undefined}>
                    {example.render()}
                  </div>
                ),
              },
              { value: "react", label: "React", content: <CodeBlock code={example.react} /> },
            ]}
          />
        </Section>
      ))}

      <Section heading="When to use">
        <List items={recipe.use.map((text) => ({ title: text }))} />
      </Section>

      {recipe.options.length > 0 ? (
        <Section heading="Options">
          <Table
            caption={`${recipe.title} options`}
            columns={[{ label: "Option" }, { label: "Values" }, { label: "Default" }, { label: "Purpose" }]}
            rows={recipe.options.map((opt) => [
              <code>{opt.name}</code>,
              opt.values.map((v) => String(v)).join(", "),
              opt.default === null ? "—" : <code>{String(opt.default)}</code>,
              opt.description,
            ])}
          />
        </Section>
      ) : null}

      <Section heading="Tokens">
        <ul className="site-tokens">
          {recipe.tokens.map((token) => (
            <li key={token}>
              <code>--ds-{token}</code>
            </li>
          ))}
        </ul>
      </Section>

      <Section heading="Rules & accessibility">
        <List items={[...recipe.rules, ...recipe.accessibility].map((text) => ({ title: text }))} />
      </Section>

      <nav className="site-pager" aria-label="Component pagination">
        <div>
          {previous ? (
            <Button variant="secondary" icon={<ArrowLeftIcon />} href={`#/${previous.name}`}>
              {previous.title}
            </Button>
          ) : (
            <Button variant="secondary" icon={<ArrowLeftIcon />} href="#/">
              Overview
            </Button>
          )}
        </div>
        <div>
          {next ? (
            <Button variant="secondary" icon={<ArrowRightIcon />} href={`#/${next.name}`}>
              {next.title}
            </Button>
          ) : null}
        </div>
      </nav>
    </DocsShell>
    </div>
  );
}

function Shell({ children, onComponent }: { children: ReactNode; onComponent: boolean }) {
  return (
    <ToastProvider>
    <Page
      column={false}
      masthead={
        <>
        <Masthead
          wordmark="@hugocxl"
          href="../"
          links={[
            { label: "Design system", href: "../design-system/", icon: <SwatchPaletteIcon /> },
            { label: "Components", href: "#/", icon: <BlocksIcon />, current: true },
            { label: "Icons", href: "../icons/", icon: <ShapesIcon /> },
            { label: "Vectors", href: "../vectors/", icon: <PenToolIcon /> },
            { label: "Sounds", href: "../sounds/", icon: <AudioLinesIcon /> },
            { label: "Brand", href: "../brand/", icon: <FingerprintIcon /> },
          ]}
          pageLink={{ label: "GitHub", href: "https://github.com/hugocxl/stack" }}
        />
        <Subnav
          name="Components"
          href="#/"
          current={!onComponent}
          links={[
            { label: "Library", href: "#catalog" },
            { label: "Docs", href: `#/${ordered[0]?.name ?? "button"}`, current: onComponent },
            { label: "Install", href: "#install" },
          ]}
        />
        </>
      }
      footer={
        <Footer
          links={[{ label: "© 2026 Hugo Corta" }]}
          secondary={[
            { label: "GitHub", href: "https://github.com/hugocxl" },
            { label: "npm", href: "https://www.npmjs.com/~hugocxl" },
          ]}
        />
      }
    >
      {children}
    </Page>
    </ToastProvider>
  );
}

function App() {
  const route = useRoute();
  const recipe = all.find((item) => item.name === route);
  return <Shell onComponent={Boolean(recipe)}>{recipe ? <ComponentPage recipe={recipe} /> : <Home />}</Shell>;
}

createRoot(document.getElementById("root")!).render(<App />);
