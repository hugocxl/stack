// The vector browser: search by name, use and description, filter by category, then open a
// vector for its description, where it fits, its code on every platform, a copy and a download.
import { useEffect, useMemo, useState } from "react";
import { Button, Card, Columns, Dialog, EmptyState, Figure, Inline, Muted, SearchField, Select, Stack, Status, Tabs, CodeBlock, Text } from "@hugocxl/components/react";
import { CopyIcon } from "@hugocxl/icons/react/copy";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { LazySvg, fetchSvg } from "../LazySvg";

export type BrowserVector = { name: string; export: string; title: string; description: string; category: string; categoryId: string; placement: string };

const swiftName = (item: BrowserVector) => item.export[0].toLowerCase() + item.export.slice(1, -"Vector".length);
const snippets = (item: BrowserVector) => [
  { label: "React", code: `import { ${item.export} } from '@hugocxl/vectors/react/${item.name}';\n\n<${item.export} size={320} />` },
  { label: "SVG", code: `<img src="${item.name}.svg" alt="${item.description.replace(/"/g, "&quot;")}" width="480" height="360">` },
  { label: "JavaScript", code: `import { ${item.export} } from '@hugocxl/vectors/js/${item.name}';\n\nelement.innerHTML = ${item.export};` },
  { label: "React Native", code: `import { ${item.export} } from '@hugocxl/vectors/react-native/${item.name}';\n\n<${item.export} size={320} color="#171717" />` },
  { label: "Swift", code: `import Vectors\n\nVector.${swiftName(item)}.image\n    .resizable()\n    .aspectRatio(4 / 3, contentMode: .fit)` },
];

export function VectorBrowser({ vectors, categories }: { vectors: BrowserVector[]; categories: { id: string; title: string }[] }) {
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("");
  const [open, setOpen] = useState<string | null>(null);
  const [platform, setPlatform] = useState("React");
  const [feedback, setFeedback] = useState("");
  useEffect(() => {
    const sync = () => setOpen(vectors.some((v) => v.name === location.hash.slice(1)) ? location.hash.slice(1) : null);
    sync();
    addEventListener("hashchange", sync);
    return () => removeEventListener("hashchange", sync);
  }, [vectors]);
  const shown = useMemo(() => {
    const words = query.toLowerCase().split(/\s+/).filter(Boolean);
    return vectors.filter((v) => (!category || v.categoryId === category) && words.every((w) => `${v.name} ${v.title} ${v.description} ${v.placement} ${v.category}`.toLowerCase().includes(w)));
  }, [vectors, query, category]);
  const index = shown.findIndex((v) => v.name === open);
  const item = vectors.find((v) => v.name === open) ?? null;
  const go = (step: number) => {
    const list = index >= 0 ? shown : vectors;
    const at = list.findIndex((v) => v.name === open);
    location.hash = list[(at + step + list.length) % list.length].name;
  };
  const close = () => history.replaceState(null, "", location.pathname + location.search) || setOpen(null);
  return (
    <Stack gap={6}>
      <Inline align="end" gap={5}>
        <SearchField label="Search by name, use case or description" showLabel placeholder="Try checkout" value={query} onValueChange={setQuery} shortcut="/" />
        <Select label="Category" size="sm" value={category} onValueChange={setCategory} options={[{ value: "", label: "All categories" }, ...categories.map((c) => ({ value: c.id, label: c.title }))]} />
      </Inline>
      <Text variant="label" role="status">
        {shown.length.toLocaleString("en")} vectors
      </Text>
      {shown.length ? (
        <Columns min="13rem" gap={4}>
          {shown.map((v) => (
            <Card key={v.name} id={v.name} size="sm" href={`#${v.name}`} title={v.title} media={<LazySvg path={`figures/${v.name}.svg`} />} />
          ))}
        </Columns>
      ) : (
        <EmptyState title="No vectors match your search." description="Try a shorter word or another category." />
      )}
      <Dialog open={item !== null} size="lg" onClose={close} title={item?.title ?? "Vector"} description={item?.category}>
        {item && (
          <Stack gap={5}>
            <Figure wide={false} caption={item.name} pager={{ onPrevious: () => go(-1), onNext: () => go(1) }}>
              <LazySvg eager path={`figures/${item.name}.svg`} label={item.description} />
            </Figure>
            <p>{item.description}</p>
            <p>
              <Muted>Suggested use:</Muted> {item.placement}
            </p>
            <Tabs label="Platform" variant="pill" value={platform} onValueChange={setPlatform} items={snippets(item).map((s) => ({ value: s.label, label: s.label, content: <CodeBlock code={s.code} /> }))} />
            <Inline>
              <Button
                variant="secondary"
                icon={<CopyIcon />}
                onClick={async () => {
                  try {
                    await navigator.clipboard.writeText(await fetchSvg(`figures/${item.name}.svg`));
                    setFeedback("SVG copied.");
                  } catch {
                    setFeedback("Could not copy. Download it instead.");
                  }
                }}
              >
                Copy SVG
              </Button>
              <Button variant="ghost" icon={<DownloadIcon />} href={`figures/${item.name}.svg`} download={`${item.name}.svg`}>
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
