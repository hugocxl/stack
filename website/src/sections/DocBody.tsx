// A guide drawn with @hugocxl/components: the docs shell, one Section per heading, code blocks
// with copy buttons, tables (hex values become swatches) and, for DESIGN.md, live specimens.
import type { ComponentType, ReactNode } from "react";
import { CodeBlock, DocsShell, Example, Meta, Prose, Section, Swatch, Table, Title } from "@hugocxl/components/react";
import type { DocSection } from "../lib/markdown";

const cell = (value: string): ReactNode => {
  const hex = value.match(/^<code>(#[0-9a-f]{3,8})<\/code>$/i);
  if (hex) return <Swatch color={hex[1]} />;
  return <span dangerouslySetInnerHTML={{ __html: value }} />;
};

export type Specimens = Record<string, { Component: ComponentType; code: string }>;

export function DocBody({ title, byline, meta, sections, specimens = {} }: { title: string; byline?: string; meta?: ReactNode[]; sections: DocSection[]; specimens?: Specimens }) {
  return (
    <DocsShell className="dsc-opening" sidebar={[{ title: "On this page", items: sections.filter((s) => s.id).map((s, i) => ({ label: s.heading!, href: `#${s.id}`, active: i === 0 })) }]}>
      <Title byline={byline}>{title}</Title>
      {meta && <Meta items={meta} />}
      {sections.map((section, index) => (
        <Section key={section.id ?? index} id={section.id} heading={section.heading}>
          {section.blocks.map((block, i) => {
            if (block.kind === "code") return <CodeBlock key={i} code={block.code} />;
            if (block.kind === "table") return <Table key={i} caption={section.heading ?? title} columns={block.head.map((label) => ({ label: cell(label) }))} rows={block.rows.map((row) => row.map(cell))} />;
            if (block.kind === "specimen") {
              const specimen = specimens[block.id];
              if (!specimen) return null;
              return (
                <Example key={i} code={specimen.code} fill>
                  <specimen.Component />
                </Example>
              );
            }
            return <Prose key={i} html={block.html} />;
          })}
        </Section>
      ))}
    </DocsShell>
  );
}
