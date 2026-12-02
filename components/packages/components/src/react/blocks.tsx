import { useEffect, useRef, type ComponentPropsWithoutRef, type ReactNode } from "react";
import { cx, renderIcon } from "./utils.js";
import { SectionHead } from "./display.js";
import { mountGrid, type GridLayer, type GridLegacyPreset, type GridPreset } from "./grid.js";

/* ─── HeroGrid (a moving generative grid behind a jumbo header) ─────────── */

export type HeroGridProps = {
  /** The pattern: a named system of layers. The names before 0.2 still work. */
  preset?: GridPreset | GridLegacyPreset;
  /** Your own layers instead of a preset. */
  layers?: GridLayer[];
  /** Same seed, same pattern. */
  seed?: number;
  align?: "start" | "center";
  className?: string;
  children?: ReactNode;
};
/** @deprecated Use GridPreset. */
export type HeroGridPreset = GridPreset | GridLegacyPreset;

export function HeroGrid({ preset = "current", layers, seed = 74, align = "start", className, children }: HeroGridProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const layersKey = layers ? JSON.stringify(layers) : "";
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    return mountGrid(canvas, { preset, seed, layers, clear: canvas.nextElementSibling as HTMLElement | null });
    // layersKey stands for layers, so a new array with the same layers does not restart it.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [preset, seed, layersKey]);

  return (
    <section className={cx("dsc-hero-banner", className)} data-align={align === "center" ? "center" : undefined}>
      <canvas ref={canvasRef} className="dsc-hero-grid" data-preset={preset} aria-hidden="true" />
      <div className="dsc-hero-banner-inner">{children}</div>
    </section>
  );
}

/* ─── BentoGrid & BentoTile (Vector Bento layouts) ──────────────────── */

export type BentoGridProps = {
  className?: string;
  children: ReactNode;
};

export function BentoGrid({ className, children }: BentoGridProps) {
  return <div className={cx("dsc-bento", className)}>{children}</div>;
}

export type BentoTileProps = {
  /** Columns out of twelve on a wide screen. */
  span?: 3 | 4 | 6 | 8 | 12;
  rows?: 1 | 2;
  /** A muted label at the top, such as "01 · Foundation". */
  label?: ReactNode;
  /** A second muted label at the top end, such as the formats. */
  meta?: ReactNode;
  /** A feature icon from @hugocxl/icons/react at the top, for a feature tile. */
  icon?: ReactNode;
  title?: ReactNode;
  description?: ReactNode;
  /** Makes the whole tile a link through its title. */
  href?: string;
  /** A vector from @hugocxl/vectors/react on the tile's stage. */
  visual?: ReactNode;
  className?: string;
  /** Anything after the copy, such as a code block or controls. */
  children?: ReactNode;
};

/** A borderless surface tile in a BentoGrid: a label, a vector or an icon, a title and one muted line. */
export function BentoTile({ span = 4, rows = 1, label, meta, icon, title, description, href, visual, className, children }: BentoTileProps) {
  return (
    <article className={cx("dsc-bento-tile", className)} data-span={span} data-rows={rows === 2 ? "2" : undefined} data-link={href ? "" : undefined}>
      {(label || meta) && (
        <div className="dsc-bento-head">
          <span>{label}</span>
          {meta ? <span>{meta}</span> : null}
        </div>
      )}
      {icon ? <span className="dsc-bento-icon">{renderIcon(icon)}</span> : null}
      {visual ? <div className="dsc-bento-stage">{visual}</div> : null}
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

/* ─── DocsShell (reacticx.com-inspired calm tick-marked sidebar) ─────── */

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

/* ─── Accordion (reacticx.com-inspired calm stacked cards) ──────────── */

export type AccordionItem = {
  question: string;
  answer: ReactNode;
  open?: boolean;
};

export type AccordionProps = {
  items: AccordionItem[];
  className?: string;
};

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

/** The 75rem frame every page shares: sections, tiles and closers sit inside it. */
export function Showcase({ className, ...props }: ShowcaseProps) {
  return <div {...props} className={cx("dsc-showcase", className)} />;
}

export type PageSectionProps = Omit<ComponentPropsWithoutRef<"section">, "title"> & {
  /** "(01) Styles". */
  index?: ReactNode;
  title: ReactNode;
  description?: ReactNode;
  children?: ReactNode;
};

/** A numbered section of a home page: a SectionHead, then its content, at the section rhythm. */
export function PageSection({ index, title, description, className, children, ...props }: PageSectionProps) {
  return (
    <section {...props} className={cx("dsc-page-section", className)}>
      <SectionHead index={index} title={title} description={description} />
      {children}
    </section>
  );
}
