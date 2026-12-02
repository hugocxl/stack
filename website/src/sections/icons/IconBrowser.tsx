// The icon browser: search, filter by style, color, size and category, then open an icon for
// its code on every platform, a copy of its SVG and a download. Artwork loads per icon, only
// when its cell comes near the screen.
import { useEffect, useMemo, useRef, useState } from "react";
import { Button, CodeBlock, Columns, Dialog, EmptyState, GlyphGrid, Inline, SearchField, SegmentedControl, Select, Stack, Status, Tabs, Text } from "@hugocxl/components/react";
import { CopyIcon } from "@hugocxl/icons/react/copy";
import { DownloadIcon } from "@hugocxl/icons/react/download";

type Style = "duotone" | "solid" | "stroke";
export type BrowserIcon = [name: string, category: string, tags: string, everyStyle: 0 | 1, hue: string | null];
const STYLE_NAMES: Record<Style, string> = { duotone: "Duotone", solid: "Solid", stroke: "Stroke" };
const PLATFORMS = [
  { value: "react", label: "React" },
  { value: "svg", label: "SVG" },
  { value: "js", label: "JS" },
  { value: "react-native", label: "React Native" },
  { value: "swift", label: "Swift" },
];

const symbol = (name: string) => name.split("-").map((part) => part[0].toUpperCase() + part.slice(1)).join("") + "Icon";
const swiftCase = (name: string) => {
  const base = symbol(name).slice(0, -4);
  const member = base[0].toLowerCase() + base.slice(1);
  return ["init", "self", "Type", "Protocol"].includes(member) || /^\d/.test(member) ? `\`${member}\`` : member;
};
const file = (style: Style, name: string, colored: boolean) => `svg/${colored ? "colored/" : ""}${style}/${name}.svg`;

export function snippet(platform: string, style: Style, name: string, colored = false) {
  const sub = style === "duotone" ? "" : `/${style}`;
  const component = symbol(name);
  const colorImport = colored ? "\nimport { defaultColor } from '@hugocxl/icons/colors';" : "";
  const color = `defaultColor('${name}')`;
  switch (platform) {
    case "svg":
      if (colored) return `curl -O https://hugocxl.github.io/stack/icons/${file(style, name, true)}`;
      return `curl -O https://raw.githubusercontent.com/hugocxl/stack/main/icons/icons/${style === "duotone" ? "" : `styles/${style}/`}${name}.svg`;
    case "js":
      return `import { ${component} } from '@hugocxl/icons/js${sub}/${name}';${colorImport}\n\nelement.innerHTML = ${component};` + (colored ? `\nelement.querySelector('svg').style.color = ${color};` : "");
    case "react":
      return `import { ${component} } from '@hugocxl/icons/react${sub}/${name}';${colorImport}\n\n<${component} size={24}${colored ? ` color={${color}}` : ""} />`;
    case "react-native":
      if (colored) return `import { ${component} } from '@hugocxl/icons/react-native${sub}/${name}';${colorImport}\nimport { useColorScheme } from 'react-native';\n\nfunction Mark() {\n  const mode = useColorScheme() === 'dark' ? 'dark' : 'light';\n  return <${component} size={24} color={defaultColor('${name}', mode)} />;\n}`;
      return `import { ${component} } from '@hugocxl/icons/react-native${sub}/${name}';\n\n<${component} size={24} />`;
    default: {
      const icon = `${style === "duotone" ? "Icon" : STYLE_NAMES[style] + "Icon"}.${swiftCase(name)}`;
      return `import Icons\n\n${icon}.image${colored ? `\n    .foregroundColor(${icon}.defaultColor)` : ""}`;
    }
  }
}

const cache = new Map<string, Promise<string>>();
function artwork(path: string) {
  if (!cache.has(path)) {
    const request = fetch(path).then((response) => {
      if (!response.ok) throw new Error(`${response.status} ${path}`);
      return response.text();
    });
    request.catch(() => cache.delete(path));
    cache.set(path, request);
  }
  return cache.get(path)!;
}

/** One icon's artwork, fetched once it scrolls near the screen. */
function Art({ path, eager }: { path: string; eager?: boolean }) {
  const ref = useRef<HTMLSpanElement>(null);
  const [svg, setSvg] = useState("");
  useEffect(() => {
    const node = ref.current;
    if (!node) return;
    let live = true;
    const load = () => artwork(path).then((text) => live && setSvg(text.replace("<svg ", '<svg aria-hidden="true" focusable="false" ')), () => live && setSvg(""));
    if (eager) {
      load();
      return () => void (live = false);
    }
    const observer = new IntersectionObserver((entries) => entries.some((e) => e.isIntersecting) && (observer.disconnect(), load()), { rootMargin: "400px" });
    observer.observe(node);
    return () => {
      live = false;
      observer.disconnect();
    };
  }, [path, eager]);
  return <span ref={ref} className="site-art" dangerouslySetInnerHTML={{ __html: svg }} />;
}

export function IconBrowser({ icons, categories }: { icons: BrowserIcon[]; categories: { name: string; count: number }[] }) {
  const [query, setQuery] = useState("");
  const [style, setStyle] = useState<Style>("duotone");
  const [color, setColor] = useState("inherited");
  const [size, setSize] = useState("24");
  const [category, setCategory] = useState("All");
  const [selected, setSelected] = useState<BrowserIcon | null>(null);
  const [platform, setPlatform] = useState("react");
  const [feedback, setFeedback] = useState("");
  useEffect(() => {
    const params = new URLSearchParams(location.search);
    if (params.get("color") === "assigned") setColor("assigned");
    const hash = decodeURIComponent(location.hash.slice(1));
    const icon = icons.find(([name]) => name === hash);
    if (icon) setSelected(icon);
  }, [icons]);
  const shown = useMemo(() => {
    const words = query.toLowerCase().split(/\s+/).filter(Boolean);
    return icons.filter(([name, cat, tags, every]) => {
      if (style !== "duotone" && !every) return false;
      if (category !== "All" && cat !== category) return false;
      const text = `${name.replaceAll("-", " ")} ${name} ${cat} ${tags}`.toLowerCase();
      return words.every((word) => text.includes(word));
    });
  }, [icons, query, style, category]);
  const colored = (icon: BrowserIcon) => color === "assigned" && Boolean(icon[4]);
  const detailStyle: Style = selected && !selected[3] ? "duotone" : style;
  return (
    <Stack gap={6}>
      <SearchField label="Search by name or category" showLabel placeholder="Try calendar" value={query} onValueChange={setQuery} shortcut="/" />
      <Inline gap={5} align="end">
        <SegmentedControl label="Style" value={style} onValueChange={(v) => setStyle(v as Style)} options={(["duotone", "solid", "stroke"] as Style[]).map((value) => ({ value, label: STYLE_NAMES[value] }))} />
        <SegmentedControl label="Color" value={color} onValueChange={setColor} options={[{ value: "inherited", label: "Inherited" }, { value: "assigned", label: "Assigned" }]} />
        <SegmentedControl label="Size" value={size} onValueChange={setSize} options={["16", "24", "32", "48"].map((value) => ({ value, label: value }))} />
        <Select label="Category" size="sm" value={category} onValueChange={setCategory} options={[{ value: "All", label: `All (${icons.length})` }, ...categories.map((c) => ({ value: c.name, label: `${c.name} (${c.count})` }))]} />
      </Inline>
      <Text variant="label" aria-live="polite">
        {shown.length.toLocaleString("en")} icons
      </Text>
      {shown.length ? (
        <GlyphGrid
          label="Icons"
          size={Number(size) as 16 | 24 | 32 | 48}
          items={shown.map((icon) => ({ name: icon[0], glyph: <Art path={file(style, icon[0], colored(icon))} /> }))}
          onSelect={(item) => {
            setFeedback("");
            setSelected(icons.find(([name]) => name === item.name) ?? null);
            history.replaceState(null, "", `#${item.name}`);
          }}
        />
      ) : (
        <EmptyState title="No icons match." description="Try a shorter word, another style or all categories." />
      )}
      <Dialog
        open={selected !== null}
        size="lg"
        onClose={() => {
          setSelected(null);
          history.replaceState(null, "", location.pathname + location.search);
        }}
        title={selected?.[0] ?? "Icon"}
        description={selected?.[1]}
      >
        {selected && (
          <Stack gap={5}>
            <Columns min="12rem">
              <div className="site-preview">
                <Art eager path={file(detailStyle, selected[0], colored(selected))} />
              </div>
              <GlyphGrid
                label="Actual sizes"
                items={([16, 24, 32, 48] as const).map((px) => ({ name: `${px} px`, glyph: <span style={{ display: "block", width: px, height: px }}><Art eager path={file(detailStyle, selected[0], colored(selected))} /></span> }))}
              />
            </Columns>
            <Tabs
              label="Platform"
              variant="pill"
              value={platform}
              onValueChange={setPlatform}
              items={PLATFORMS.map((p) => ({ value: p.value, label: p.label, content: <CodeBlock code={snippet(p.value, detailStyle, selected[0], colored(selected))} /> }))}
            />
            <Inline>
              <Button
                variant="secondary"
                icon={<CopyIcon />}
                onClick={async () => {
                  try {
                    await navigator.clipboard.writeText(await artwork(file(detailStyle, selected[0], colored(selected))));
                    setFeedback("SVG copied.");
                  } catch {
                    setFeedback("Could not copy. Download it instead.");
                  }
                }}
              >
                Copy SVG
              </Button>
              <Button variant="ghost" icon={<DownloadIcon />} href={file(detailStyle, selected[0], colored(selected))} download={`${selected[0]}${detailStyle === "duotone" ? "" : `-${detailStyle}`}.svg`}>
                Download SVG
              </Button>
              {feedback && <Status tone="success">{feedback}</Status>}
            </Inline>
          </Stack>
        )}
      </Dialog>
    </Stack>
  );
}
