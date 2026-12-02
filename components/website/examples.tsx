// Live examples for every recipe: the React specimen, its code, and the Swift code that
// draws the same thing (the Swift captures come from DSGallery in Sources/Components).
import { useEffect, useState, type ReactNode } from "react";
import "./examples.css";
import {
  Accordion,
  Avatar,
  AvatarGroup,
  Badge,
  BentoGrid,
  BentoTile,
  Breadcrumb,
  Button,
  ButtonGroup,
  Card,
  Checkbox,
  Closer,
  CodeBlock,
  Columns,
  Command,
  CommandMenu,
  Dialog,
  Divider,
  DocsShell,
  EmptyState,
  Figure,
  FigureGrid,
  Footer,
  Hero,
  HeroGrid,
  IconButton,
  Inline,
  Kbd,
  Knob,
  Link,
  LinkList,
  List,
  Masthead,
  Menu,
  Meta,
  Meter,
  Muted,
  Notice,
  OtpField,
  Pagination,
  Progress,
  RadioGroup,
  Readout,
  ReadoutGrid,
  SearchField,
  Section,
  SectionHead,
  SegmentedControl,
  Select,
  Sheet,
  Skeleton,
  Slider,
  SlideSwitch,
  SpecList,
  Spinner,
  Stack,
  Stats,
  Status,
  Steps,
  Subnav,
  Switch,
  Table,
  Tabs,
  Text,
  TextField,
  ThemeToggle,
  Timeline,
  Title,
  Toast,
  Tooltip,
  useToast,
} from "@hugocxl/components/react";
import { ArrowLeftIcon } from "@hugocxl/icons/react/arrow-left";
import { ArrowRightIcon } from "@hugocxl/icons/react/arrow-right";
import { BlocksIcon } from "@hugocxl/icons/react/blocks";
import { BookOpenIcon } from "@hugocxl/icons/react/book-open";
import { CalendarIcon } from "@hugocxl/icons/react/calendar";
import { CloseIcon } from "@hugocxl/icons/react/close";
import { CodeIcon } from "@hugocxl/icons/react/code";
import { EllipsisIcon } from "@hugocxl/icons/react/ellipsis";
import { PencilIcon } from "@hugocxl/icons/react/pencil";
import { PhoneIcon } from "@hugocxl/icons/react/phone";
import { SendIcon } from "@hugocxl/icons/react/send";
import { CommandIcon } from "@hugocxl/icons/react/command";
import { CopyIcon } from "@hugocxl/icons/react/copy";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { FilterIcon } from "@hugocxl/icons/react/filter";
import { FolderIcon } from "@hugocxl/icons/react/folder";
import { MoonIcon } from "@hugocxl/icons/react/moon";
import { PlusIcon } from "@hugocxl/icons/react/plus";
import { SettingsIcon } from "@hugocxl/icons/react/settings";
import { ShareIcon } from "@hugocxl/icons/react/share";
import { TerminalIcon } from "@hugocxl/icons/react/terminal";
import { TrashIcon } from "@hugocxl/icons/react/trash";
import { UserIcon } from "@hugocxl/icons/react/user";
import { EmptyInboxVector } from "@hugocxl/vectors/react/empty-inbox";
import { FastPerformanceVector } from "@hugocxl/vectors/react/fast-performance";
import { HandoffVector } from "@hugocxl/vectors/react/handoff";
import { HowItWorksVector } from "@hugocxl/vectors/react/how-it-works";
import { ModularDesignVector } from "@hugocxl/vectors/react/modular-design";

export type Example = {
  title: string;
  /** Stretch the specimen to the stage's width. */
  fill?: boolean;
  render: () => ReactNode;
  react: string;
};

/** card: what the component's card on the home grid shows, when not its first example. */
export type RecipeExamples = { examples: Example[]; swift?: string; card?: () => ReactNode };

const code = (strings: TemplateStringsArray) => {
  const lines = strings.raw.join("").replace(/^\n/, "").replace(/\s+$/, "").split("\n");
  const indent = Math.min(...lines.filter((line) => line.trim()).map((line) => line.match(/^ */)![0].length));
  return lines.map((line) => line.slice(indent)).join("\n").replace(/\\`/g, "`").replace(/\\\$/g, "$");
};

function Controlled<T>({ initial, children }: { initial: T; children: (value: T, set: (value: T) => void) => ReactNode }) {
  const [value, setValue] = useState(initial);
  return <>{children(value, setValue)}</>;
}

function DialogDemo() {
  const [open, setOpen] = useState(false);
  return (
    <>
      <Button variant="secondary" onClick={() => setOpen(true)}>
        Delete project
      </Button>
      <Dialog
        open={open}
        onClose={() => setOpen(false)}
        title="Delete this project?"
        description="Its pages and history go with it. This cannot be undone."
        actions={
          <>
            <Button variant="secondary" onClick={() => setOpen(false)}>
              Cancel
            </Button>
            <Button onClick={() => setOpen(false)}>Delete project</Button>
          </>
        }
      />
    </>
  );
}

function FormDialogDemo() {
  const [open, setOpen] = useState(false);
  return (
    <>
      <Button icon={<SendIcon />} onClick={() => setOpen(true)}>
        Invite people
      </Button>
      <Dialog
        open={open}
        onClose={() => setOpen(false)}
        title="Invite people"
        description="They get an email with a link that works for seven days."
        actions={
          <>
            <Button variant="secondary" onClick={() => setOpen(false)}>
              Cancel
            </Button>
            <Button onClick={() => setOpen(false)}>Send invites</Button>
          </>
        }
      >
        <TextField label="Emails" placeholder="ana@example.com, li@example.com" />
      </Dialog>
    </>
  );
}

function NoticeDemo() {
  const [visible, setVisible] = useState(true);
  return visible ? (
    <Notice tone="success" title="Your changes are live." onDismiss={() => setVisible(false)}>
      It can take a minute to reach every region.
    </Notice>
  ) : (
    <Button variant="ghost" onClick={() => setVisible(true)}>
      Show the notice again
    </Button>
  );
}

function FigurePagerDemo() {
  const figures = [
    { name: "How it works", vector: <HowItWorksVector /> },
    { name: "Handoff", vector: <HandoffVector /> },
  ];
  const [index, setIndex] = useState(0);
  const step = (by: number) => setIndex((current) => (current + by + figures.length) % figures.length);
  return (
    <Figure wide={false} caption={`Fig. 0${index + 1} / ${figures[index].name}`} pager={{ onPrevious: () => step(-1), onNext: () => step(1) }}>
      {figures[index].vector}
    </Figure>
  );
}

const formatEv = (value: number) => {
  if (Math.abs(value) < 1e-6) return "±0";
  const sign = value > 0 ? "+" : "−";
  const thirds = Math.round(Math.abs(value) * 3);
  const whole = Math.floor(thirds / 3);
  const rest = thirds % 3;
  return `${sign}${whole || rest === 0 ? whole : ""}${rest ? (whole ? " " : "") + (rest === 1 ? "⅓" : "⅔") : ""}`;
};

function LiveMeters() {
  const [level, setLevel] = useState(0.4);
  useEffect(() => {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const timer = setInterval(() => setLevel((current) => Math.min(1, Math.max(0.05, current + (Math.random() - 0.5) * 0.3))), 140);
    return () => clearInterval(timer);
  }, []);
  return (
    <>
      <Meter label="CPU" value={0.68} />
      <Meter label="Input" value={level} variant="dots" segments={16} />
      <Meter label="Storage" value={0.91} tone="warning" format={(v) => `${Math.round(v * 64)} of 64 GB`} />
    </>
  );
}

function CameraPanel() {
  const [active, setActive] = useState("speed");
  const [ev, setEv] = useState(1 + 1 / 3);
  return (
    <Stack>
      <ReadoutGrid columns={3}>
        <Readout label="Lens" value="24" unit="mm" />
        <Readout label="Mode" value="Auto" live />
        <Readout label="Preset" value="Off" dim />
        <Readout label="Speed" value="1/125" onPress={() => setActive("speed")} selected={active === "speed"} />
        <Readout label="ISO" value={250} onPress={() => setActive("iso")} selected={active === "iso"} />
        <Readout label="WB" value="5600" unit="K" onPress={() => setActive("wb")} selected={active === "wb"} />
      </ReadoutGrid>
      <Slider label="EV" min={-3} max={3} step={1 / 3} value={ev} onValueChange={setEv} centered ticks={19} majorEvery={3} format={formatEv} />
    </Stack>
  );
}

function CommandMenuDemo() {
  const [open, setOpen] = useState(false);
  const [last, setLast] = useState<string | null>(null);
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setOpen(true);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);
  const run = (label: string) => () => setLast(label);
  return (
    <>
      <Inline>
        <Button variant="secondary" icon={<CommandIcon />} onClick={() => setOpen(true)}>
          Open the command menu
        </Button>
        <Kbd keys={["⌘", "K"]} />
        {last && <Status tone="success">Ran “{last}”</Status>}
      </Inline>
      <CommandMenu
        open={open}
        onClose={() => setOpen(false)}
        items={[
          { id: "new", label: "New project", group: "Create", icon: <PlusIcon />, hint: "⌘N", onSelect: run("New project") },
          { id: "invite", label: "Invite people", group: "Create", icon: <UserIcon />, onSelect: run("Invite people") },
          { id: "terminal", label: "Open a terminal", group: "Go to", icon: <TerminalIcon />, onSelect: run("Open a terminal") },
          { id: "settings", label: "Settings", group: "Go to", icon: <SettingsIcon />, hint: "⌘,", onSelect: run("Settings") },
          { id: "theme", label: "Switch theme", group: "Preferences", icon: <MoonIcon />, keywords: "dark light appearance", onSelect: run("Switch theme") },
        ]}
      />
    </>
  );
}

function ToastDemo() {
  const toast = useToast();
  return (
    <Inline>
      <Button variant="secondary" onClick={() => toast({ tone: "success", title: "Project archived.", description: "You can restore it for 30 days." })}>
        Archive project
      </Button>
      <Button variant="ghost" onClick={() => toast({ tone: "error", title: "Couldn’t reach the server.", description: "Check your connection and try again.", duration: Infinity })}>
        Show an error
      </Button>
    </Inline>
  );
}

function SheetDemo() {
  const [open, setOpen] = useState(false);
  const [status, setStatus] = useState("all");
  return (
    <>
      <Button variant="secondary" icon={<FilterIcon />} onClick={() => setOpen(true)}>
        Filters
      </Button>
      <Sheet
        open={open}
        onClose={() => setOpen(false)}
        title="Filters"
        description="Narrow the list of projects."
        actions={
          <>
            <Button variant="secondary" onClick={() => setStatus("all")}>
              Reset
            </Button>
            <Button onClick={() => setOpen(false)}>Show results</Button>
          </>
        }
      >
        <div className="dsc-stack">
          <RadioGroup
            label="Status"
            value={status}
            onValueChange={setStatus}
            options={[
              { value: "all", label: "All" },
              { value: "live", label: "Live" },
              { value: "archived", label: "Archived" },
            ]}
          />
          <Switch label="Only mine" />
        </div>
      </Sheet>
    </>
  );
}

export const examples: Record<string, RecipeExamples> = {
  theme: {
    card: () => (
      <>
        <ThemeToggle />
        <Text variant="label">Switch the whole page</Text>
      </>
    ),
    examples: [
      {
        title: "Set up once",
        render: () => (
          <Inline>
            <ThemeToggle />
            <Text tone="muted">Switches this whole page between Night and Paper.</Text>
          </Inline>
        ),
        react: code`
          // main.tsx
          import "@hugocxl/components/styles.css"; // fonts, tokens and components
          import { ThemeToggle, themeScript } from "@hugocxl/components/react";

          // In the document head, before any CSS, to avoid a flash:
          // <script dangerouslySetInnerHTML={{ __html: themeScript }} />

          <ThemeToggle />
        `,
      },
    ],
    swift: code`
      import Components

      @main
      struct FieldworkApp: App {
          var body: some Scene {
              WindowGroup {
                  ContentView().dsTheme() // registers Hedvig Letters and JetBrains Mono, sets ink and the reading type
              }
          }
      }
    `,
  },
  text: {
    examples: [
      {
        title: "Type styles",
        render: () => (
          <>
            <Text variant="title" as="p">Title, the largest text</Text>
            <Text>Reading type carries every page. <Muted>Supporting sentences follow in muted.</Muted></Text>
            <Text variant="small" tone="muted">Small supporting text.</Text>
            <Text variant="label">Label · 5 October 2026</Text>
            <Text variant="code">npm install @hugocxl/components</Text>
          </>
        ),
        react: code`
          <Text variant="title" as="p">Title, the largest text</Text>
          <Text>Reading type carries every page. <Muted>Supporting sentences follow in muted.</Muted></Text>
          <Text variant="small" tone="muted">Small supporting text.</Text>
          <Text variant="label">Label · 5 October 2026</Text>
          <Text variant="code">npm install @hugocxl/components</Text>
        `,
      },
    ],
    swift: code`
      DSText("Title, the largest text", variant: .title)
      DSText("Reading type carries every screen.")
      DSText("Small supporting text, in muted.", variant: .small, tone: .muted)
      DSText("Label · 5 October 2026", variant: .label)
      DSText("npm install @hugocxl/components", variant: .code)
    `,
  },
  button: {
    examples: [
      {
        title: "Variants",
        render: () => (
          <Inline>
            <Button icon={<ArrowRightIcon />}>Get started</Button>
            <Button variant="secondary">Read the docs</Button>
            <Button variant="ghost" icon={<PencilIcon />}>Edit</Button>
          </Inline>
        ),
        react: code`
          <Button icon={<ArrowRightIcon />}>Get started</Button>
          <Button variant="secondary">Read the docs</Button>
          <Button variant="ghost" icon={<PencilIcon />}>Edit</Button>
        `,
      },
      {
        title: "States and links",
        render: () => (
          <Inline>
            <Button disabled>Disabled</Button>
            <Button variant="secondary" href="#/link">A link that looks like a button</Button>
          </Inline>
        ),
        react: code`
          <Button disabled>Disabled</Button>
          <Button variant="secondary" href="/link">A link that looks like a button</Button>
        `,
      },
      {
        title: "Full width, in a group",
        fill: true,
        render: () => (
          <>
            <Button fullWidth>Create account</Button>
            <ButtonGroup align="end">
              <Button variant="secondary">Cancel</Button>
              <Button>Save changes</Button>
            </ButtonGroup>
          </>
        ),
        react: code`
          <Button fullWidth>Create account</Button>
          <ButtonGroup align="end">
            <Button variant="secondary">Cancel</Button>
            <Button>Save changes</Button>
          </ButtonGroup>
        `,
      },
    ],
    swift: code`
      DSButton("Get started", icon: StrokeIcon.arrowRight) { start() }
      DSButton("Read the docs", variant: .secondary) { openDocs() }
      DSButton("Edit", icon: StrokeIcon.pencil, variant: .ghost) { edit() }
      DSButton("Disabled") {}.disabled(true)

      // Or style any SwiftUI button:
      Button("Save changes", action: save).buttonStyle(.ds(.primary, fullWidth: true))
    `,
  },
  "icon-button": {
    examples: [
      {
        title: "Outline and ghost",
        render: () => (
          <Inline>
            <IconButton label="Previous" icon={<ArrowLeftIcon />} />
            <IconButton label="Next" icon={<ArrowRightIcon />} />
            <IconButton variant="ghost" label="Close" icon={<CloseIcon />} />
            <IconButton variant="ghost" label="More" icon={<EllipsisIcon />} />
          </Inline>
        ),
        react: code`
          <IconButton label="Previous" icon={<ArrowLeftIcon />} />
          <IconButton label="Next" icon={<ArrowRightIcon />} />
          <IconButton variant="ghost" label="Close" icon={<CloseIcon />} />
          <IconButton variant="ghost" label="More" icon={<EllipsisIcon />} />
        `,
      },
    ],
    swift: code`
      DSIconButton(StrokeIcon.arrowLeft, label: "Previous") { previous() }
      DSIconButton(StrokeIcon.arrowRight, label: "Next") { next() }
      DSIconButton(StrokeIcon.close, label: "Close", variant: .ghost) { dismiss() }
    `,
  },
  link: {
    examples: [
      {
        title: "Inline and standalone",
        render: () => (
          <>
            <Text>
              Read the <Link href="#/">documentation</Link> for setup.
            </Text>
            <Inline>
              <Link variant="standalone" icon={<BookOpenIcon />} href="#/">Changelog</Link>
              <Link variant="standalone" external href="https://github.com/hugocxl/stack">GitHub</Link>
            </Inline>
          </>
        ),
        react: code`
          <Text>Read the <Link href="/docs">documentation</Link> for setup.</Text>
          <Link variant="standalone" icon={<BookOpenIcon />} href="/changelog">Changelog</Link>
          <Link variant="standalone" external href="https://github.com/hugocxl/stack">GitHub</Link>
        `,
      },
    ],
    swift: code`
      DSLink("Read the documentation", destination: docsURL)
      DSLink("Changelog", destination: changelogURL, icon: StrokeIcon.bookOpen, variant: .standalone)
      DSLink("GitHub", destination: githubURL, variant: .standalone, external: true)
    `,
  },
  "text-field": {
    examples: [
      {
        title: "With help and with an error",
        fill: true,
        render: () => (
          <div className="dsc-stack">
            <TextField label="Email" type="email" placeholder="you@example.com" help="We only write when something ships." />
            <TextField label="Project name" defaultValue="fieldwork!" error="Use letters, numbers and dashes only." />
          </div>
        ),
        react: code`
          <TextField label="Email" type="email" placeholder="you@example.com"
            help="We only write when something ships." />
          <TextField label="Project name" defaultValue="fieldwork!"
            error="Use letters, numbers and dashes only." />
        `,
      },
      {
        title: "With an action, and multiline",
        fill: true,
        render: () => (
          <div className="dsc-stack">
            <TextField
              label="Get the release notes"
              placeholder="you@example.com"
              action={<IconButton variant="ghost" label="Subscribe" icon={<ArrowRightIcon />} />}
            />
            <TextField label="Message" multiline placeholder="What are you building?" />
            <TextField label="Disabled" disabled defaultValue="Read only" />
          </div>
        ),
        react: code`
          <TextField label="Get the release notes" placeholder="you@example.com"
            action={<IconButton variant="ghost" label="Subscribe" icon={<ArrowRightIcon />} />} />
          <TextField label="Message" multiline placeholder="What are you building?" />
          <TextField label="Disabled" disabled defaultValue="Read only" />
        `,
      },
    ],
    swift: code`
      DSTextField("Email", text: $email, placeholder: "you@example.com",
                  help: "We only write when something ships.")
      DSTextField("Project name", text: $name, error: nameError)
      DSTextField("Message", text: $message, multiline: true)
      DSTextField("Get the release notes", text: $email) {
          DSIconButton(StrokeIcon.arrowRight, label: "Subscribe", variant: .ghost) { subscribe() }
      }
    `,
  },
  checkbox: {
    examples: [
      {
        title: "Options in a form",
        render: () => (
          <div>
            <Checkbox label="Send me release notes" defaultChecked />
            <Checkbox label="Include pre-releases" description="Betas ship every Tuesday." />
            <Checkbox label="Disabled" disabled />
          </div>
        ),
        react: code`
          <Checkbox label="Send me release notes" defaultChecked />
          <Checkbox label="Include pre-releases" description="Betas ship every Tuesday." />
          <Checkbox label="Disabled" disabled />
        `,
      },
    ],
    swift: code`
      DSCheckbox("Send me release notes", isOn: $releaseNotes)
      DSCheckbox("Include pre-releases", isOn: $preReleases, description: "Betas ship every Tuesday.")
    `,
  },
  switch: {
    examples: [
      {
        title: "Settings",
        fill: true,
        render: () => (
          <div>
            <Switch label="Sounds" description="Play a sound when a task finishes." defaultChecked />
            <Switch label="Reduce motion" />
          </div>
        ),
        react: code`
          <Switch label="Sounds" description="Play a sound when a task finishes." defaultChecked />
          <Switch label="Reduce motion" />
        `,
      },
    ],
    swift: code`
      DSSwitch("Sounds", isOn: $sounds, description: "Play a sound when a task finishes.")
      DSSwitch("Reduce motion", isOn: $reduceMotion)
    `,
  },
  "radio-group": {
    examples: [
      {
        title: "Pick one",
        render: () => (
          <Controlled initial="team">
            {(value, setValue) => (
              <RadioGroup
                label="Plan"
                value={value}
                onValueChange={setValue}
                options={[
                  { value: "personal", label: "Personal", description: "For one person and their side projects." },
                  { value: "team", label: "Team", description: "Shared projects and roles." },
                  { value: "enterprise", label: "Enterprise", description: "Single sign-on and audit logs.", disabled: true },
                ]}
              />
            )}
          </Controlled>
        ),
        react: code`
          const [plan, setPlan] = useState("team");

          <RadioGroup label="Plan" value={plan} onValueChange={setPlan} options={[
            { value: "personal", label: "Personal", description: "For one person and their side projects." },
            { value: "team", label: "Team", description: "Shared projects and roles." },
            { value: "enterprise", label: "Enterprise", description: "Single sign-on and audit logs.", disabled: true },
          ]} />
        `,
      },
    ],
    swift: code`
      DSRadioGroup("Plan", selection: $plan, options: [
          DSOption("personal", label: "Personal", description: "For one person and their side projects."),
          DSOption("team", label: "Team", description: "Shared projects and roles."),
      ])
    `,
  },
  select: {
    examples: [
      {
        title: "A long list",
        fill: true,
        render: () => (
          <Select
            label="Region"
            defaultValue="eu"
            help="Where your data is stored."
            options={[
              { value: "eu", label: "Europe" },
              { value: "us", label: "United States" },
              { value: "ap", label: "Asia Pacific" },
              { value: "sa", label: "South America" },
            ]}
          />
        ),
        react: code`
          <Select label="Region" defaultValue="eu" help="Where your data is stored." options={[
            { value: "eu", label: "Europe" },
            { value: "us", label: "United States" },
            { value: "ap", label: "Asia Pacific" },
          ]} />
        `,
      },
    ],
    swift: code`
      DSSelect("Region", selection: $region, options: [
          DSOption("eu", label: "Europe"),
          DSOption("us", label: "United States"),
          DSOption("ap", label: "Asia Pacific"),
      ], help: "Where your data is stored.")
    `,
  },
  "segmented-control": {
    examples: [
      {
        title: "Switch the view",
        render: () => (
          <>
            <Controlled initial="week">
              {(value, setValue) => (
                <SegmentedControl
                  label="Period"
                  value={value}
                  onValueChange={setValue}
                  options={[
                    { value: "day", label: "Day" },
                    { value: "week", label: "Week" },
                    { value: "month", label: "Month" },
                  ]}
                />
              )}
            </Controlled>
            <Controlled initial="swift">
              {(value, setValue) => (
                <SegmentedControl
                  label="Platform"
                  value={value}
                  onValueChange={setValue}
                  options={[
                    { value: "react", label: "React", icon: <CodeIcon /> },
                    { value: "swift", label: "Swift", icon: <PhoneIcon /> },
                  ]}
                />
              )}
            </Controlled>
          </>
        ),
        react: code`
          const [period, setPeriod] = useState("week");

          <SegmentedControl label="Period" value={period} onValueChange={setPeriod} options={[
            { value: "day", label: "Day" },
            { value: "week", label: "Week" },
            { value: "month", label: "Month" },
          ]} />
        `,
      },
    ],
    swift: code`
      DSSegmentedControl("Period", selection: $period, options: [
          DSOption("day", label: "Day"),
          DSOption("week", label: "Week"),
          DSOption("month", label: "Month"),
      ])
    `,
  },
  status: {
    examples: [
      {
        title: "Dots and icons",
        render: () => (
          <>
            <Inline>
              <Status>Beta</Status>
              <Status tone="success">Operational</Status>
              <Status tone="warning">Degraded</Status>
            </Inline>
            <Inline>
              <Status tone="error" mark="icon">Down</Status>
              <Status tone="info" mark="icon">Scheduled</Status>
              <Status tone="neutral">Draft</Status>
            </Inline>
            <Status tone="success" mark="icon" appearance="text">All systems operational</Status>
          </>
        ),
        react: code`
          <Status>Beta</Status>
          <Status tone="success">Operational</Status>
          <Status tone="warning">Degraded</Status>
          <Status tone="error" mark="icon">Down</Status>
          <Status tone="info" mark="icon">Scheduled</Status>
          <Status tone="neutral">Draft</Status>
          <Status tone="success" mark="icon" appearance="text">All systems operational</Status>
        `,
      },
      {
        title: "As a tag",
        render: () => (
          <Inline gap={5}>
            <Status pulse>Live</Status>
            <Status tone="ink">On device</Status>
            <Status tone="neutral">Always on</Status>
            <Status tone="ink" appearance="mono">v0.4.0</Status>
          </Inline>
        ),
        react: code`
          <Status pulse>Live</Status>
          <Status tone="ink">On device</Status>
          <Status tone="neutral">Always on</Status>
          <Status tone="ink" appearance="mono">v0.4.0</Status>
        `,
      },
    ],
    swift: code`
      DSStatus("Beta")
      DSStatus("Operational", tone: .success)
      DSStatus("Down", tone: .error, mark: .icon)
      DSStatus("All systems operational", tone: .success, mark: .icon, appearance: .text)
    `,
  },
  notice: {
    examples: [
      {
        title: "Tones",
        fill: true,
        render: () => (
          <>
            <NoticeDemo />
            <Notice tone="error" title="The import failed." action={<Button variant="ghost">Download the rows</Button>}>
              Three rows have no email. Fix them and try again.
            </Notice>
            <Notice tone="warning" title="Your trial ends in three days." />
            <Notice tone="info" title="Maintenance on Sunday at 02:00 UTC." />
          </>
        ),
        react: code`
          <Notice tone="success" title="Your changes are live." onDismiss={hide}>
            It can take a minute to reach every region.
          </Notice>
          <Notice tone="error" title="The import failed."
            action={<Button variant="ghost">Download the rows</Button>}>
            Three rows have no email. Fix them and try again.
          </Notice>
          <Notice tone="warning" title="Your trial ends in three days." />
        `,
      },
    ],
    swift: code`
      DSNotice("Your changes are live.", message: "It can take a minute to reach every region.",
               tone: .success, onDismiss: { showNotice = false })
      DSNotice("The import failed.", message: "Three rows have no email.", tone: .error) {
          DSButton("Download the rows", variant: .ghost) { download() }
      }
    `,
  },
  dialog: {
    examples: [
      {
        title: "Confirm",
        render: () => <DialogDemo />,
        react: code`
          const [open, setOpen] = useState(false);

          <Dialog open={open} onClose={() => setOpen(false)}
            title="Delete this project?"
            description="Its pages and history go with it. This cannot be undone."
            actions={<>
              <Button variant="secondary" onClick={() => setOpen(false)}>Cancel</Button>
              <Button onClick={remove}>Delete project</Button>
            </>} />
        `,
      },
      {
        title: "A short task",
        render: () => <FormDialogDemo />,
        react: code`
          <Dialog open={open} onClose={close} title="Invite people"
            description="They get an email with a link that works for seven days."
            actions={<>…</>}>
            <TextField label="Emails" placeholder="ana@example.com, li@example.com" />
          </Dialog>
        `,
      },
    ],
    swift: code`
      content
          .dsDialog(isPresented: $confirmDelete,
                    title: "Delete this project?",
                    description: "Its pages and history go with it. This cannot be undone.") {
              DSButton("Cancel", variant: .secondary) { confirmDelete = false }
              DSButton("Delete project") { remove() }
          }
    `,
  },
  progress: {
    examples: [
      {
        title: "Known and unknown length",
        fill: true,
        render: () => (
          <>
            <Progress value={0.64} label="Uploading 3 files" />
            <Progress label="Preparing the export" />
          </>
        ),
        react: code`
          <Progress value={0.64} label="Uploading 3 files" />
          <Progress label="Preparing the export" />
        `,
      },
    ],
    swift: code`
      DSProgress(value: 0.64, label: "Uploading 3 files")
      DSProgress(label: "Preparing the export")
    `,
  },
  meter: {
    examples: [
      {
        title: "Bars and dots",
        fill: true,
        render: () => <LiveMeters />,
        react: code`
          <Meter label="CPU" value={0.68} />
          <Meter label="Input" value={level} variant="dots" segments={16} />
          <Meter label="Storage" value={0.91} tone="warning" format={(v) => \`\${Math.round(v * 64)} of 64 GB\`} />
        `,
      },
    ],
    swift: code`
      DSMeter(value: 0.68, label: "CPU")
      DSMeter(value: level, label: "Input", segments: 16, variant: .dots)
      DSMeter(value: 0.91, label: "Storage", tone: .warning) { "\(Int(($0 * 64).rounded())) of 64 GB" }
    `,
  },
  knob: {
    examples: [
      {
        title: "A bank of knobs",
        render: () => (
          <Inline style={{ gap: "var(--ds-space-5)" }}>
            <Knob label="Tone" defaultValue={30} />
            <Knob label="Drive" defaultValue={72} />
            <Knob label="Space" defaultValue={50} />
            <Knob label="Mix" defaultValue={18} />
          </Inline>
        ),
        react: code`
          <Knob label="Tone" defaultValue={30} />
          <Knob label="Drive" defaultValue={72} />
          <Knob label="Space" defaultValue={50} />
          <Knob label="Mix" defaultValue={18} />
        `,
      },
      {
        title: "Sizes and readings",
        render: () => (
          <Inline style={{ gap: "var(--ds-space-6)", alignItems: "flex-end" }}>
            <Knob size="small" label="Pan" min={-50} max={50} defaultValue={0} format={(v) => (v === 0 ? "C" : v < 0 ? `L${-v}` : `R${v}`)} />
            <Knob label="Gain" min={-24} max={24} step={0.5} defaultValue={0} format={(v) => `${v > 0 ? "+" : ""}${v.toFixed(1)} dB`} />
            <Knob size="large" label="Tempo" min={60} max={200} defaultValue={128} format={(v) => `${v} BPM`} />
          </Inline>
        ),
        react: code`
          <Knob size="small" label="Pan" min={-50} max={50} defaultValue={0}
            format={(v) => (v === 0 ? "C" : v < 0 ? \`L\${-v}\` : \`R\${v}\`)} />
          <Knob label="Gain" min={-24} max={24} step={0.5} defaultValue={0}
            format={(v) => \`\${v > 0 ? "+" : ""}\${v.toFixed(1)} dB\`} />
          <Knob size="large" label="Tempo" min={60} max={200} defaultValue={128} format={(v) => \`\${v} BPM\`} />
        `,
      },
    ],
    swift: code`
      DSKnob("Tone", value: $tone, defaultValue: 50)
      DSKnob("Gain", value: $gain, in: -24...24, step: 0.5, size: .large) { String(format: "%+.1f dB", $0) }
    `,
  },
  slider: {
    examples: [
      {
        title: "Volume",
        fill: true,
        render: () => <Slider label="Volume" defaultValue={64} max={127} ticks={33} majorEvery={4} />,
        react: code`<Slider label="Volume" defaultValue={64} max={127} ticks={33} majorEvery={4} />`,
      },
      {
        title: "Around zero, with marks",
        fill: true,
        render: () => (
          <Slider
            label="Exposure"
            min={-3}
            max={3}
            step={1 / 3}
            defaultValue={1 + 1 / 3}
            centered
            ticks={19}
            majorEvery={3}
            marks={[-3, -2, -1, 0, 1, 2, 3].map((v) => ({ value: v, label: v > 0 ? `+${v}` : String(v) }))}
            format={formatEv}
          />
        ),
        react: code`
          <Slider label="Exposure" min={-3} max={3} step={1 / 3} defaultValue={4 / 3} centered ticks={19} majorEvery={3}
            marks={[-3, -2, -1, 0, 1, 2, 3].map((v) => ({ value: v, label: v > 0 ? \`+\${v}\` : String(v) }))}
            format={formatEv} />
        `,
      },
    ],
    swift: code`
      DSSlider("Volume", value: $volume, in: 0...127, ticks: 33, majorEvery: 4)
      DSSlider("Exposure", value: $ev, in: -3...3, step: 1.0 / 3, ticks: 19, majorEvery: 3, centered: true, format: formatEV)
    `,
  },
  "slide-switch": {
    examples: [
      {
        title: "Vertical and horizontal",
        render: () => (
          <Inline style={{ gap: "var(--ds-space-7)", alignItems: "flex-start" }}>
            <SlideSwitch
              label="Output"
              defaultValue="cue"
              options={[
                { value: "main", label: "Main" },
                { value: "cue", label: "Cue" },
                { value: "both", label: "Both" },
              ]}
            />
            <SlideSwitch
              label="Quality"
              orientation="horizontal"
              defaultValue="mid"
              options={[
                { value: "lo", label: "Lo" },
                { value: "mid", label: "Mid" },
                { value: "hi", label: "Hi" },
              ]}
            />
          </Inline>
        ),
        react: code`
          <SlideSwitch label="Output" defaultValue="cue" options={[
            { value: "main", label: "Main" },
            { value: "cue", label: "Cue" },
            { value: "both", label: "Both" },
          ]} />
          <SlideSwitch label="Quality" orientation="horizontal" defaultValue="mid" options={[
            { value: "lo", label: "Lo" }, { value: "mid", label: "Mid" }, { value: "hi", label: "Hi" },
          ]} />
        `,
      },
    ],
    swift: code`
      DSSlideSwitch("Output", selection: $output, options: [
          DSOption("main", label: "Main"), DSOption("cue", label: "Cue"), DSOption("both", label: "Both"),
      ])
      DSSlideSwitch("Quality", selection: $quality, options: qualities, orientation: .horizontal)
    `,
  },
  readout: {
    examples: [
      {
        title: "An instrument panel",
        fill: true,
        render: () => <CameraPanel />,
        react: code`
          <ReadoutGrid columns={3}>
            <Readout label="Lens" value="24" unit="mm" />
            <Readout label="Mode" value="Auto" live />
            <Readout label="Preset" value="Off" dim />
            <Readout label="Speed" value="1/125" onPress={editSpeed} selected />
            <Readout label="ISO" value={250} onPress={editIso} />
            <Readout label="WB" value="5600" unit="K" onPress={editWhiteBalance} />
          </ReadoutGrid>
        `,
      },
    ],
    swift: code`
      DSReadoutGrid(columns: 3) {
          DSReadout("Lens", value: "24", unit: "mm")
          DSReadout("Mode", value: "Auto", live: true)
          DSReadout("Preset", value: "Off", dim: true)
          DSReadout("Speed", value: "1/125", selected: editing == .speed) { editing = .speed }
          DSReadout("ISO", value: "250", selected: editing == .iso) { editing = .iso }
      }
    `,
  },
  title: {
    examples: [
      {
        title: "With a byline",
        render: () => <Title byline="Fieldwork team">Public testing is beginning</Title>,
        react: code`<Title byline="Fieldwork team">Public testing is beginning</Title>`,
      },
    ],
    swift: code`DSTitle("Public testing is beginning", byline: "Fieldwork team")`,
  },
  hero: {
    examples: [
      {
        title: "Headline, muted period, lead and command",
        fill: true,
        render: () => (
          <Hero period subhead="Every deploy becomes a note your team reads in a minute." command="pnpm create fieldwork">
            Field notes for teams that ship
          </Hero>
        ),
        react: code`
          <Hero period subhead="Every deploy becomes a note your team reads in a minute." command="pnpm create fieldwork">
            Field notes for teams that ship
          </Hero>
        `,
      },
      {
        title: "With an eyebrow and actions",
        fill: true,
        render: () => (
          <Hero
            eyebrow="01 · Fieldwork"
            period
            subhead="Every deploy becomes a note your team reads in a minute."
            primary={{ label: "Download for macOS", href: "#/hero" }}
            secondary={{ label: "View the docs", href: "#/hero" }}
          >
            Field notes for teams
          </Hero>
        ),
        react: code`
          <Hero
            eyebrow="01 · Fieldwork"
            period
            subhead="Every deploy becomes a note your team reads in a minute."
            primary={{ label: "Download for macOS", href: "/download" }}
            secondary={{ label: "View the docs", href: "/docs" }}
          >
            Field notes for teams
          </Hero>
        `,
      },
    ],
    swift: code`
      DSHero(
          "Field notes for teams that ship",
          eyebrow: "Fieldwork",
          subhead: "Every deploy becomes a note your team reads in a minute.",
          primary: DSHeroAction("Download") { download() },
          secondary: DSHeroAction("View the docs") { openDocs() },
          command: "pnpm create fieldwork"
      )
    `,
  },
  meta: {
    examples: [
      {
        title: "Status, version and date",
        render: () => (
          <Meta
            style={{ marginTop: 0 }}
            items={[<Status key="s">Beta</Status>, "Version 0.4", <time key="d" dateTime="2026-10-05">5 October 2026</time>]}
          />
        ),
        react: code`
          <Meta items={[
            <Status>Beta</Status>,
            "Version 0.4",
            <time dateTime="2026-10-05">5 October 2026</time>,
          ]} />
        `,
      },
    ],
    swift: code`DSMeta([.status("Beta", .accent), .text("Version 0.4"), .text("5 October 2026")])`,
  },
  section: {
    examples: [
      {
        title: "Heading and paragraphs",
        render: () => (
          <Section heading="What is available" style={{ marginTop: 0 }}>
            <p>
              Testing is limited to the macOS app. <Muted>Linux and Windows follow once the first wave is stable.</Muted>
            </p>
            <p>
              Read the <a href="#/">documentation</a> for setup.
            </p>
          </Section>
        ),
        react: code`
          <Section heading="What is available" id="what-is-available">
            <p>Testing is limited to the macOS app. <Muted>Linux and Windows follow once the first wave is stable.</Muted></p>
            <p>Read the <a href="/docs">documentation</a> for setup.</p>
          </Section>
        `,
      },
    ],
    swift: code`
      DSSection("What is available") {
          DSText("Testing is limited to the macOS app.")
      }
    `,
  },
  divider: {
    examples: [
      {
        title: "Between groups",
        fill: true,
        render: () => (
          <div>
            <Text>Above the hairline</Text>
            <Divider />
            <Text>Below the hairline</Text>
          </div>
        ),
        react: code`<Divider />`,
      },
    ],
    swift: code`DSDivider()`,
  },
  "code-block": {
    examples: [
      {
        title: "With a label",
        fill: true,
        render: () => <CodeBlock label="Terminal" code={'npm install @hugocxl/components\nimport "@hugocxl/components/styles.css"'} />,
        react: code`
          <CodeBlock label="Terminal" code={\`npm install @hugocxl/components
          import "@hugocxl/components/styles.css"\`} />
        `,
      },
    ],
    swift: code`DSCodeBlock("npm install @hugocxl/components", label: "Terminal")`,
  },
  command: {
    examples: [
      {
        title: "One command to copy",
        render: () => <Command command="pnpm add @hugocxl/components" />,
        react: code`<Command command="pnpm add @hugocxl/components" />`,
      },
      {
        title: "Small, without the caret",
        render: () => (
          <Stack align="start">
            <Command size="sm" caret={false} command="npx @hugocxl/ai init" copyLabel="Copy the init command" />
            <Command size="sm" prompt={false} caret={false} copyable={false} command="swift test" />
          </Stack>
        ),
        react: code`
          <Command size="sm" caret={false} command="npx @hugocxl/ai init" copyLabel="Copy the init command" />
          <Command size="sm" prompt={false} caret={false} copyable={false} command="swift test" />
        `,
      },
    ],
    swift: code`DSCommand("pnpm add @hugocxl/components")`,
  },
  list: {
    examples: [
      {
        title: "A changelog",
        fill: true,
        render: () => (
          <List
            items={[
              { label: "0.2.0", title: "Dialogs and notices", description: "Confirm, inform and warn without leaving the page." },
              { label: "0.1.0", title: "The first components", description: "Buttons, fields and status for React and Swift." },
            ]}
          />
        ),
        react: code`
          <List items={[
            { label: "0.2.0", title: "Dialogs and notices", description: "Confirm, inform and warn without leaving the page." },
            { label: "0.1.0", title: "The first components", description: "Buttons, fields and status for React and Swift." },
          ]} />
        `,
      },
      {
        title: "Settings rows",
        fill: true,
        render: () => (
          <List
            density="compact"
            items={[
              { title: "Notifications", trailing: "On", href: "#/list" },
              { title: "Billing", trailing: "Team plan", href: "#/list" },
              { title: "Status", trailing: <Status tone="success">Operational</Status> },
            ]}
          />
        ),
        react: code`
          <List density="compact" items={[
            { title: "Notifications", trailing: "On", href: "/settings/notifications" },
            { title: "Billing", trailing: "Team plan", href: "/settings/billing" },
            { title: "Status", trailing: <Status tone="success">Operational</Status> },
          ]} />
        `,
      },
    ],
    swift: code`
      DSList([
          DSListItem("Dialogs and notices", label: "0.2.0", description: "Confirm, inform and warn."),
          DSListItem("Notifications", trailing: "On") { path.append(.notifications) },
      ])
    `,
  },
  table: {
    examples: [
      {
        title: "Plans",
        fill: true,
        render: () => (
          <Table
            caption="Plans"
            columns={[{ label: "Plan" }, { label: "Projects" }, { label: "Price", align: "end" }]}
            rows={[
              ["Personal", "3", "Free"],
              ["Team", "Unlimited", "€12 / month"],
              ["Enterprise", "Unlimited", "Talk to us"],
            ]}
          />
        ),
        react: code`
          <Table caption="Plans"
            columns={[{ label: "Plan" }, { label: "Projects" }, { label: "Price", align: "end" }]}
            rows={[
              ["Personal", "3", "Free"],
              ["Team", "Unlimited", "€12 / month"],
            ]} />
        `,
      },
    ],
  },
  figure: {
    examples: [
      {
        title: "A vector",
        fill: true,
        render: () => (
          <Figure wide={false} caption="Fig. 01 / How it works">
            <HowItWorksVector />
          </Figure>
        ),
        react: code`
          import { HowItWorksVector } from "@hugocxl/vectors/react/how-it-works";

          <Figure caption="Fig. 01 / How it works"><HowItWorksVector /></Figure>
        `,
      },
      {
        title: "With a pager",
        fill: true,
        render: () => <FigurePagerDemo />,
        react: code`
          <Figure caption={caption} pager={{ onPrevious: previous, onNext: next }}>
            {vector}
          </Figure>
        `,
      },
    ],
    swift: code`DSFigure(Vector.howItWorks, caption: "Fig. 01 / How it works", title: "How it works")`,
  },
  "figure-grid": {
    examples: [
      {
        title: "Three features",
        fill: true,
        render: () => (
          <FigureGrid
            wide={false}
            items={[
              { media: <ModularDesignVector />, title: "Purpose-built", text: "Shaped by teams who ship daily." },
              { media: <HandoffVector />, title: "Shared", text: "From the first draft to the merge." },
              { media: <FastPerformanceVector />, title: "Designed for speed", text: "Less noise, more momentum." },
            ]}
          />
        ),
        react: code`
          <FigureGrid items={[
            { media: <ModularDesignVector />, title: "Purpose-built", text: "Shaped by teams who ship daily." },
            { media: <HandoffVector />, title: "Shared", text: "From the first draft to the merge." },
            { media: <FastPerformanceVector />, title: "Designed for speed", text: "Less noise, more momentum." },
          ]} />
        `,
      },
    ],
    swift: code`
      DSFigureGrid([
          DSFigureGridItem("Purpose-built", vector: Vector.modularDesign, text: "Shaped by teams who ship daily."),
          DSFigureGridItem("Designed for speed", vector: Vector.fastPerformance, text: "Less noise, more momentum."),
      ])
    `,
  },
  page: {
    examples: [
      {
        title: "This website",
        render: () => <Text tone="muted">This page is a Page: masthead, the reading column and the footer.</Text>,
        react: code`
          <Page
            masthead={<Masthead wordmark="Fieldwork" links={[{ label: "Docs", href: "/docs", icon: <BookOpenIcon /> }]} />}
            footer={<Footer links={[{ label: "© 2026 Fieldwork" }]} secondary={[{ label: "GitHub", href: "…" }]} />}
          >
            <Hero period command="pnpm create fieldwork">Field notes for teams that ship</Hero>
            <Section>…</Section>
          </Page>
        `,
      },
    ],
    swift: code`
      DSPage {
          DSHero("Field notes for teams that ship", eyebrow: "Fieldwork")
          DSMeta([.status("Beta", .accent), .text("5 October 2026")])
          DSSection { DSText("…") }
      }
    `,
  },
  masthead: {
    examples: [
      {
        title: "Items, a menu, a page link and the theme switch",
        fill: true,
        render: () => (
          <Masthead
            style={{ position: "relative", margin: 0, width: "100%" }}
            wordmark="Fieldwork"
            href="#/masthead"
            links={[{ label: "Docs", href: "#/masthead", icon: <BookOpenIcon />, current: true }]}
            menu={{
              label: "More",
              icon: <BlocksIcon />,
              items: [{ label: "Changelog", href: "#/masthead", icon: <CalendarIcon />, description: "What shipped, newest first" }],
            }}
            pageLink={{ label: "Download", href: "#/masthead" }}
          />
        ),
        react: code`
          <Masthead
            wordmark="Fieldwork"
            href="/"
            links={[{ label: "Docs", href: "/docs", icon: <BookOpenIcon />, current: true }]}
            menu={{
              label: "More",
              icon: <BlocksIcon />,
              items: [{ label: "Changelog", href: "/changelog", icon: <CalendarIcon />, description: "What shipped, newest first" }],
            }}
            pageLink={{ label: "Download", href: "/download" }}
          />
        `,
      },
    ],
    swift: code`
      @State private var appearance = DSAppearance.system

      DSMasthead(
          "Fieldwork",
          home: { route = .home },
          items: [DSNavItem("Docs", icon: StrokeIcon.bookOpen, current: true) { route = .docs }],
          menu: DSNavMenu("More", icon: StrokeIcon.blocks, items: [
              DSNavItem("Changelog", icon: StrokeIcon.calendar, detail: "What shipped, newest first", destination: changelogURL),
          ]),
          appearance: $appearance,
          scrolled: scrolled
      )
    `,
  },
  footer: {
    examples: [
      {
        title: "Words at both ends",
        fill: true,
        render: () => (
          <Footer
            style={{ margin: 0, paddingBottom: 0, width: "100%" }}
            links={[{ label: "© 2026 Fieldwork" }]}
            secondary={[{ label: "GitHub", href: "#/footer" }, { label: "npm", href: "#/footer" }]}
          />
        ),
        react: code`
          <Footer
            links={[{ label: "© 2026 Fieldwork" }]}
            secondary={[{ label: "GitHub", href: "https://github.com/…" }, { label: "npm", href: "https://www.npmjs.com/…" }]} />
        `,
      },
    ],
    swift: code`
      DSFooter(
          [DSFooterItem("© 2026 Fieldwork")],
          trailing: [DSFooterItem("GitHub", destination: githubURL), DSFooterItem("npm", destination: npmURL)]
      )
    `,
  },
  density: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/density-dark.png" alt="" loading="lazy" />,
    swift: code`
      ContentView()
          .dsTheme()
          .dsDensity(.compact) // a desktop tool: 13pt reading, 28pt targets
    `,
  },
  pane: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/pane-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSPane("Inspector", icon: StrokeIcon.sliders, accessories: {
          DSIconButton(StrokeIcon.refreshCcw, label: "Reset", variant: .ghost) { reset() }
      }) {
          InspectorContent()
      }
    `,
  },
  toolbar: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/toolbar-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSToolbar {
          DSIconButton(StrokeIcon.folder, label: "Media", variant: .ghost, isOn: showsMedia) { showsMedia.toggle() }
      } center: {
          DSIconButton(StrokeIcon.sparkles, label: "Assistant", variant: .ghost) { openAssistant() }
      } trailing: {
          DSButton("Export", icon: StrokeIcon.upload) { export() }
      }
    `,
  },
  disclosure: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/disclosure-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSDisclosure("Transform", isExpanded: $showsTransform) {
          DSSlider("Scale", value: $scale, in: 0...400, ticks: 0)
      }
    `,
  },
  "property-row": {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/property-row-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSPropertyRow("Opacity") {
          DSSlider(value: $opacity, in: 0...100, ticks: 0, defaultValue: 100, editable: true,
                   onEditingChanged: { editing in if !editing { commitUndo() } })
      }
    `,
  },
  row: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/row-dark.png" alt="" loading="lazy" />,
    swift: code`
      ForEach(items) { item in
          Text(item.name).dsRow(selected: item.id == selection)
              .onTapGesture { selection = item.id }
      }
    `,
  },
  "data-mark": {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/data-mark-dark.png" alt="" loading="lazy" />,
    swift: code`
      Text(clip.name)
          .frame(width: width, height: 32, alignment: .leading)
          .dsDataMark(.pink, selected: isSelected)
    `,
  },
  fader: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/fader-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSFader("In", value: $input, level: inputLevel, defaultValue: 70,
              onEditingChanged: { editing in if !editing { commitUndo() } })
    `,
  },
  rack: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/rack-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSRack("Node 1 FX", pages: 4, page: $page) {
          HStack {
              DSKnob("Volume", value: $volume, size: .small, style: .arc)
              DSKnob("Pan", value: $pan, in: -100...100, size: .small, style: .arc, centered: true)
          }
      }
    `,
  },
  grid: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/grid-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSGrid(columns: 3) {
          DSGridHeader("Dynamics")
          DSKnob("Threshold", value: $threshold, style: .arc).dsSpan(1)
          DSKnob("Ratio", value: $ratio, style: .arc).dsSpan(1)
          DSKnob("Attack", value: $attack, style: .arc).dsSpan(1)
          DSPropertyRow("Mode") { DSSegmentedControl("Mode", selection: $mode, options: modes) }
      }
    `,
  },
  screen: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/screen-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSScreen {
          DSScreenTabs("Mode", selection: $mode, options: modes)
          DSScreenReadout("Req/s", value: "1,284")
          DSScreenBars(values: levels)
      }
    `,
  },
  "data-table": {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/data-table-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSDataTable(columns: ["Project", "Branch", "Age"], rows: rows, active: playing)
    `,
  },
  drum: {
    examples: [],
    card: () => <img className="site-swift-card" src="swift/drum-dark.png" alt="" loading="lazy" />,
    swift: code`
      DSDrum("Sample rate", selection: $rate, options: rates)
    `,
  },
  "hero-grid": {
    examples: [
      {
        title: "A glyph field behind the hero",
        fill: true,
        render: () => (
          <HeroGrid preset="current" seed={2147}>
            <Hero period subhead="Glyphs drift in soft blobs and lift near the pointer." command="pnpm add @hugocxl/components">
              Glyph field
            </Hero>
          </HeroGrid>
        ),
        react: code`
          <HeroGrid preset="current" seed={2147}>
            <Hero period subhead="Glyphs drift in soft blobs and lift near the pointer." command="pnpm add @hugocxl/components">
              Glyph field
            </Hero>
          </HeroGrid>
        `,
      },
      {
        title: "Presets: bloom, contour and signal",
        fill: true,
        render: () => (
          <Stack>
            <HeroGrid preset="bloom" seed={31}>
              <Title byline="Two blobs that gather and part.">Bloom</Title>
            </HeroGrid>
            <HeroGrid preset="contour" seed={19}>
              <Title byline="A ring of dashes, like a survey line.">Contour</Title>
            </HeroGrid>
            <HeroGrid preset="signal" seed={42}>
              <Title byline="A diagonal of small clusters.">Signal</Title>
            </HeroGrid>
          </Stack>
        ),
        react: code`
          <HeroGrid preset="bloom" seed={31}>
            <Title>Bloom</Title>
          </HeroGrid>
        `,
      },
      {
        title: "Your own glyphs, density and speed",
        fill: true,
        render: () => (
          <HeroGrid seed={7} field={{ blobs: [{ x: 0.25, y: 0.4, rx: 0.3, ry: 0.5 }, { x: 0.8, y: 0.6, rx: 0.18, ry: 0.3, weight: 0.7, ring: 0.5 }] }} glyphs="·+▪" density={0.6} cell={16} drift={0.5} pointer={false}>
            <Title byline="Your own blobs, as fractions of the canvas; glyphs from quiet to bright, density, cell and drift.">Custom</Title>
          </HeroGrid>
        ),
        react: code`
          <HeroGrid
            seed={7}
            field={{ blobs: [{ x: 0.25, y: 0.4, rx: 0.3, ry: 0.5 }, { x: 0.8, y: 0.6, rx: 0.18, ry: 0.3, weight: 0.7, ring: 0.5 }] }}
            glyphs="·+▪" density={0.6} cell={16} drift={0.5} pointer={false}
          >
            <Title>Custom</Title>
          </HeroGrid>
        `,
      },
    ],
  },
  "bento-grid": {
    examples: [
      {
        title: "Cells with shared hairlines",
        fill: true,
        render: () => (
          <BentoGrid>
            <BentoTile span={8} rows={2} label="A full turn" meta="Live" metaTone="accent" field title="Short, spoken, no preamble." description="A glyph field on the stage, a serif statement and one muted line." />
            <BentoTile span={4} label="Architecture" title="Modular by default." description="Parts you can swap one at a time." visual={<ModularDesignVector />} />
            <BentoTile span={4} label="Speed" title="Built on tokens." description="No runtime, only CSS custom properties." visual={<FastPerformanceVector />} />
            <BentoTile span={6} label="Install">
              <Command command="pnpm add @hugocxl/components" />
            </BentoTile>
            <BentoTile span={6} label="Status" meta="Stable" metaTone="success" title="101 components." description="Each written as a recipe first." />
          </BentoGrid>
        ),
        react: code`
          <BentoGrid>
            <BentoTile span={8} rows={2} label="A full turn" meta="Live" metaTone="accent" field title="Short, spoken, no preamble." />
            <BentoTile span={4} label="Architecture" title="Modular by default." visual={<ModularDesignVector />} />
            <BentoTile span={4} label="Speed" title="Built on tokens." visual={<FastPerformanceVector />} />
            <BentoTile span={6} label="Install"><Command command="pnpm add @hugocxl/components" /></BentoTile>
            <BentoTile span={6} label="Status" meta="Stable" metaTone="success" title="101 components." />
          </BentoGrid>
        `,
      },
    ],
  },
  "docs-shell": {
    examples: [
      {
        title: "Tick-marked sidebar shell",
        fill: true,
        render: () => (
          <DocsShell
            sidebar={[
              {
                title: "Start",
                items: [
                  { label: "Getting started", href: "#/docs-shell", active: true },
                  { label: "Tokens", href: "#/theme" },
                ],
              },
            ]}
          >
            <Text variant="heading">Getting started</Text>
            <Text tone="muted">Fine horizontal ticks highlight the active page calmly.</Text>
          </DocsShell>
        ),
        react: code`
          <DocsShell sidebar={[{ title: "Start", items: [{ label: "Getting started", href: "#/", active: true }] }]}>
            <Title>Getting started</Title>
          </DocsShell>
        `,
      },
    ],
  },
  accordion: {
    examples: [
      {
        title: "FAQ stack",
        fill: true,
        render: () => (
          <Accordion
            items={[
              { question: "Is @hugocxl/components free to use?", answer: "Yes. Every library in the stack is MIT licensed.", open: true },
              { question: "Does it require a CSS framework?", answer: "No. Import @hugocxl/components/styles.css or pair it with Tailwind v4." },
            ]}
          />
        ),
        react: code`
          <Accordion items={[
            { question: "Is it free to use?", answer: "Yes, MIT licensed.", open: true },
            { question: "Does it require Tailwind?", answer: "No, plain CSS tokens work out of the box." },
          ]} />
        `,
      },
    ],
  },
  subnav: {
    examples: [
      {
        title: "A library's own pages",
        fill: true,
        render: () => (
          <div className="site-demo-bar">
            <Subnav name="Components" href="#/" links={[{ label: "Overview", href: "#/" }, { label: "Docs", href: "#/subnav", current: true }, { label: "Changelog", href: "#/" }]} />
          </div>
        ),
        react: code`
          <Subnav
            name="Components"
            links={[
              { label: "Overview", href: "/" },
              { label: "Docs", href: "/docs", current: true },
              { label: "Changelog", href: "/changelog" },
            ]}
          />
        `,
      },
    ],
  },
  "section-head": {
    examples: [
      {
        title: "Mono index, serif title and lead",
        fill: true,
        render: () => (
          <SectionHead
            index="01 · Approach"
            title="Components you own."
            description={<>Each component is written down first, then <strong>built for the web and for SwiftUI</strong> from the same recipe.</>}
          />
        ),
        react: code`
          <SectionHead
            index="01 · Approach"
            title="Components you own."
            description={<>Each component is written down first, then <strong>built for the web and for SwiftUI</strong> from the same recipe.</>}
          />
        `,
      },
    ],
  },
  stats: {
    examples: [
      {
        title: "Figures at a glance",
        fill: true,
        render: () => (
          <Stats
            items={[
              { value: "99.98%", label: "Uptime over the last 90 days", trend: { tone: "success", label: "Up 0.02 points" } },
              { value: "142 ms", label: "Median response time" },
              { value: "3", label: "Regions serving traffic" },
            ]}
          />
        ),
        react: code`
          <Stats items={[
            { value: "99.98%", label: "Uptime over the last 90 days", trend: { tone: "success", label: "Up 0.02 points" } },
            { value: "142 ms", label: "Median response time" },
            { value: "3", label: "Regions serving traffic" },
          ]} />
        `,
      },
    ],
  },
  "link-list": {
    examples: [
      {
        title: "Numbered rows with tags",
        fill: true,
        render: () => (
          <LinkList
            prefix="3"
            items={[
              { title: "Inputs", description: "Fields, choices, search and codes.", href: "#/text-field", tag: "Stable", tone: "ink" },
              { title: "Navigation", description: "Tabs, menus, pages and the command menu.", href: "#/tabs", tag: "Stable" },
              { title: "Charts", description: "Line, area, bar, pie, radar and radial.", href: "#/line-chart", tag: "New", tone: "accent" },
            ]}
          />
        ),
        react: code`
          <LinkList prefix="3" items={[
            { title: "Inputs", description: "Fields, choices, search and codes.", href: "/inputs", tag: "Stable", tone: "ink" },
            { title: "Navigation", description: "Tabs, menus, pages and the command menu.", href: "/navigation", tag: "Stable" },
            { title: "Charts", description: "Line, area, bar, pie, radar and radial.", href: "/charts", tag: "New", tone: "accent" },
          ]} />
        `,
      },
      {
        title: "Compact",
        fill: true,
        render: () => <LinkList size="compact" items={[{ title: "Read the docs", description: "Install and first steps", href: "#/" }, { title: "Browse icons", description: "2,462 in three styles", href: "../icons/" }]} />,
        react: code`<LinkList size="compact" items={[{ title: "Read the docs", description: "Install and first steps", href: "/docs" }]} />`,
      },
    ],
  },
  closer: {
    examples: [
      {
        title: "The last line, a quote and a credit",
        fill: true,
        render: () => <Closer title="Give it a try" quote="“Short, spoken, no preamble.”" credit={<>Built by <a href="#/closer">@fieldwork</a></>} />,
        react: code`
          <Closer
            title="Give it a try"
            quote="“Short, spoken, no preamble.”"
            credit={<>Built by <a href="https://github.com/…">@fieldwork</a></>}
          />
        `,
      },
      {
        title: "With next steps",
        fill: true,
        render: () => (
          <Closer
            title="Start building"
            description="Install the package and import the styles once."
            links={[
              { title: "Install", description: "One package, one stylesheet", href: "#install" },
              { title: "Browse components", description: "Live, with code", href: "#catalog" },
            ]}
          />
        ),
        react: code`
          <Closer
            title="Start building"
            description="Install the package and import the styles once."
            links={[
              { title: "Install", description: "One package, one stylesheet", href: "/install" },
              { title: "Browse components", description: "Live, with code", href: "/components" },
            ]}
          />
        `,
      },
    ],
  },
  breadcrumb: {
    examples: [
      {
        title: "Three levels deep",
        render: () => <Breadcrumb items={[{ label: "Projects", href: "#/" }, { label: "Fieldwork", href: "#/" }, { label: "Settings" }]} />,
        react: code`<Breadcrumb items={[{ label: "Projects", href: "/projects" }, { label: "Fieldwork", href: "/projects/fieldwork" }, { label: "Settings" }]} />`,
      },
    ],
  },
  pagination: {
    examples: [
      {
        title: "Around the current page",
        render: () => <Controlled initial={4}>{(page, setPage) => <Pagination page={page} pages={12} onPageChange={setPage} />}</Controlled>,
        react: code`
          const [page, setPage] = useState(4);
          <Pagination page={page} pages={12} onPageChange={setPage} />
        `,
      },
    ],
  },
  tabs: {
    examples: [
      {
        title: "Views of one thing",
        fill: true,
        render: () => (
          <Tabs
            label="Component"
            items={[
              { value: "preview", label: "Preview", content: <p>The component, live.</p> },
              { value: "code", label: "Code", content: <CodeBlock code={`<Button>Save</Button>`} /> },
              { value: "props", label: "Props", content: <SpecList items={[{ label: "variant", value: "primary" }, { label: "disabled", value: "false" }]} /> },
            ]}
          />
        ),
        react: code`
          <Tabs label="Component" items={[
            { value: "preview", label: "Preview", content: <Preview /> },
            { value: "code", label: "Code", content: <CodeBlock code={source} /> },
            { value: "props", label: "Props", content: <SpecList items={props} /> },
          ]} />
        `,
      },
    ],
  },
  menu: {
    examples: [
      {
        title: "From words or an icon",
        render: () => (
          <Inline>
            <Menu
              label="Sort"
              items={[
                { label: "Newest first", onSelect: () => {} },
                { label: "Oldest first", onSelect: () => {} },
                { label: "Name", onSelect: () => {} },
              ]}
            />
            <Menu
              ariaLabel="More"
              icon={<EllipsisIcon />}
              items={[
                { label: "Rename", icon: <PencilIcon />, shortcut: "R", onSelect: () => {} },
                { label: "Duplicate", icon: <CopyIcon />, shortcut: "⌘D", onSelect: () => {} },
                "separator",
                { label: "Delete", icon: <TrashIcon />, destructive: true, onSelect: () => {} },
              ]}
            />
          </Inline>
        ),
        react: code`
          <Menu ariaLabel="More" icon={<EllipsisIcon />} items={[
            { label: "Rename", icon: <PencilIcon />, shortcut: "R", onSelect: rename },
            { label: "Duplicate", icon: <CopyIcon />, shortcut: "⌘D", onSelect: duplicate },
            "separator",
            { label: "Delete", icon: <TrashIcon />, destructive: true, onSelect: remove },
          ]} />
        `,
      },
    ],
    swift: code`
      DSMenu("More", trigger: .icon(StrokeIcon.ellipsis)) {
          Button("Rename") { rename() }
          Button("Duplicate") { duplicate() }
      }
    `,
  },
  "command-menu": {
    examples: [
      {
        title: "Press the button or ⌘K",
        render: () => <CommandMenuDemo />,
        react: code`
          const [open, setOpen] = useState(false);
          <CommandMenu open={open} onClose={() => setOpen(false)} items={[
            { id: "new", label: "New project", group: "Create", icon: <PlusIcon />, hint: "⌘N", onSelect: create },
            { id: "theme", label: "Switch theme", group: "Settings", icon: <MoonIcon />, onSelect: toggleTheme },
          ]} />
        `,
      },
    ],
  },
  "search-field": {
    examples: [
      {
        title: "With a shortcut hint",
        render: () => <SearchField label="Search components" shortcut="/" />,
        react: code`<SearchField label="Search components" shortcut="/" onValueChange={setQuery} />`,
      },
    ],
    swift: code`
      DSSearchField("Search media", text: $query)
    `,
  },
  "otp-field": {
    examples: [
      {
        title: "Six digits",
        render: () => <OtpField label="Verification code" help="We sent it to ana@example.com." />,
        react: code`<OtpField label="Verification code" help="We sent it to ana@example.com." onComplete={verify} />`,
      },
    ],
  },
  badge: {
    examples: [
      {
        title: "Labels, status and filters",
        render: () => (
          <Inline>
            <Badge>TypeScript</Badge>
            <Badge tone="success">Live</Badge>
            <Badge tone="warning">Degraded</Badge>
            <Badge icon={<FolderIcon />}>12 files</Badge>
            <Controlled initial={true}>{(shown, setShown) => (shown ? <Badge onRemove={() => setShown(false)}>Design</Badge> : <Button variant="ghost" onClick={() => setShown(true)}>Add the filter back</Button>)}</Controlled>
          </Inline>
        ),
        react: code`
          <Badge>TypeScript</Badge>
          <Badge tone="success">Live</Badge>
          <Badge icon={<FolderIcon />}>12 files</Badge>
          <Badge onRemove={removeFilter}>Design</Badge>
        `,
      },
    ],
  },
  kbd: {
    examples: [
      {
        title: "Keys and shortcuts",
        render: () => (
          <Inline>
            <Kbd keys="Esc" />
            <Kbd keys={["⌘", "K"]} />
            <Kbd keys={["⇧", "⌘", "P"]} />
          </Inline>
        ),
        react: code`
          <Kbd keys="Esc" />
          <Kbd keys={["⌘", "K"]} />
        `,
      },
    ],
  },
  avatar: {
    examples: [
      {
        title: "Initials, sizes and a group",
        render: () => (
          <Inline>
            <Avatar name="Ana Lima" size="small" />
            <Avatar name="Li Wei" status="success" />
            <Avatar name="Sam Okafor" size="large" />
            <AvatarGroup people={[{ name: "Ana Lima" }, { name: "Li Wei" }, { name: "Sam Okafor" }, { name: "Mara Jensen" }, { name: "Tomás Ruiz" }, { name: "Yuki Sato" }]} max={4} />
          </Inline>
        ),
        react: code`
          <Avatar name="Li Wei" status="success" />
          <Avatar name="Sam Okafor" src="/people/sam.jpg" size="large" />
          <AvatarGroup people={team} max={4} />
        `,
      },
    ],
  },
  card: {
    examples: [
      {
        title: "Surface and outline",
        fill: true,
        render: () => (
          <Columns min="16rem">
            <Card label="integration.ts" meta="Beta" title="GitHub" description="Write a note for every merged pull request." href="#/card" media={<HandoffVector />} />
            <Card variant="outline" label="Plan" meta="Monthly" title="Team" description="Unlimited notes for up to ten people." footer={<Button variant="secondary">Choose Team</Button>} />
          </Columns>
        ),
        react: code`
          <Card label="integration.ts" meta="Beta" title="GitHub" description="Write a note for every merged pull request." href="/integrations/github" media={<HandoffVector />} />
          <Card variant="outline" label="Plan" title="Team" description="Unlimited notes for up to ten people." footer={<Button variant="secondary">Choose Team</Button>} />
        `,
      },
    ],
  },
  "spec-list": {
    examples: [
      {
        title: "Facts people check",
        fill: true,
        render: () => <SpecList items={[{ label: "Format", value: "QuickTime · HEVC" }, { label: "Duration", value: "00:02:41" }, { label: "Size", value: "412 MB" }]} />,
        react: code`<SpecList items={[{ label: "Format", value: "QuickTime · HEVC" }, { label: "Duration", value: "00:02:41" }]} />`,
      },
    ],
    swift: code`
      DSSpecList([
          .init("Format", value: "QuickTime · HEVC"),
          .init("Duration", value: "00:02:41"),
      ])
    `,
  },
  timeline: {
    examples: [
      {
        title: "Activity, newest first",
        fill: true,
        render: () => (
          <Timeline
            items={[
              { date: "Today, 09:12", title: "Deployed to production", description: "Version 2.4.0 is live in every region.", tone: "success" },
              { date: "Yesterday", title: "Latency rose in Frankfurt", description: "Back to normal after 14 minutes.", tone: "warning" },
              { date: "28 Nov", title: "Project created", description: "By Ana Lima." },
            ]}
          />
        ),
        react: code`
          <Timeline items={[
            { date: "Today, 09:12", title: "Deployed to production", description: "Version 2.4.0 is live.", tone: "success" },
            { date: "28 Nov", title: "Project created", description: "By Ana Lima." },
          ]} />
        `,
      },
    ],
  },
  steps: {
    examples: [
      {
        title: "Across",
        fill: true,
        render: () => <Steps current={1} steps={[{ label: "Account", description: "Name and email" }, { label: "Workspace", description: "Pick a name" }, { label: "Invite", description: "Optional" }]} />,
        react: code`<Steps current={1} steps={[{ label: "Account" }, { label: "Workspace" }, { label: "Invite" }]} />`,
      },
      {
        title: "Down",
        render: () => <Steps orientation="vertical" current={2} steps={[{ label: "Connect a repository" }, { label: "Choose a deploy target" }, { label: "Ship a release" }]} />,
        react: code`<Steps orientation="vertical" current={2} steps={steps} />`,
      },
    ],
  },
  skeleton: {
    examples: [
      {
        title: "In the shape of what loads",
        fill: true,
        render: () => (
          <Inline align="start" nowrap aria-busy="true">
            <Skeleton shape="circle" />
            <Stack gap={2} style={{ flex: 1 }}>
              <Skeleton width="40%" />
              <Skeleton lines={3} />
            </Stack>
          </Inline>
        ),
        react: code`
          <div aria-busy="true">
            <Skeleton shape="circle" />
            <Skeleton width="40%" />
            <Skeleton lines={3} />
          </div>
        `,
      },
    ],
  },
  spinner: {
    examples: [
      {
        title: "Alone and in a button",
        render: () => (
          <Inline>
            <Spinner />
            <Button variant="secondary" disabled>
              <Spinner size="small" label="Saving" />
              Saving
            </Button>
          </Inline>
        ),
        react: code`
          <Spinner />
          <Button variant="secondary" disabled><Spinner size="small" label="Saving" />Saving</Button>
        `,
      },
    ],
  },
  "empty-state": {
    examples: [
      {
        title: "Nothing yet",
        render: () => <EmptyState vector={<EmptyInboxVector />} title="No messages yet" description="When someone writes to the team, it shows up here." action={<Button variant="secondary" icon={<PlusIcon />}>Invite people</Button>} />,
        react: code`
          <EmptyState
            vector={<EmptyInboxVector />}
            title="No messages yet"
            description="When someone writes to the team, it shows up here."
            action={<Button variant="secondary" icon={<PlusIcon />}>Invite people</Button>}
          />
        `,
      },
    ],
    swift: code`
      DSEmptyState("No media yet", message: "Drop video, audio or images here.", vector: Vector.mediaImport) {
          DSButton("Import media", icon: StrokeIcon.plus, variant: .secondary) { importMedia() }
      }
    `,
  },
  tooltip: {
    examples: [
      {
        title: "Names an icon button",
        render: () => (
          <Inline>
            <Tooltip content="Share · ⌘S"><IconButton label="Share" icon={<ShareIcon />} /></Tooltip>
            <Tooltip content="Download" side="bottom"><IconButton label="Download" icon={<DownloadIcon />} /></Tooltip>
          </Inline>
        ),
        react: code`
          <Tooltip content="Share · ⌘S">
            <IconButton label="Share" icon={<ShareIcon />} />
          </Tooltip>
        `,
      },
    ],
  },
  toast: {
    examples: [
      {
        title: "Shown from anywhere",
        render: () => <ToastDemo />,
        react: code`
          // Once, at the root:
          <ToastProvider><App /></ToastProvider>

          // Anywhere below it:
          const toast = useToast();
          toast({ tone: "success", title: "Project archived.", action: <Button variant="ghost">Undo</Button> });
        `,
      },
      {
        title: "On its own",
        fill: true,
        render: () => <Toast tone="success" title="Project archived." description="You can restore it for 30 days." onDismiss={() => {}} />,
        react: code`<Toast tone="success" title="Project archived." description="You can restore it for 30 days." onDismiss={dismiss} />`,
      },
    ],
  },
  sheet: {
    examples: [
      {
        title: "Filters beside the page",
        render: () => <SheetDemo />,
        react: code`
          <Sheet open={open} onClose={close} title="Filters" description="Narrow the list."
            actions={<><Button variant="secondary" onClick={close}>Reset</Button><Button onClick={close}>Show results</Button></>}>
            <RadioGroup label="Status" options={statuses} value={status} onValueChange={setStatus} />
          </Sheet>
        `,
      },
    ],
  },
};
