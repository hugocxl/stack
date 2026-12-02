// Layout primitives and the live example block: what a page or a docs site arranges other
// components with, so it needs no stylesheet of its own.
import { useState, type ComponentPropsWithoutRef, type CSSProperties, type ReactNode } from "react";
import { CodeBlock } from "./content.js";
import { Tabs } from "./navigation.js";
import { cx } from "./utils.js";

type Space = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;
const gapOf = (gap: Space | undefined) => (gap ? ({ "--dsc-gap": `var(--ds-space-${gap})` } as CSSProperties) : undefined);

export type InlineProps = ComponentPropsWithoutRef<"div"> & {
  /** A space step, 1 to 8. Defaults to 3 across and 5 down. */
  gap?: Space;
  align?: "start" | "center" | "end" | "baseline" | "stretch";
  justify?: "start" | "center" | "end" | "between";
  /** Keep everything on one line. */
  nowrap?: boolean;
};

/** Things side by side that wrap onto the next line: buttons, badges, avatars. */
export function Inline({ gap, align = "center", justify, nowrap, className, style, ...props }: InlineProps) {
  return <div {...props} className={cx("dsc-inline", className)} data-align={align} data-justify={justify} data-nowrap={nowrap ? "" : undefined} style={{ ...gapOf(gap), ...style }} />;
}

export type StackProps = ComponentPropsWithoutRef<"div"> & {
  /** A space step, 1 to 8. Defaults to 5. */
  gap?: Space;
  align?: "stretch" | "start" | "center" | "end";
};

/** Things one under another at one space step. */
export function Stack({ gap, align = "stretch", className, style, ...props }: StackProps) {
  return <div {...props} className={cx("dsc-stack-layout", className)} data-align={align} style={{ ...gapOf(gap), ...style }} />;
}

export type ColumnsProps = ComponentPropsWithoutRef<"div"> & {
  /** The narrowest a column gets before the grid drops one, such as "15rem". */
  min?: string;
  gap?: Space;
};

/** Equal columns that fit the width and fold on narrow screens: fields, cards, swatches. */
export function Columns({ min = "15rem", gap, className, style, ...props }: ColumnsProps) {
  return <div {...props} className={cx("dsc-columns", className)} style={{ "--dsc-min": min, ...gapOf(gap), ...style } as CSSProperties} />;
}

export type ExampleProps = {
  /** What the example shows, as a heading. */
  title?: ReactNode;
  /** The live specimen. */
  children: ReactNode;
  /** The code that draws it, shown under Code. */
  code?: string;
  /** More code tabs, such as Swift: [{ label: "Swift", code }]. */
  more?: { label: string; code: string }[];
  /** Stretch the specimen to the stage's width instead of centring it. */
  fill?: boolean;
  /** Show the code first. */
  defaultView?: "preview" | "code";
  className?: string;
};

/** A live specimen on a stage, with its code one tab away. The block of every docs page. */
export function Example({ title, children, code, more = [], fill, defaultView = "preview", className }: ExampleProps) {
  const [view, setView] = useState<string>(defaultView);
  const stage = (
    <div className="dsc-example-stage" data-fill={fill ? "" : undefined} tabIndex={fill ? 0 : undefined}>
      {children}
    </div>
  );
  return (
    <section className={cx("dsc-example", className)}>
      {title && <h3 className="dsc-example-title">{title}</h3>}
      {code || more.length ? (
        <Tabs
          label={typeof title === "string" ? title : "Example"}
          value={view}
          onValueChange={setView}
          items={[
            { value: "preview", label: "Preview", content: stage },
            ...(code ? [{ value: "code", label: "Code", content: <CodeBlock code={code} /> }] : []),
            ...more.map((item) => ({ value: item.label, label: item.label, content: <CodeBlock code={item.code} /> })),
          ]}
        />
      ) : (
        stage
      )}
    </section>
  );
}

/* ─── GlyphGrid ──────────────────────────────────────────────────────── */

export type GlyphItem = {
  /** The name under the glyph, and its accessible name. */
  name: string;
  /** An icon, a character or any small artwork. */
  glyph: ReactNode;
  /** A short second line, such as a category. */
  meta?: ReactNode;
};

export type GlyphGridProps = {
  items: GlyphItem[];
  /** Names the grid, such as "Icons". */
  label: string;
  /** The glyph's size in pixels: 16, 24, 32 or 48. */
  size?: 16 | 24 | 32 | 48;
  /** Makes each cell a button; called with the item. */
  onSelect?: (item: GlyphItem) => void;
  /** Hide the names, for a compact specimen. */
  hideNames?: boolean;
  className?: string;
};

/** Icons or characters in square cells, each with its name, as in an icon browser or a specimen. */
export function GlyphGrid({ items, label, size = 24, onSelect, hideNames, className }: GlyphGridProps) {
  return (
    <ul className={cx("dsc-glyph-grid", className)} aria-label={label} data-size={size} data-names={hideNames ? undefined : ""} style={{ "--dsc-glyph": `${size}px` } as CSSProperties}>
      {items.map((item) => {
        const body = (
          <>
            <span className="dsc-glyph" aria-hidden="true">
              {item.glyph}
            </span>
            {!hideNames && <span className="dsc-glyph-name">{item.name}</span>}
            {!hideNames && item.meta && <span className="dsc-glyph-meta">{item.meta}</span>}
          </>
        );
        return (
          <li key={item.name}>
            {onSelect ? (
              <button type="button" className="dsc-glyph-cell" aria-label={item.name} onClick={() => onSelect(item)}>
                {body}
              </button>
            ) : (
              <span className="dsc-glyph-cell" role="img" aria-label={item.name}>
                {body}
              </span>
            )}
          </li>
        );
      })}
    </ul>
  );
}

/* ─── Prose ──────────────────────────────────────────────────────────── */

export type ProseProps = Omit<ComponentPropsWithoutRef<"div">, "dangerouslySetInnerHTML"> & {
  /** Trusted HTML, such as Markdown rendered at build time. Otherwise pass children. */
  html?: string;
};

/** Rich text from Markdown or a CMS: paragraphs, lists, links, inline code and quotes, in the reading style. */
export function Prose({ html, className, children, ...props }: ProseProps) {
  return html !== undefined ? (
    <div {...props} className={cx("dsc-prose", className)} dangerouslySetInnerHTML={{ __html: html }} />
  ) : (
    <div {...props} className={cx("dsc-prose", className)}>
      {children}
    </div>
  );
}
