// Live examples for the later components, and new examples for the options added to existing
// components. main.tsx merges these into examples.tsx's.
import { useState, type ReactNode } from "react";
import {
  ActionBar,
  AlertDialog,
  AppShell,
  AreaChart,
  Avatar,
  Badge,
  Banner,
  BarChart,
  Button,
  ButtonGroup,
  Example,
  GlyphGrid,
  Muted,
  PageSection,
  Prose,
  Showcase,
  Stats,
  Swatch,
  Calendar,
  Card,
  Carousel,
  Checkbox,
  Columns,
  Combobox,
  ContextMenu,
  DatePicker,
  FileDrop,
  HoverCard,
  IconButton,
  ImageViewer,
  Inline,
  LineChart,
  Message,
  MessageList,
  Notice,
  NumberField,
  PageIndicator,
  PieChart,
  Popover,
  Progress,
  RadarChart,
  RadialChart,
  ReorderList,
  SelectionList,
  Sidebar,
  Sparkline,
  SplitView,
  Stack,
  Switch,
  Tabs,
  TextField,
  ToastProvider,
  Toggle,
  ToggleGroup,
  useToast,
  type DateRange,
  type ReorderItem,
} from "@hugocxl/components/react";
import { ArrowRightIcon } from "@hugocxl/icons/react/arrow-right";
import { BoldIcon } from "@hugocxl/icons/react/bold";
import { CopyIcon } from "@hugocxl/icons/react/copy";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { EllipsisIcon } from "@hugocxl/icons/react/ellipsis";
import { FolderIcon } from "@hugocxl/icons/react/folder";
import { HomeIcon } from "@hugocxl/icons/react/home";
import { InboxIcon } from "@hugocxl/icons/react/inbox";
import { ItalicIcon } from "@hugocxl/icons/react/italic";
import { PencilIcon } from "@hugocxl/icons/react/pencil";
import { SearchIcon } from "@hugocxl/icons/react/search";
import { SettingsIcon } from "@hugocxl/icons/react/settings";
import { ShareIcon } from "@hugocxl/icons/react/share";
import { SlidersIcon } from "@hugocxl/icons/react/sliders";
import { AlignCenterIcon } from "@hugocxl/icons/react/align-center";
import { AlignLeftIcon } from "@hugocxl/icons/react/align-left";
import { AlignRightIcon } from "@hugocxl/icons/react/align-right";
import { TrashIcon } from "@hugocxl/icons/react/trash";
import { UnderlineIcon } from "@hugocxl/icons/react/underline";
import { UsersIcon } from "@hugocxl/icons/react/users";
import { ModularDesignVector } from "@hugocxl/vectors/react/modular-design";
import type { RecipeExamples } from "./examples.js";

const code = (strings: TemplateStringsArray) => {
  const lines = strings.raw.join("").replace(/^\n/, "").replace(/\s+$/, "").split("\n");
  const indent = Math.min(...lines.filter((line) => line.trim()).map((line) => line.match(/^ */)![0].length));
  return lines.map((line) => line.slice(indent)).join("\n").replace(/\\`/g, "`").replace(/\\\$/g, "$");
};

function State<T>({ initial, children }: { initial: T; children: (value: T, set: (value: T) => void) => ReactNode }) {
  const [value, setValue] = useState(initial);
  return <>{children(value, setValue)}</>;
}

const visits = [
  { label: "Mon", web: 1240, app: 860 },
  { label: "Tue", web: 1380, app: 920 },
  { label: "Wed", web: 1310, app: 1040 },
  { label: "Thu", web: 1620, app: 1110 },
  { label: "Fri", web: 1740, app: 1260 },
  { label: "Sat", web: 1180, app: 1390 },
  { label: "Sun", web: 990, app: 1320 },
];
const plans = [
  { label: "Free", value: 4820 },
  { label: "Pro", value: 2140 },
  { label: "Team", value: 960 },
  { label: "Enterprise", value: 310 },
];
const countries = [
  { value: "es", label: "Spain", description: "Europe" },
  { value: "pt", label: "Portugal", description: "Europe" },
  { value: "fr", label: "France", description: "Europe" },
  { value: "jp", label: "Japan", description: "Asia" },
  { value: "kr", label: "South Korea", description: "Asia" },
  { value: "br", label: "Brazil", description: "South America" },
  { value: "mx", label: "Mexico", description: "North America" },
  { value: "ca", label: "Canada", description: "North America" },
  { value: "au", label: "Australia", description: "Oceania" },
];
const sections = [
  {
    items: [
      { label: "Home", href: "#", icon: <HomeIcon />, current: true },
      { label: "Inbox", href: "#", icon: <InboxIcon />, badge: 12 },
      { label: "Projects", icon: <FolderIcon />, items: [{ label: "Website", href: "#" }, { label: "Components", href: "#" }] },
    ],
  },
  { title: "Workspace", items: [{ label: "Members", href: "#", icon: <UsersIcon /> }, { label: "Settings", href: "#", icon: <SettingsIcon /> }] },
];

function AlertDialogDemo() {
  const [open, setOpen] = useState(false);
  const [busy, setBusy] = useState(false);
  return (
    <>
      <Button variant="destructive" icon={<TrashIcon />} onClick={() => setOpen(true)}>
        Delete project
      </Button>
      <AlertDialog
        open={open}
        destructive
        busy={busy}
        icon={<TrashIcon />}
        title="Delete “Website”?"
        description="Its 48 files and 3 deploys go too. This cannot be undone."
        confirmLabel="Delete project"
        onCancel={() => setOpen(false)}
        onConfirm={() => {
          setBusy(true);
          setTimeout(() => (setBusy(false), setOpen(false)), 1200);
        }}
      />
    </>
  );
}

function PromiseToastDemo() {
  const toast = useToast();
  return (
    <ButtonGroup>
      <Button variant="secondary" onClick={() => toast.promise(new Promise((resolve) => setTimeout(resolve, 1600)), { loading: "Publishing…", success: "Published to production", error: "Could not publish" })}>
        Publish
      </Button>
      <Button variant="ghost" onClick={() => toast.dismiss()}>
        Clear all
      </Button>
    </ButtonGroup>
  );
}

function ImageViewerDemo() {
  const [index, setIndex] = useState<number | null>(null);
  const images = [
    { src: "swift/button-dark.png", alt: "Buttons in SwiftUI, Night theme", caption: "Button, SwiftUI" },
    { src: "swift/notice-dark.png", alt: "Notices in SwiftUI, Night theme", caption: "Notice, SwiftUI" },
    { src: "swift/slider-dark.png", alt: "A slider in SwiftUI, Night theme", caption: "Slider, SwiftUI" },
  ];
  return (
    <>
      <Inline>
        {images.map((image, i) => (
          <button key={image.src} type="button" className="site-thumb" onClick={() => setIndex(i)} aria-label={`Open ${image.caption}`}>
            <img src={image.src} alt="" />
          </button>
        ))}
      </Inline>
      <ImageViewer images={images} index={index} onIndexChange={setIndex} />
    </>
  );
}

function ReorderDemo() {
  const [items, setItems] = useState<ReorderItem[]>([
    { id: "a", label: "Write the recipe", description: "Purpose, anatomy, options" },
    { id: "b", label: "Build it in React" },
    { id: "c", label: "Add live examples" },
    { id: "d", label: "Run the checks" },
  ]);
  return <ReorderList label="Release steps" items={items} onReorder={setItems} />;
}

function SelectionDemo() {
  const [value, setValue] = useState<string[]>(["b"]);
  const files = [
    { id: "a", label: "brand.pdf", meta: "2.4 MB" },
    { id: "b", label: "tokens.json", meta: "18 KB" },
    { id: "c", label: "icons.zip", meta: "6.1 MB" },
    { id: "d", label: "readme.md", meta: "4 KB" },
  ];
  return (
    <div style={{ width: "100%" }}>
      <SelectionList label="Files" items={files} value={value} onValueChange={setValue} />
      <ActionBar count={value.length} noun={["file", "files"]} onClear={() => setValue([])}>
        <Button variant="ghost" icon={<DownloadIcon />}>
          Download
        </Button>
        <Button variant="destructive" icon={<TrashIcon />}>
          Delete
        </Button>
      </ActionBar>
    </div>
  );
}

const slide = (title: string, text: string) => (
  <Card title={title} description={text} media={<ModularDesignVector />} />
);

export const moreExamples: Record<string, RecipeExamples> = {
  button: {
    examples: [
      {
        title: "Eight emphases",
        render: () => (
          <Inline>
            <Button>Primary</Button>
            <Button variant="secondary">Secondary</Button>
            <Button variant="outline">Outline</Button>
            <Button variant="tinted">Tinted</Button>
            <Button variant="ghost">Ghost</Button>
            <Button variant="plain">Plain</Button>
            <Button variant="destructive">Delete</Button>
            <Button variant="link">Link</Button>
          </Inline>
        ),
        react: code`
          <Button>Primary</Button>
          <Button variant="outline">Outline</Button>
          <Button variant="tinted">Tinted</Button>
          <Button variant="destructive">Delete</Button>
        `,
      },
      {
        title: "Sizes, an end icon and loading",
        render: () => (
          <Inline>
            <Button size="xs" variant="secondary">Extra small</Button>
            <Button size="sm" variant="secondary">Small</Button>
            <Button variant="secondary">Medium</Button>
            <Button size="lg" variant="secondary" iconEnd={<ArrowRightIcon />}>Large</Button>
            <Button size="xl" loading>Saving</Button>
          </Inline>
        ),
        react: code`
          <Button size="sm" variant="secondary">Small</Button>
          <Button size="lg" iconEnd={<ArrowRightIcon />}>Large</Button>
          <Button size="xl" loading>Saving</Button>
        `,
      },
      {
        title: "Attached group",
        render: () => (
          <ButtonGroup attached aria-label="History">
            <Button variant="outline" size="sm">Day</Button>
            <Button variant="outline" size="sm">Week</Button>
            <Button variant="outline" size="sm">Month</Button>
          </ButtonGroup>
        ),
        react: code`
          <ButtonGroup attached aria-label="History">
            <Button variant="outline" size="sm">Day</Button>
            <Button variant="outline" size="sm">Week</Button>
          </ButtonGroup>
        `,
      },
    ],
  },
  "icon-button": {
    examples: [
      {
        title: "Variants and sizes",
        render: () => (
          <Inline>
            <IconButton size="xs" label="Edit" icon={<PencilIcon />} />
            <IconButton size="sm" variant="secondary" label="Copy" icon={<CopyIcon />} />
            <IconButton label="Share" icon={<ShareIcon />} />
            <IconButton size="lg" variant="primary" label="Download" icon={<DownloadIcon />} />
          </Inline>
        ),
        react: code`
          <IconButton size="sm" variant="secondary" label="Copy" icon={<CopyIcon />} />
          <IconButton size="lg" variant="primary" label="Download" icon={<DownloadIcon />} />
        `,
      },
    ],
  },
  toggle: {
    examples: [
      {
        title: "Icon and words",
        render: () => (
          <Inline>
            <Toggle label="Bold" icon={<BoldIcon />} defaultPressed />
            <Toggle label="Italic" icon={<ItalicIcon />} />
            <Toggle variant="outline" icon={<SlidersIcon />}>
              Filters
            </Toggle>
          </Inline>
        ),
        react: code`
          <Toggle label="Bold" icon={<BoldIcon />} defaultPressed />
          <Toggle variant="outline" icon={<SlidersIcon />}>Filters</Toggle>
        `,
      },
    ],
  },
  "toggle-group": {
    examples: [
      {
        title: "Formatting and alignment",
        render: () => (
          <Inline>
            <ToggleGroup
              label="Formatting"
              defaultValue={["bold"]}
              items={[
                { value: "bold", label: "Bold", icon: <BoldIcon /> },
                { value: "italic", label: "Italic", icon: <ItalicIcon /> },
                { value: "underline", label: "Underline", icon: <UnderlineIcon /> },
              ]}
            />
            <ToggleGroup
              label="Alignment"
              type="single"
              defaultValue={["start"]}
              items={[
                { value: "start", label: "Align start", icon: <AlignLeftIcon /> },
                { value: "center", label: "Align center", icon: <AlignCenterIcon /> },
                { value: "end", label: "Align end", icon: <AlignRightIcon /> },
              ]}
            />
          </Inline>
        ),
        react: code`
          <ToggleGroup label="Alignment" type="single" defaultValue={["start"]} items={[
            { value: "start", label: "Align start", icon: <AlignLeftIcon /> },
            { value: "center", label: "Align center", icon: <AlignCenterIcon /> },
          ]} />
        `,
      },
    ],
  },
  "text-field": {
    examples: [
      {
        title: "Sizes, affixes and the underline variant",
        fill: true,
        render: () => (
          <Columns>
            <TextField label="Search" size="sm" leading={<SearchIcon />} placeholder="Components" />
            <TextField label="Website" leading="https://" placeholder="hugocxl.dev" />
            <TextField label="Width" size="lg" trailing="px" defaultValue="1200" />
            <TextField label="Name" variant="underline" placeholder="Ana Lima" />
          </Columns>
        ),
        react: code`
          <TextField label="Search" size="sm" leading={<SearchIcon />} />
          <TextField label="Website" leading="https://" />
          <TextField label="Width" size="lg" trailing="px" />
          <TextField label="Name" variant="underline" />
        `,
      },
    ],
  },
  checkbox: {
    examples: [
      {
        title: "Indeterminate",
        render: () => (
          <State initial={[true, false]}>
            {(on, set) => (
              <div>
                <Checkbox label="All notifications" checked={on.every(Boolean)} indeterminate={on.some(Boolean) && !on.every(Boolean)} onCheckedChange={(v) => set([v, v])} />
                <div style={{ paddingLeft: "1.75rem" }}>
                  <Checkbox label="Mentions" checked={on[0]} onCheckedChange={(v) => set([v, on[1]])} />
                  <Checkbox label="Releases" checked={on[1]} onCheckedChange={(v) => set([on[0], v])} />
                </div>
              </div>
            )}
          </State>
        ),
        react: code`
          <Checkbox label="All notifications" checked={all} indeterminate={some && !all} />
        `,
      },
    ],
  },
  switch: {
    examples: [
      {
        title: "Sizes",
        render: () => (
          <Inline>
            <Switch label="Small" size="sm" defaultChecked />
            <Switch label="Medium" defaultChecked />
          </Inline>
        ),
        react: code`<Switch label="Small" size="sm" />`,
      },
    ],
  },
  "number-field": {
    examples: [
      {
        title: "Steps, limits and a unit",
        fill: true,
        render: () => (
          <Columns>
            <NumberField label="Seats" defaultValue={3} min={1} max={50} help="Up to 50 on Team." />
            <NumberField label="Line height" defaultValue={1.5} step={0.05} min={1} max={2} />
            <NumberField label="Gutter" size="sm" defaultValue={32} step={4} min={0} unit="px" />
          </Columns>
        ),
        react: code`
          <NumberField label="Seats" defaultValue={3} min={1} max={50} />
          <NumberField label="Gutter" size="sm" step={4} unit="px" />
        `,
      },
    ],
  },
  "file-drop": {
    examples: [
      {
        title: "Drop or browse",
        fill: true,
        render: () => <FileDrop label="Attachments" help="PDF or PNG, up to 10 MB each." accept=".pdf,image/png" multiple />,
        react: code`<FileDrop label="Attachments" help="PDF or PNG, up to 10 MB each." accept=".pdf,image/png" multiple />`,
      },
    ],
  },
  combobox: {
    examples: [
      {
        title: "Type to filter",
        fill: true,
        render: () => (
          <Columns>
            <Combobox label="Country" options={countries} defaultValue="es" />
            <Combobox label="Ship to" options={countries} placeholder="Search countries" help="We ship to 9 countries." />
          </Columns>
        ),
        react: code`
          <Combobox label="Country" options={countries} defaultValue="es" />
        `,
      },
    ],
  },
  calendar: {
    examples: [
      {
        title: "One day and a range",
        render: () => (
          <Inline style={{ alignItems: "flex-start" }}>
            <Calendar defaultValue={new Date()} />
            <Calendar mode="range" defaultValue={{ start: new Date(), end: new Date(Date.now() + 4 * 864e5) } as DateRange} isDisabled={(d) => d.getDay() === 0} />
          </Inline>
        ),
        react: code`
          <Calendar value={day} onValueChange={setDay} />
          <Calendar mode="range" isDisabled={(d) => d.getDay() === 0} />
        `,
      },
    ],
  },
  "date-picker": {
    examples: [
      {
        title: "In a form",
        fill: true,
        render: () => (
          <Columns>
            <DatePicker label="Due date" />
            <DatePicker label="Stay" mode="range" placeholder="Check-in – check-out" min={new Date()} />
          </Columns>
        ),
        react: code`
          <DatePicker label="Due date" value={due} onValueChange={setDue} />
          <DatePicker label="Stay" mode="range" min={new Date()} />
        `,
      },
    ],
  },
  tabs: {
    examples: [
      {
        title: "Box and vertical",
        fill: true,
        render: () => (
          <Stack>
            <Tabs
              label="Billing period"
              variant="box"
              items={[
                { value: "m", label: "Monthly", content: <p className="dsc-muted">Billed every month. Cancel any time.</p> },
                { value: "y", label: "Yearly", content: <p className="dsc-muted">Two months free, billed once a year.</p> },
              ]}
            />
            <Tabs
              label="Settings"
              orientation="vertical"
              items={[
                { value: "a", label: "Account", content: <p className="dsc-muted">Name, email and password.</p> },
                { value: "b", label: "Billing", content: <p className="dsc-muted">Plan, invoices and payment.</p> },
                { value: "c", label: "Members", content: <p className="dsc-muted">Invite and remove people.</p> },
              ]}
            />
          </Stack>
        ),
        react: code`
          <Tabs label="Billing period" variant="box" items={items} />
          <Tabs label="Settings" orientation="vertical" items={items} />
        `,
      },
    ],
  },
  badge: {
    examples: [
      {
        title: "Variants and sizes",
        render: () => (
          <Inline>
            <Badge variant="secondary">Draft</Badge>
            <Badge variant="solid">12</Badge>
            <Badge variant="plain" tone="success">Live</Badge>
            <Badge size="sm">Beta</Badge>
          </Inline>
        ),
        react: code`
          <Badge variant="secondary">Draft</Badge>
          <Badge variant="solid">12</Badge>
          <Badge size="sm">Beta</Badge>
        `,
      },
    ],
  },
  avatar: {
    examples: [
      {
        title: "Five sizes",
        render: () => (
          <Inline>
            {(["xs", "sm", "md", "lg", "xl"] as const).map((size) => (
              <Avatar key={size} name="Ana Lima" size={size} />
            ))}
          </Inline>
        ),
        react: code`<Avatar name="Ana Lima" size="xl" />`,
      },
    ],
  },
  card: {
    examples: [
      {
        title: "Media, an action and the raised variant",
        render: () => (
          <Columns min="16rem">
            <Card variant="raised" media={<ModularDesignVector />} title="Recipes first" description="Every component starts as a written recipe." action={<IconButton variant="ghost" size="sm" label="More" icon={<EllipsisIcon />} />} />
            <Card size="sm" variant="outline" label="tokens.json" meta="18 KB" title="Design tokens" description="Every value the system uses." />
          </Columns>
        ),
        react: code`
          <Card variant="raised" media={<ModularDesignVector />} title="Recipes first"
            action={<IconButton variant="ghost" size="sm" label="More" icon={<EllipsisIcon />} />} />
          <Card size="sm" variant="outline" title="Design tokens" />
        `,
      },
    ],
  },
  notice: {
    examples: [
      {
        title: "Filled and outline",
        fill: true,
        render: () => (
          <Stack>
            <Notice tone="info" title="A new version is ready">Reload to get the 0.2 components.</Notice>
            <Notice tone="warning" variant="outline" title="Your trial ends in 3 days" />
          </Stack>
        ),
        react: code`
          <Notice tone="info" title="A new version is ready">Reload to get it.</Notice>
          <Notice tone="warning" variant="outline" title="Your trial ends in 3 days" />
        `,
      },
    ],
  },
  progress: {
    examples: [
      {
        title: "Sizes",
        fill: true,
        render: () => (
          <Stack>
            <Progress size="sm" label="Uploading" value={0.3} />
            <Progress label="Syncing" value={0.62} />
            <Progress size="lg" label="Storage" value={0.84} />
          </Stack>
        ),
        react: code`<Progress size="lg" label="Storage" value={0.84} />`,
      },
    ],
  },
  toast: {
    examples: [
      {
        title: "Loading, then the result",
        render: () => (
          <ToastProvider>
            <PromiseToastDemo />
          </ToastProvider>
        ),
        react: code`
          const toast = useToast();
          toast.promise(publish(), { loading: "Publishing…", success: "Published", error: "Could not publish" });
        `,
      },
    ],
  },
  "alert-dialog": {
    examples: [{ title: "Confirm a deletion", render: () => <AlertDialogDemo />, react: code`
      <AlertDialog open={open} destructive title="Delete “Website”?"
        description="Its 48 files and 3 deploys go too. This cannot be undone."
        confirmLabel="Delete project" onCancel={close} onConfirm={remove} />
    ` }],
  },
  banner: {
    examples: [
      {
        title: "Product-wide news",
        fill: true,
        render: () => (
          <Stack>
            <Banner action={<a href="#/changelog">See what changed</a>} onDismiss={() => {}}>
              Components 0.2 is out, with charts and pickers.
            </Banner>
            <Banner tone="warning">Deploys are delayed while we fix a build queue.</Banner>
          </Stack>
        ),
        react: code`
          <Banner action={<a href="/changelog">See what changed</a>} onDismiss={hide}>
            Components 0.2 is out, with charts and pickers.
          </Banner>
        `,
      },
    ],
  },
  popover: {
    examples: [
      {
        title: "Filters on a button",
        render: () => (
          <Popover label="Filters" trigger={<Button variant="outline" icon={<SlidersIcon />}>Filters</Button>}>
            <Switch label="Only mine" />
            <Switch label="Show archived" defaultChecked />
            <Button size="sm" variant="secondary">Reset</Button>
          </Popover>
        ),
        react: code`
          <Popover label="Filters" trigger={<Button variant="outline">Filters</Button>}>
            <Switch label="Only mine" />
          </Popover>
        `,
      },
    ],
  },
  "hover-card": {
    examples: [
      {
        title: "A person behind a name",
        render: () => (
          <p>
            Reviewed by{" "}
            <HoverCard
              content={
                <Inline nowrap align="start" gap={3}>
                  <Avatar name="Ana Lima" size="lg" />
                  <span>
                    <strong>Ana Lima</strong>
                    <br />
                    <span className="dsc-muted">Design systems. Joined March 2024.</span>
                  </span>
                </Inline>
              }
            >
              <a href="#/hover-card">@ana</a>
            </HoverCard>
            .
          </p>
        ),
        react: code`
          <HoverCard content={<Profile person={ana} />}>
            <a href="/ana">@ana</a>
          </HoverCard>
        `,
      },
    ],
  },
  "context-menu": {
    examples: [
      {
        title: "Right click the area",
        fill: true,
        render: () => (
          <ContextMenu
            label="File actions for brand.pdf"
            items={[
              { label: "Open", icon: <FolderIcon />, shortcut: "↵", onSelect: () => {} },
              { label: "Copy link", icon: <CopyIcon />, shortcut: "⌘C", onSelect: () => {} },
              { label: "Download", icon: <DownloadIcon />, onSelect: () => {} },
              { type: "separator" },
              { label: "Delete", icon: <TrashIcon />, destructive: true, onSelect: () => {} },
            ]}
          >
            <div className="site-drop-zone">Right click, long press or press Shift+F10 here</div>
          </ContextMenu>
        ),
        react: code`
          <ContextMenu label="File actions" items={[
            { label: "Open", icon: <FolderIcon />, onSelect: open },
            { type: "separator" },
            { label: "Delete", icon: <TrashIcon />, destructive: true, onSelect: remove },
          ]}>
            <FileRow />
          </ContextMenu>
        `,
      },
    ],
  },
  sidebar: {
    examples: [
      {
        title: "Sections, counts and a nested group",
        render: () => (
          <div className="site-sidebar-frame">
            <Sidebar label="Main" sections={sections} header={<strong>Acme</strong>} footer={<Inline gap={2} nowrap><Avatar name="Ana Lima" size="sm" /> Ana Lima</Inline>} />
          </div>
        ),
        react: code`
          <Sidebar label="Main" header={<Workspace />} footer={<Account />} sections={[
            { items: [{ label: "Home", href: "/", icon: <HomeIcon />, current: true },
                      { label: "Inbox", href: "/inbox", icon: <InboxIcon />, badge: 12 }] },
          ]} />
        `,
      },
    ],
  },
  "page-indicator": {
    examples: [
      {
        title: "Static and interactive",
        render: () => (
          <State initial={1}>
            {(page, setPage) => (
              <Inline>
                <PageIndicator count={4} value={page} />
                <PageIndicator count={4} value={page} onValueChange={setPage} label="Onboarding" />
              </Inline>
            )}
          </State>
        ),
        react: code`<PageIndicator count={4} value={page} onValueChange={setPage} />`,
      },
    ],
  },
  carousel: {
    examples: [
      {
        title: "Two per view",
        fill: true,
        render: () => (
          <Carousel label="Features" perView={2}>
            {slide("Recipes", "Each component starts as a written recipe.")}
            {slide("Tokens", "Every value is a design-system token.")}
            {slide("Accessible", "Keyboard, screen readers and reduced motion.")}
            {slide("Two platforms", "React and SwiftUI from the same recipe.")}
          </Carousel>
        ),
        react: code`
          <Carousel label="Features" perView={2}>
            <Card title="Recipes" />
            <Card title="Tokens" />
          </Carousel>
        `,
      },
    ],
  },
  message: {
    examples: [
      {
        title: "A conversation",
        fill: true,
        render: () => (
          <MessageList label="Conversation with Ana">
            <Message author="Ana Lima" avatar={<Avatar name="Ana Lima" size="sm" />}>Did the charts ship?</Message>
            <Message avatar={<Avatar name="Ana Lima" size="sm" />}>The bar chart looked great in review.</Message>
            <Message direction="out" meta="Read 10:42">Yes, with line, area, pie, radar and radial too.</Message>
          </MessageList>
        ),
        react: code`
          <MessageList label="Conversation with Ana">
            <Message author="Ana Lima" avatar={<Avatar name="Ana Lima" size="sm" />}>Did the charts ship?</Message>
            <Message direction="out" meta="Read 10:42">Yes.</Message>
          </MessageList>
        `,
      },
    ],
  },
  "image-viewer": {
    examples: [{ title: "Open a thumbnail", render: () => <ImageViewerDemo />, react: code`
      <ImageViewer images={images} index={index} onIndexChange={setIndex} />
    ` }],
  },
  "app-shell": {
    examples: [
      {
        title: "Sidebar, header and content",
        fill: true,
        render: () => (
          <AppShell sidebar={<Sidebar label="Main" sections={sections} header={<strong>Acme</strong>} />} header={<strong>Home</strong>}>
            <LineChart label="Visits this week" title="Visits" series={[{ key: "web", label: "Web" }, { key: "app", label: "App" }]} data={visits} height={200} />
          </AppShell>
        ),
        react: code`
          <AppShell sidebar={<Sidebar label="Main" sections={sections} />} header={<h1>Home</h1>}>
            <Dashboard />
          </AppShell>
        `,
      },
    ],
  },
  "split-view": {
    examples: [
      {
        title: "Drag or use the arrow keys",
        fill: true,
        render: () => (
          <SplitView
            label="Resize the file list"
            start={<SelectionList label="Files" selectAll={false} items={[{ id: "a", label: "button.tsx" }, { id: "b", label: "charts.tsx" }, { id: "c", label: "pickers.tsx" }]} value={["b"]} onValueChange={() => {}} />}
            end={<p className="dsc-muted">charts.tsx: line, area, bar, pie, radar and radial charts, and the sparkline.</p>}
          />
        ),
        react: code`<SplitView label="Resize the file list" start={<FileList />} end={<Preview />} />`,
      },
    ],
  },
  "action-bar": {
    examples: [{ title: "Act on a selection", fill: true, render: () => <SelectionDemo />, react: code`
      <ActionBar count={selected.length} noun={["file", "files"]} onClear={clear}>
        <Button variant="ghost" icon={<DownloadIcon />}>Download</Button>
        <Button variant="destructive" icon={<TrashIcon />}>Delete</Button>
      </ActionBar>
    ` }],
  },
  "reorder-list": {
    examples: [{ title: "Drag the grip, or Space and arrows", fill: true, render: () => <ReorderDemo />, react: code`
      <ReorderList label="Release steps" items={items} onReorder={setItems} />
    ` }],
  },
  "selection-list": {
    examples: [{ title: "Select all, Shift-click a run", fill: true, render: () => <SelectionDemo />, react: code`
      <SelectionList label="Files" items={files} value={selected} onValueChange={setSelected} />
    ` }],
  },
  "line-chart": {
    examples: [
      {
        title: "Two series with a crosshair",
        fill: true,
        render: () => <LineChart title="Visits" description="Last 7 days" label="Visits per day on web and app, last 7 days" series={[{ key: "web", label: "Web" }, { key: "app", label: "App" }]} data={visits} curve highlight="app" />,
        react: code`
          <LineChart title="Visits" label="Visits per day, last 7 days" curve highlight="app"
            series={[{ key: "web", label: "Web" }, { key: "app", label: "App" }]} data={visits} />
        `,
      },
    ],
  },
  "area-chart": {
    examples: [
      {
        title: "Stacked to a total",
        fill: true,
        render: () => <AreaChart title="Visits" description="Web and app add up to the total" label="Visits per day, stacked by platform" stacked series={[{ key: "web", label: "Web" }, { key: "app", label: "App" }]} data={visits} />,
        react: code`<AreaChart stacked label="Visits per day, stacked by platform" series={series} data={visits} />`,
      },
    ],
  },
  "bar-chart": {
    examples: [
      {
        title: "Grouped columns",
        fill: true,
        render: () => <BarChart title="Visits" label="Visits per day on web and app" series={[{ key: "web", label: "Web" }, { key: "app", label: "App" }]} data={visits} />,
        react: code`<BarChart label="Visits per day" series={series} data={visits} />`,
      },
      {
        title: "A ranking, lying down",
        fill: true,
        render: () => <BarChart title="Accounts by plan" label="Accounts by plan" horizontal showValues series={[{ key: "value", label: "Accounts" }]} data={plans.map((p) => ({ label: p.label, value: p.value }))} />,
        react: code`<BarChart horizontal showValues label="Accounts by plan" series={[{ key: "value", label: "Accounts" }]} data={plans} />`,
      },
    ],
  },
  "pie-chart": {
    examples: [
      {
        title: "Plan mix",
        fill: true,
        render: () => <PieChart title="Accounts by plan" label="Accounts by plan" data={plans} centerLabel="Accounts" highlight="Pro" />,
        react: code`<PieChart label="Accounts by plan" data={plans} centerLabel="Accounts" highlight="Pro" />`,
      },
    ],
  },
  "radar-chart": {
    examples: [
      {
        title: "Two profiles",
        render: () => (
          <RadarChart
            title="Plans compared"
            label="Pro and Team compared on five qualities, out of 5"
            max={5}
            series={[{ key: "pro", label: "Pro" }, { key: "team", label: "Team" }]}
            data={[
              { label: "Storage", pro: 3, team: 5 },
              { label: "Seats", pro: 1, team: 4 },
              { label: "Support", pro: 3, team: 4 },
              { label: "History", pro: 4, team: 5 },
              { label: "Price", pro: 5, team: 3 },
            ]}
          />
        ),
        react: code`<RadarChart label="Pro and Team compared" max={5} series={series} data={qualities} />`,
      },
    ],
  },
  "radial-chart": {
    examples: [
      {
        title: "Three goals",
        render: () => (
          <RadialChart
            title="Today"
            label="Progress towards today's goals"
            format={(v) => String(v)}
            data={[
              { label: "Move", value: 420, max: 600 },
              { label: "Exercise", value: 24, max: 30 },
              { label: "Stand", value: 9, max: 12 },
            ]}
          />
        ),
        react: code`<RadialChart label="Today's goals" data={[{ label: "Move", value: 420, max: 600 }]} />`,
      },
    ],
  },
  sparkline: {
    examples: [
      {
        title: "Beside a figure",
        render: () => (
          <Inline>
            <span>
              <strong style={{ fontSize: "var(--ds-size-heading)" }}>12.4K</strong> <span className="dsc-muted">requests</span>
            </span>
            <Sparkline label="Requests, last 24 hours, rising" values={[4, 6, 5, 7, 6, 9, 8, 11, 10, 13, 12, 15]} area />
          </Inline>
        ),
        react: code`<Sparkline label="Requests, last 24 hours, rising" values={hourly} area />`,
      },
    ],
  },
  inline: {
    examples: [
      {
        title: "A wrapping row",
        render: () => (
          <Inline>
            <Button>Save</Button>
            <Button variant="secondary">Cancel</Button>
            <Badge tone="success">Saved 2 min ago</Badge>
          </Inline>
        ),
        react: code`
          <Inline>
            <Button>Save</Button>
            <Button variant="secondary">Cancel</Button>
          </Inline>
        `,
      },
    ],
  },
  "stack-layout": {
    examples: [
      {
        title: "One step between",
        fill: true,
        render: () => (
          <Stack gap={3}>
            <Notice tone="info" title="Stacked at space 3" />
            <Notice tone="success" title="One gap for all children" />
          </Stack>
        ),
        react: code`
          <Stack gap={3}>
            <Notice title="Stacked at space 3" />
            <Notice title="One gap for all children" />
          </Stack>
        `,
      },
    ],
  },
  columns: {
    examples: [
      {
        title: "Fits the width",
        fill: true,
        render: () => (
          <Columns min="10rem">
            <Card size="sm" title="One" />
            <Card size="sm" title="Two" />
            <Card size="sm" title="Three" />
          </Columns>
        ),
        react: code`
          <Columns min="10rem">
            <Card title="One" />
            <Card title="Two" />
          </Columns>
        `,
      },
    ],
  },
  showcase: {
    examples: [
      {
        title: "The page frame",
        fill: true,
        render: () => (
          <Showcase>
            <Notice variant="outline" tone="neutral" title="Everything in here lines up with the bars and the footer." />
          </Showcase>
        ),
        react: code`
          <HeroGrid preset="current"><Hero …>…</Hero></HeroGrid>
          <Showcase>
            <PageSection index="(01) Styles" title="…">…</PageSection>
            <Closer … />
          </Showcase>
        `,
      },
    ],
  },
  "page-section": {
    examples: [
      {
        title: "A numbered section",
        fill: true,
        render: () => (
          <PageSection index="(01) Coverage" title={<>One set of shapes. <Muted>Every corner of a product.</Muted></>} description="Real numbers, from the catalog.">
            <Stats items={[{ value: "2,462", label: "Icons" }, { value: "3", label: "Styles" }]} />
          </PageSection>
        ),
        react: code`
          <PageSection index="(01) Coverage" title={<>One set of shapes. <Muted>Every corner.</Muted></>}>
            <Stats items={stats} />
          </PageSection>
        `,
      },
    ],
  },
  swatch: {
    examples: [
      {
        title: "Token values",
        render: () => (
          <Inline>
            <Swatch color="var(--ds-ink)" label="ink" />
            <Swatch color="var(--ds-surface)" label="surface" />
            <Swatch color="var(--ds-accent)" label="accent" />
            <Swatch color="#0071e3" />
          </Inline>
        ),
        react: code`
          <Swatch color="var(--ds-ink)" label="ink" />
          <Swatch color="#0071e3" />
        `,
      },
    ],
  },
  example: {
    examples: [
      {
        title: "A specimen and its code",
        fill: true,
        render: () => (
          <Example code={`<Button>Save</Button>`}>
            <Button>Save</Button>
          </Example>
        ),
        react: code`
          <Example title="Primary" code={\`<Button>Save</Button>\`}>
            <Button>Save</Button>
          </Example>
        `,
      },
    ],
  },
  "glyph-grid": {
    examples: [
      {
        title: "Icons with their names",
        fill: true,
        render: () => (
          <GlyphGrid
            label="Icons"
            items={[
              { name: "bold", glyph: <BoldIcon /> },
              { name: "italic", glyph: <ItalicIcon /> },
              { name: "underline", glyph: <UnderlineIcon /> },
              { name: "copy", glyph: <CopyIcon /> },
              { name: "download", glyph: <DownloadIcon /> },
              { name: "share", glyph: <ShareIcon /> },
            ]}
            onSelect={() => {}}
          />
        ),
        react: code`
          <GlyphGrid label="Icons" size={24} onSelect={open}
            items={[{ name: "bold", glyph: <BoldIcon /> }, { name: "copy", glyph: <CopyIcon /> }]} />
        `,
      },
    ],
  },
  prose: {
    examples: [
      {
        title: "Rendered Markdown",
        fill: true,
        render: () => (
          <Prose html={'<p>Import <code>@hugocxl/components/styles.css</code> once, at the root. <a href="#install">Read the install guide</a>.</p><ul><li>Server rendered</li><li>Tokens only</li></ul>'} />
        ),
        react: code`<Prose html={markdownToHtml(guide)} />`,
      },
    ],
  },
};
