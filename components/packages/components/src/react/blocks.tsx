import { useEffect, useRef, type ComponentPropsWithoutRef, type ReactNode } from "react";
import { cx, renderIcon } from "./utils.js";
import { SectionHead } from "./display.js";
import type { StatusTone } from "./feedback.js";
import { mountGrid, type GlyphField, type GridLayer, type GridLegacyPreset, type GridPreset } from "./grid.js";

/* ─── GlyphCanvas (the glyph field on a canvas, shared by HeroGrid and BentoTile) ─── */

type GlyphCanvasProps = {
  preset?: GridPreset | GridLegacyPreset;
  seed?: number;
  field?: Partial<GlyphField>;
  glyphs?: string;
  density?: number;
  cell?: number;
  opacity?: number;
  drift?: number;
  pointer?: boolean;
  align?: "start" | "center";
  className: string;
};

function GlyphCanvas({ preset, seed, field, glyphs, density, cell, opacity, drift, pointer, align, className }: GlyphCanvasProps) {
  const ref = useRef<HTMLCanvasElement | null>(null);
  const fieldKey = field ? JSON.stringify(field) : "";
  useEffect(() => {
    const canvas = ref.current;
    if (!canvas) return;
    return mountGrid(canvas, { preset, seed, field, glyphs, density, cell, opacity, drift, pointer, align });
    // fieldKey stands for field, so a new object with the same values does not restart it.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [preset, seed, fieldKey, glyphs, density, cell, opacity, drift, pointer, align]);
  return <canvas ref={ref} className={className} data-preset={preset} aria-hidden="true" />;
}

/* ─── HeroGrid (a drifting glyph field behind the opening header) ─────── */

export type HeroGridProps = {
  /** Where the glyphs gather: a named arrangement of soft blobs. The names before 0.2 still work. */
  preset?: GridPreset | GridLegacyPreset;
  /** Your own blobs and settings over the preset. */
  field?: Partial<GlyphField>;
  /** @deprecated The layered grid is gone; layers are ignored. Use preset or field. */
  layers?: GridLayer[];
  /** Same seed, same field. */
  seed?: number;
  /** Glyphs from the quietest to the brightest. Defaults to "·-=+". */
  glyphs?: string;
  /** How full the blobs are, 0–1. Defaults to 0.9. */
  density?: number;
  /** Row height of the glyph cells in pixels. Defaults to 12. */
  cell?: number;
  /** Drift speed; 0 holds the field still. Defaults to 1. */
  drift?: number;
  /** Let the pointer lift the glyphs near it. Defaults to true. */
  pointer?: boolean;
  align?: "start" | "center";
  className?: string;
  children?: ReactNode;
};
/** @deprecated Use GridPreset. */
export type HeroGridPreset = GridPreset | GridLegacyPreset;

/** The opening band of a page: a glyph field drifting behind a Hero, a hairline under it. */
export function HeroGrid({ preset = "current", field, seed = 74, glyphs, density, cell, drift, pointer, align = "start", className, children }: HeroGridProps) {
  return (
    <section className={cx("dsc-hero-banner", className)} data-align={align === "center" ? "center" : undefined}>
      <GlyphCanvas className="dsc-hero-grid" preset={preset} field={field} seed={seed} glyphs={glyphs} density={density} cell={cell} drift={drift} pointer={pointer} align={align} />
      <div className="dsc-hero-banner-inner">{children}</div>
    </section>
  );
}

/* ─── BentoGrid & BentoTile (a cell grid with shared hairlines) ─────────── */

export type BentoGridProps = {
  className?: string;
  children: ReactNode;
};

/** Cells on a twelve-column grid that share their 1px borders: no gaps, no rounded corners. */
export function BentoGrid({ className, children }: BentoGridProps) {
  return <div className={cx("dsc-bento", className)}>{children}</div>;
}

export type BentoTileProps = {
  /** Columns out of twelve on a wide screen. */
  span?: 3 | 4 | 6 | 8 | 12;
  rows?: 1 | 2;
  /** A tiny muted label at the top start, such as "The reply". */
  label?: ReactNode;
  /** A tag at the top end, such as "Live" or the formats. */
  meta?: ReactNode;
  /** Puts a dot before the meta tag: ink, the yellow signal, or a status tone. */
  metaTone?: "ink" | "accent" | StatusTone;
  /** A feature icon from @hugocxl/icons/react at the top, for a feature tile. */
  icon?: ReactNode;
  /** The serif statement. */
  title?: ReactNode;
  /** One muted line at the bottom. */
  description?: ReactNode;
  /** Makes the whole tile a link through its title. */
  href?: string;
  /** A vector from @hugocxl/vectors/react, or any figure, on the tile's stage. */
  visual?: ReactNode;
  /** A small glyph field on the stage, as a preset name (true is "halftone"). */
  field?: boolean | GridPreset;
  className?: string;
  /** Anything after the copy, such as a code block or controls. */
  children?: ReactNode;
};

/** One cell of a BentoGrid: a tiny label, a figure or glyph field, a serif statement and one muted line. */
export function BentoTile({ span = 4, rows = 1, label, meta, metaTone, icon, title, description, href, visual, field, className, children }: BentoTileProps) {
  return (
    <article className={cx("dsc-bento-tile", className)} data-span={span} data-rows={rows === 2 ? "2" : undefined} data-link={href ? "" : undefined}>
      {(label || meta) && (
        <div className="dsc-bento-head">
          <span>{label}</span>
          {meta ? (
            <span className="dsc-bento-tag" data-tone={metaTone}>
              {metaTone && <span className="dsc-bento-dot" aria-hidden="true" />}
              {meta}
            </span>
          ) : null}
        </div>
      )}
      {icon ? <span className="dsc-bento-icon">{renderIcon(icon)}</span> : null}
      {visual || field ? (
        <div className="dsc-bento-stage">
          {field ? <GlyphCanvas className="dsc-bento-field" preset={field === true ? "halftone" : field} cell={10} pointer={false} /> : null}
          {visual}
        </div>
      ) : null}
      {(title || description) && (
        <div className="dsc-bento-copy">
          {title ? <h3>{href ? <a href={href}>{title}</a> : title}</h3> : null}
          {description ? <p>{description}</p> : null}
        </div>
      )}
      {children}
    </article>
  );
}

/* ─── DocsShell (a mono-titled, tick-marked sidebar beside the page) ──── */

export type DocsNavItem = {
  label: string;
  href: string;
  active?: boolean;
};

export type DocsNavGroup = {
  title: string;
  items: DocsNavItem[];
};

export type DocsShellProps = {
  sidebar: DocsNavGroup[];
  className?: string;
  children: ReactNode;
};

/** A documentation page: groups of links with hairline ticks, the current one in ink on a yellow tick. */
export function DocsShell({ sidebar, className, children }: DocsShellProps) {
  return (
    <div className={cx("dsc-docs-shell", className)}>
      <aside className="dsc-docs-sidebar" aria-label="Documentation navigation">
        {sidebar.map((group) => (
          <div className="dsc-docs-group" key={group.title}>
            <p className="dsc-docs-group-title">{group.title}</p>
            <ul className="dsc-docs-nav">
              {group.items.map((item) => (
                <li key={item.href + item.label}>
                  <a href={item.href} aria-current={item.active ? "page" : undefined}>
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </aside>
      <div className="dsc-docs-main">{children}</div>
    </div>
  );
}

/* ─── Accordion (questions between hairlines) ─────────────────────────── */

export type AccordionItem = {
  question: string;
  answer: ReactNode;
  open?: boolean;
};

export type AccordionProps = {
  items: AccordionItem[];
  className?: string;
};

/** Questions between hairlines that open in place, a mono + turning to ×. */
export function Accordion({ items, className }: AccordionProps) {
  return (
    <div className={cx("dsc-accordion", className)}>
      {items.map((item) => (
        <details key={item.question} open={item.open}>
          <summary>{item.question}</summary>
          <div className="dsc-accordion-body">{item.answer}</div>
        </details>
      ))}
    </div>
  );
}

/* ─── Showcase and PageSection ───────────────────────────────────────── */

export type ShowcaseProps = ComponentPropsWithoutRef<"div">;

/** The 70rem frame every page shares: sections, tiles and closers sit inside it. */
export function Showcase({ className, ...props }: ShowcaseProps) {
  return <div {...props} className={cx("dsc-showcase", className)} />;
}

export type PageSectionProps = Omit<ComponentPropsWithoutRef<"section">, "title"> & {
  /** "01 · Styles", in mono in the index column. */
  index?: ReactNode;
  title: ReactNode;
  description?: ReactNode;
  children?: ReactNode;
};

/** A numbered section of a home page: a SectionHead, then its content, between full-bleed hairlines. */
export function PageSection({ index, title, description, className, children, ...props }: PageSectionProps) {
  return (
    <section {...props} className={cx("dsc-page-section", className)}>
      <SectionHead index={index} title={title} description={description} />
      {children}
    </section>
  );
}
