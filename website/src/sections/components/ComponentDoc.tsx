// One component's page: its live examples with code, when to use it, its options, tokens,
// rules and accessibility, inside the docs shell with every component in the sidebar.
import {
  Badge,
  Breadcrumb,
  Button,
  DocsShell,
  Example,
  IconButton,
  Inline,
  List,
  Meta,
  Section,
  Table,
  Title,
  ToastProvider,
} from "@hugocxl/components/react";
import { ArrowLeftIcon } from "@hugocxl/icons/react/arrow-left";
import { ArrowRightIcon } from "@hugocxl/icons/react/arrow-right";
import { examples, groups, ordered } from "./data";

export function ComponentDoc({ base, name }: { base: string; name: string }) {
  const page = (slug: string) => `${base}/components/${slug}.html`;
  const recipe = ordered.find((item) => item.name === name)!;
  const entry = examples[name];
  const index = ordered.indexOf(recipe);
  const previous = ordered[index - 1];
  const next = ordered[index + 1];
  const group = groups.find((item) => item.id === recipe.group);
  return (
    <ToastProvider>
      <DocsShell
        className="dsc-opening"
        sidebar={groups
          .map((item) => ({
            title: item.title,
            items: ordered.filter((r) => r.group === item.id).map((r) => ({ label: r.title, href: page(r.name), active: r.name === name })),
          }))
          .filter((item) => item.items.length)}
      >
        <Breadcrumb items={[{ label: "Components", href: `${base}/components/` }, { label: group?.title ?? recipe.group, href: `${base}/components/#group-${recipe.group}` }, { label: recipe.title }]} />
        <Inline justify="between" align="start" nowrap>
          <Title byline={recipe.summary}>{recipe.title}</Title>
          <Inline gap={2} nowrap>
            {previous && <IconButton label={`Previous: ${previous.title}`} icon={<ArrowLeftIcon />} onClick={() => (location.href = page(previous.name))} />}
            {next && <IconButton label={`Next: ${next.title}`} icon={<ArrowRightIcon />} onClick={() => (location.href = page(next.name))} />}
          </Inline>
        </Inline>
        <Meta items={[group?.title ?? recipe.group, recipe.platforms.react ? `React: <${recipe.platforms.react} />` : "Web", recipe.platforms.swift ? `SwiftUI: ${recipe.platforms.swift}` : "React only"]} />

        {entry?.examples.map((example) => (
          <Example key={example.title} title={example.title} code={example.react} more={entry.swift && example === entry.examples[0] ? [{ label: "Swift", code: entry.swift }] : []} fill={example.fill}>
            {example.render()}
          </Example>
        ))}

        <Section heading="When to use">
          <List items={recipe.use.map((text) => ({ title: text }))} />
        </Section>
        <Section heading="Anatomy">
          <List items={recipe.anatomy.map((text, i) => ({ label: String(i + 1).padStart(2, "0"), title: text }))} />
        </Section>
        {recipe.options.length > 0 && (
          <Section heading="Options">
            <Table
              caption={`${recipe.title} options`}
              columns={[{ label: "Option" }, { label: "Values" }, { label: "Default" }, { label: "Purpose" }]}
              rows={recipe.options.map((option) => [
                <code key="n">{option.name}</code>,
                option.values.map(String).join(", "),
                option.default === null || option.default === undefined ? "—" : <code key="d">{String(option.default)}</code>,
                option.description,
              ])}
            />
          </Section>
        )}
        <Section heading="Tokens">
          <Inline gap={2}>
            {recipe.tokens.map((token) => (
              <Badge key={token} variant="secondary">{`--ds-${token}`}</Badge>
            ))}
          </Inline>
        </Section>
        <Section heading="Rules and accessibility">
          <List items={[...recipe.rules, ...recipe.accessibility].map((text) => ({ title: text }))} />
        </Section>
        <Inline justify="between" className="dsc-section">
          <Button variant="secondary" icon={<ArrowLeftIcon />} href={previous ? page(previous.name) : `${base}/components/`}>
            {previous ? previous.title : "Overview"}
          </Button>
          {next && (
            <Button variant="secondary" iconEnd={<ArrowRightIcon />} href={page(next.name)}>
              {next.title}
            </Button>
          )}
        </Inline>
      </DocsShell>
    </ToastProvider>
  );
}
