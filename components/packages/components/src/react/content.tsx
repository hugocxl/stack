import { type ComponentPropsWithoutRef, type MouseEventHandler, type ReactNode } from "react";
import { ArrowLeftIcon } from "@hugocxl/icons/react/arrow-left";
import { ArrowRightIcon } from "@hugocxl/icons/react/arrow-right";
import { CopyIcon } from "@hugocxl/icons/react/copy";
import { CopyCheckIcon } from "@hugocxl/icons/react/copy-check";
import { Button, IconButton } from "./actions.js";
import { arrow, cx, flag, useCopy } from "./utils.js";

export type TitleProps = Omit<ComponentPropsWithoutRef<"hgroup">, "children"> & {
  children: ReactNode;
  byline?: ReactNode;
};

/** The name of the page in serif ink, with an optional byline as the muted serif lead. */
export function Title({ children, byline, className, ...props }: TitleProps) {
  return (
    <hgroup {...props} className={cx("dsc-title", className)}>
      <h1>{children}</h1>
      {byline && <p>{byline}</p>}
    </hgroup>
  );
}

/** An action of the hero: a link when it has an href, a button otherwise. */
export type HeroAction = { label: ReactNode; href?: string; onClick?: MouseEventHandler<HTMLElement> };

export type HeroProps = Omit<ComponentPropsWithoutRef<"section">, "children"> & {
  /** A small mono index or product name above the headline, such as "01 · Stack". */
  eyebrow?: ReactNode;
  /** One headline sentence at display size, in serif. */
  children: ReactNode;
  /** The last words of the headline, in muted grey. */
  accent?: ReactNode;
  /** End the headline with a muted period. */
  period?: boolean;
  /** One muted sans sentence under the hairline, on the left. Emphasis in it shows in ink. */
  subhead?: ReactNode;
  /** A command chip on the right of the row, such as "pnpm add @hugocxl/components". */
  command?: string | CommandProps;
  /** The primary button, with a trailing "→". */
  primary?: HeroAction;
  /** The secondary go-link, underlined with a trailing "→". */
  secondary?: HeroAction;
};

function Headline({ children, accent, period, className, ...props }: ComponentPropsWithoutRef<"h1"> & { accent?: ReactNode; period?: boolean }) {
  return (
    <h1 {...props} className={cx("dsc-hero-headline", className)}>
      {children}
      {accent && (
        <>
          {" "}
          <span className="dsc-accent">{accent}</span>
        </>
      )}
      {period && <span className="dsc-hero-period">.</span>}
    </h1>
  );
}

/**
 * Opens a home page: an optional mono eyebrow, a huge serif headline (with an optional muted
 * period), a full-width hairline, then a row with the muted subhead on the left and the command
 * chip and the actions on the right.
 */
export function Hero({ eyebrow, children, accent, period, subhead, command, primary, secondary, className, ...props }: HeroProps) {
  const chip = command === undefined ? null : typeof command === "string" ? <Command command={command} /> : <Command {...command} />;
  const actions = chip || primary || secondary;
  return (
    <section {...props} className={cx("dsc-hero", className)}>
      {eyebrow && <p className="dsc-eyebrow">{eyebrow}</p>}
      <Headline accent={accent} period={period}>
        {children}
      </Headline>
      {(subhead || actions) && (
        <div className="dsc-hero-foot">
          {subhead && <p className="dsc-hero-subhead">{subhead}</p>}
          {actions && (
            <div className="dsc-actions">
              {chip}
              {primary && (
                <Button href={primary.href} onClick={primary.onClick} arrow>
                  {primary.label}
                </Button>
              )}
              {secondary &&
                (secondary.href !== undefined ? (
                  <a className="dsc-more" href={secondary.href} onClick={secondary.onClick}>
                    {secondary.label}
                    {arrow()}
                  </a>
                ) : (
                  <button type="button" className="dsc-more" onClick={secondary.onClick}>
                    {secondary.label}
                    {arrow()}
                  </button>
                ))}
            </div>
          )}
        </div>
      )}
    </section>
  );
}

/** @deprecated Use `Hero`. */
export type StatementProps = ComponentPropsWithoutRef<"h1"> & {
  /** The last two or three words, in muted grey. */
  accent?: ReactNode;
};

/** @deprecated The statement became the hero in design system 0.3. This renders the hero's headline alone; use `Hero`. */
export function Statement(props: StatementProps) {
  return <Headline {...props} />;
}

export type MetaProps = Omit<ComponentPropsWithoutRef<"ul">, "children"> & {
  /** One to three labels: status first, then version or date. */
  items: ReactNode[];
};

/** One to three small muted mono labels under the title, separated by middle dots. */
export function Meta({ items, className, ...props }: MetaProps) {
  return (
    <ul {...props} className={cx("dsc-meta", className)}>
      {items.map((item, index) => (
        <li key={index}>{item}</li>
      ))}
    </ul>
  );
}

export type SectionProps = ComponentPropsWithoutRef<"section"> & {
  /** Leave empty for the lead section. */
  heading?: ReactNode;
};

/** A serif heading followed by muted reading text, lists, code or a table. */
export function Section({ heading, className, children, ...props }: SectionProps) {
  return (
    <section {...props} className={cx("dsc-section", className)}>
      {heading && <h2>{heading}</h2>}
      {children}
    </section>
  );
}

/** A 1px hairline between groups. */
export function Divider({ className, ...props }: ComponentPropsWithoutRef<"hr">) {
  return <hr {...props} className={cx("dsc-divider", className)} />;
}

export type CodeBlockProps = Omit<ComponentPropsWithoutRef<"div">, "children"> & {
  /** The exact text that is shown and copied. */
  code: string;
  /** A file name or language, in mono above the code. */
  label?: ReactNode;
  /** Hide the copy button. */
  copyable?: boolean;
  /** The copy button's words, such as "Copy the command". Defaults to "Copy". */
  copyLabel?: string;
  /** Start every line with a faint prompt, such as "$", for shell commands. The prompt is not copied. */
  prompt?: string | boolean;
};

/** Code or commands on a square surface, in mono, with a mono "Copy" text button and its icon. */
export function CodeBlock({ code, label, copyable = true, copyLabel = "Copy", prompt, className, ...props }: CodeBlockProps) {
  const [state, copy] = useCopy(code);
  const sign = prompt === true ? "$" : prompt || "";
  return (
    <div {...props} className={cx("dsc-code", className)}>
      {label && <span className="dsc-code-label">{label}</span>}
      <pre tabIndex={0}>
        <code>
          {sign
            ? code.split("\n").map((line, index) => (
                <span key={index}>
                  {index > 0 && "\n"}
                  <span className="dsc-code-prompt" aria-hidden="true">
                    {sign}{" "}
                  </span>
                  {line}
                </span>
              ))
            : code}
        </code>
      </pre>
      {copyable && (
        <button type="button" className="dsc-code-copy" onClick={copy} data-copied={flag(state === "copied")} aria-live="polite">
          {state === "copied" ? <CopyCheckIcon className="dsc-icon" /> : <CopyIcon className="dsc-icon" />}
          {state === "copied" ? "Copied" : state === "failed" ? "Select to copy" : copyLabel}
        </button>
      )}
    </div>
  );
}

export type CommandProps = Omit<ComponentPropsWithoutRef<"div">, "children"> & {
  /** The exact command that is shown and copied. */
  command: string;
  /** The faint sign before the command. Defaults to "$"; false hides it. */
  prompt?: string | false;
  /** The blinking block caret after the command. Defaults to true; still under reduced motion. */
  caret?: boolean;
  /** Show the icon-only copy button. Defaults to true. */
  copyable?: boolean;
  /** The copy button's accessible name. */
  copyLabel?: string;
  /** md 40px (the default), sm 32px. */
  size?: "sm" | "md";
};

/**
 * One shell command in a square chip with a 1px edge: the faint "$", the command in mono ink, a
 * blinking block caret and an icon button that copies it.
 */
export function Command({ command, prompt = "$", caret = true, copyable = true, copyLabel = "Copy the command", size = "md", className, ...props }: CommandProps) {
  const [state, copy] = useCopy(command);
  return (
    <div {...props} className={cx("dsc-command", className)} data-size={size === "md" ? undefined : size}>
      {prompt !== false && (
        <span className="dsc-command-prompt" aria-hidden="true">
          {prompt}
        </span>
      )}
      <code className="dsc-command-text">{command}</code>
      {caret && <span className="dsc-command-caret" aria-hidden="true" />}
      {copyable && (
        <button type="button" className="dsc-command-copy" onClick={copy} data-copied={flag(state === "copied")} aria-label={state === "copied" ? "Copied" : copyLabel} title={copyLabel}>
          {state === "copied" ? <CopyCheckIcon className="dsc-icon" /> : <CopyIcon className="dsc-icon" />}
        </button>
      )}
      {copyable && (
        <span className="dsc-visually-hidden" aria-live="polite">
          {state === "copied" ? "Copied" : state === "failed" ? "Select the command to copy it" : ""}
        </span>
      )}
    </div>
  );
}

export type ListItem = {
  key?: string;
  /** A date, a version or a short kind. */
  label?: ReactNode;
  title: ReactNode;
  description?: ReactNode;
  /** A value or a status at the end of the row. */
  trailing?: ReactNode;
  /** Makes the whole row a link. */
  href?: string;
  /** Makes the whole row a button. */
  onClick?: () => void;
};

export type ListProps = Omit<ComponentPropsWithoutRef<"ul">, "children"> & {
  items: ListItem[];
  density?: "regular" | "compact";
};

/** Rows between hairlines that people scan: a mono label, the title in ink, a muted line and a "→" when the row goes somewhere. */
export function List({ items, density = "regular", className, ...props }: ListProps) {
  const labels = items.some((item) => item.label !== undefined);
  return (
    <ul {...props} className={cx("dsc-list", className)} data-labels={flag(labels)} data-density={density}>
      {items.map((item, index) => {
        const action = item.href !== undefined || item.onClick !== undefined;
        const row = (
          <div className="dsc-list-row">
            {labels && <span className="dsc-list-label">{item.label}</span>}
            <div>
              <h3 className="dsc-list-title">{item.title}</h3>
              {item.description && <p className="dsc-list-description">{item.description}</p>}
            </div>
            {(item.trailing || action) && (
              <span className="dsc-list-trailing">
                {item.trailing}
                {action && arrow()}
              </span>
            )}
          </div>
        );
        return (
          <li key={item.key ?? index}>
            {item.href !== undefined ? (
              <a className="dsc-list-action" href={item.href}>
                {row}
              </a>
            ) : item.onClick ? (
              <button type="button" className="dsc-list-action" onClick={item.onClick}>
                {row}
              </button>
            ) : (
              row
            )}
          </li>
        );
      })}
    </ul>
  );
}

export type TableColumn = { label: ReactNode; align?: "start" | "end" };

export type TableProps = Omit<ComponentPropsWithoutRef<"table">, "children"> & {
  columns: TableColumn[];
  /** The first cell of each row is its header. */
  rows: ReactNode[][];
  /** Read by assistive technology. */
  caption?: ReactNode;
};

/** Rows and columns of data on hairlines, with mono numbers in end-aligned columns. */
export function Table({ columns, rows, caption, className, ...props }: TableProps) {
  return (
    <div className="dsc-table-scroll">
      <table {...props} className={cx("dsc-table", className)}>
        {caption && <caption className="dsc-visually-hidden">{caption}</caption>}
        <thead>
          <tr>
            {columns.map((column, index) => (
              <th key={index} scope="col" data-align={column.align}>
                {column.label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, rowIndex) => (
            <tr key={rowIndex}>
              {row.map((cell, index) =>
                index === 0 ? (
                  <th key={index} scope="row" data-align={columns[index]?.align}>
                    {cell}
                  </th>
                ) : (
                  <td key={index} data-align={columns[index]?.align}>
                    {cell}
                  </td>
                ),
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export type FigureProps = Omit<ComponentPropsWithoutRef<"figure">, "children"> & {
  /** A vector from @hugocxl/vectors/react, or an <img> with alt text. */
  children: ReactNode;
  /** Written “Fig. 01 / Name”, in small mono. */
  caption?: ReactNode;
  /** Extend past the reading column. */
  wide?: boolean;
  /** Only when the figure cycles. */
  pager?: { onPrevious: () => void; onNext: () => void };
};

/** One vector or screenshot on a square surface at 3:2 with a 1px rule, and a mono caption. */
export function Figure({ children, caption, wide = true, pager, className, ...props }: FigureProps) {
  return (
    <figure {...props} className={cx("dsc-figure", wide && "dsc-wide", className)}>
      <div className="dsc-media">{children}</div>
      {(caption || pager) && (
        <figcaption className="dsc-caption">
          <span>{caption}</span>
          {pager && (
            <span className="dsc-pager">
              <IconButton variant="ghost" label="Previous" icon={<ArrowLeftIcon />} onClick={pager.onPrevious} />
              <IconButton variant="ghost" label="Next" icon={<ArrowRightIcon />} onClick={pager.onNext} />
            </span>
          )}
        </figcaption>
      )}
    </figure>
  );
}

export type FigureGridItem = { label?: ReactNode; media: ReactNode; title: ReactNode; text?: ReactNode };

export type FigureGridProps = Omit<ComponentPropsWithoutRef<"ul">, "children"> & {
  /** Two to four. */
  items: FigureGridItem[];
  wide?: boolean;
};

/** Two to four vectors side by side in cells with shared hairlines: a mono label, the figure, a serif name and a muted line. */
export function FigureGrid({ items, wide = true, className, style, ...props }: FigureGridProps) {
  return (
    <ul {...props} className={cx("dsc-grid", wide && "dsc-wide", className)} style={{ ["--dsc-cols" as string]: items.length, ...style }}>
      {items.map((item, index) => (
        <li key={index}>
          <span className="dsc-grid-label">{item.label ?? `Fig 0.${index + 1}`}</span>
          <div className="dsc-grid-media">{item.media}</div>
          <h3>{item.title}</h3>
          {item.text && <p>{item.text}</p>}
        </li>
      ))}
    </ul>
  );
}
