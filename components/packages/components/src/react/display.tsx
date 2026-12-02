import { useState, type ComponentPropsWithoutRef, type CSSProperties, type ReactNode } from "react";
import { CheckIcon } from "@hugocxl/icons/react/check";
import { CloseIcon } from "@hugocxl/icons/react/close";
import type { StatusTone } from "./feedback.js";
import { cx, flag, renderIcon } from "./utils.js";

/* ─── Badge ──────────────────────────────────────────────────────────── */

export type BadgeProps = Omit<ComponentPropsWithoutRef<"span">, "children"> & {
  children: ReactNode;
  /** A status dot before the words, in the tone's color. */
  tone?: StatusTone;
  icon?: ReactNode;
  /** Shows a remove button, for filter chips. */
  onRemove?: () => void;
  removeLabel?: string;
  /** outline is a square hairline box; secondary is a quiet fill; solid is ink, for a count that must be seen; plain is a dot tag with no frame. */
  variant?: "outline" | "secondary" | "solid" | "plain";
  /** sm 20px, md 24px (the default). */
  size?: "sm" | "md";
};

/** A short label in a square hairline box, or a dot tag: a kind, a count, a filter. Color only ever on its dot. */
export function Badge({ children, tone, icon, onRemove, removeLabel, variant = "outline", size = "md", className, ...props }: BadgeProps) {
  return (
    <span {...props} className={cx("dsc-badge", className)} data-tone={tone} data-variant={variant === "outline" ? undefined : variant} data-size={size === "md" ? undefined : size}>
      {tone && <span className="dsc-status-dot" aria-hidden="true" />}
      {renderIcon(icon)}
      {children}
      {onRemove && (
        <button type="button" className="dsc-badge-remove" aria-label={removeLabel ?? `Remove ${typeof children === "string" ? children : ""}`.trim()} onClick={onRemove}>
          <CloseIcon className="dsc-icon" />
        </button>
      )}
    </span>
  );
}

/* ─── Kbd ────────────────────────────────────────────────────────────── */

export type KbdProps = Omit<ComponentPropsWithoutRef<"kbd">, "children"> & {
  /** One key, or several pressed together. */
  keys: string | string[];
};

/** A key or a shortcut, each key a small square mono cap. */
export function Kbd({ keys, className, ...props }: KbdProps) {
  const list = Array.isArray(keys) ? keys : [keys];
  if (list.length === 1) {
    return (
      <kbd {...props} className={cx("dsc-kbd", className)}>
        {list[0]}
      </kbd>
    );
  }
  return (
    <kbd {...props} className={cx("dsc-kbd-group", className)}>
      {list.map((key, index) => (
        <kbd key={index} className="dsc-kbd">
          {key}
        </kbd>
      ))}
    </kbd>
  );
}

/* ─── Avatar ─────────────────────────────────────────────────────────── */

export type AvatarProps = Omit<ComponentPropsWithoutRef<"span">, "children"> & {
  /** The person's name: the alt text, and the initials when there is no image. */
  name: string;
  src?: string;
  /** xs 24px, sm 28px, md 36px (the default), lg 56px, xl 72px. small, regular and large still work. */
  size?: "xs" | "sm" | "md" | "lg" | "xl" | "small" | "regular" | "large";
  /** A status dot on the corner. */
  status?: StatusTone;
};

const initials = (name: string) =>
  name
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0]!.toUpperCase())
    .join("");

/** A person: their photo, or their initials on the surface. Never a stock or generated face. */
const avatarSize = (size: AvatarProps["size"]) => ({ small: "sm", regular: "md", large: "lg" } as Record<string, string>)[size ?? "md"] ?? size;

export function Avatar({ name, src, size = "md", status, className, ...props }: AvatarProps) {
  const [failed, setFailed] = useState(false);
  return (
    <span {...props} className={cx("dsc-avatar", className)} data-size={avatarSize(size)} role="img" aria-label={name} title={name}>
      {src && !failed ? <img src={src} alt="" onError={() => setFailed(true)} /> : <span aria-hidden="true">{initials(name)}</span>}
      {status && <span className="dsc-avatar-status" data-tone={status} aria-hidden="true" />}
    </span>
  );
}

export type AvatarGroupProps = Omit<ComponentPropsWithoutRef<"span">, "children"> & {
  people: { name: string; src?: string }[];
  /** How many to show before "+N". */
  max?: number;
  size?: AvatarProps["size"];
};

/** A few people overlapping, then how many more. */
export function AvatarGroup({ people, max = 4, size = "md", className, ...props }: AvatarGroupProps) {
  const shown = people.slice(0, max);
  const rest = people.length - shown.length;
  return (
    <span {...props} className={cx("dsc-avatar-group", className)} role="group" aria-label={`${people.length} people`}>
      {shown.map((person, index) => (
        <Avatar key={index} name={person.name} src={person.src} size={size} />
      ))}
      {rest > 0 && (
        <span className="dsc-avatar" data-size={avatarSize(size)} data-more="" role="img" aria-label={`${rest} more`}>
          <span aria-hidden="true">+{rest}</span>
        </span>
      )}
    </span>
  );
}

/* ─── Card ───────────────────────────────────────────────────────────── */

export type CardProps = Omit<ComponentPropsWithoutRef<"article">, "title"> & {
  /** A muted label at the top, such as a file name or a category. */
  label?: ReactNode;
  /** Trailing label at the top. */
  meta?: ReactNode;
  title?: ReactNode;
  description?: ReactNode;
  /** Makes the whole card a link. */
  href?: string;
  /** Buttons or links at the bottom. */
  footer?: ReactNode;
  /** surface sits a hair below the canvas in a hairline frame; outline is the frame alone; raised is the elevated surface, for cards over other content. */
  variant?: "surface" | "outline" | "raised";
  /** An image or vector that runs edge to edge across the top. */
  media?: ReactNode;
  /** One icon button or menu in the top end corner, such as More. */
  action?: ReactNode;
  /** sm tightens the padding, for dense grids. */
  size?: "sm" | "md";
};

/** A self-contained group in a hairline frame: a tiny label, content, a serif name and one muted line. */
export function Card({ label, meta, title, description, href, footer, variant = "surface", media, action, size = "md", className, children, ...props }: CardProps) {
  return (
    <article {...props} className={cx("dsc-card", className)} data-variant={variant} data-link={flag(href)} data-size={size === "md" ? undefined : size}>
      {media && <div className="dsc-card-media">{media}</div>}
      {action && <span className="dsc-card-action">{action}</span>}
      {(label || meta) && (
        <div className="dsc-card-head">
          <span>{label}</span>
          <span>{meta}</span>
        </div>
      )}
      {children && <div className="dsc-card-body">{children}</div>}
      {(title || description) && (
        <div className="dsc-card-copy">
          {title && <h3>{href ? <a href={href}>{title}</a> : title}</h3>}
          {description && <p>{description}</p>}
        </div>
      )}
      {footer && <div className="dsc-card-footer">{footer}</div>}
    </article>
  );
}

/* ─── Stats ──────────────────────────────────────────────────────────── */

export type StatItem = { value: ReactNode; label: ReactNode; trend?: { tone: StatusTone; label: ReactNode } };

export type StatsProps = Omit<ComponentPropsWithoutRef<"ul">, "children"> & { items: StatItem[] };

/** Figures people check at a glance: a serif number over one muted line, in cells between hairlines. */
export function Stats({ items, className, ...props }: StatsProps) {
  return (
    <ul {...props} className={cx("dsc-stats", className)}>
      {items.map((item, index) => (
        <li key={index}>
          <strong>{item.value}</strong>
          <span>{item.label}</span>
          {item.trend && (
            <span className="dsc-status" data-tone={item.trend.tone} data-appearance="label">
              <span className="dsc-status-dot" aria-hidden="true" />
              {item.trend.label}
            </span>
          )}
        </li>
      ))}
    </ul>
  );
}

/* ─── Spec list ──────────────────────────────────────────────────────── */

export type SpecListProps = Omit<ComponentPropsWithoutRef<"dl">, "children"> & { items: { label: ReactNode; value: ReactNode }[] };

/** Facts people check, as on a product sheet: a muted label beside its value, one per row. */
export function SpecList({ items, className, ...props }: SpecListProps) {
  return (
    <dl {...props} className={cx("dsc-spec-list", className)}>
      {items.map((item, index) => (
        <div key={index}>
          <dt>{item.label}</dt>
          <dd>{item.value}</dd>
        </div>
      ))}
    </dl>
  );
}

/* ─── Timeline ───────────────────────────────────────────────────────── */

export type TimelineItem = { date: ReactNode; datetime?: string; title: ReactNode; description?: ReactNode; tone?: StatusTone };

export type TimelineProps = Omit<ComponentPropsWithoutRef<"ol">, "children"> & { items: TimelineItem[] };

/** What happened, newest first: a date, a dot on a hairline, a title and one muted line. */
export function Timeline({ items, className, ...props }: TimelineProps) {
  return (
    <ol {...props} className={cx("dsc-timeline", className)}>
      {items.map((item, index) => (
        <li key={index} data-tone={item.tone ?? "neutral"}>
          <span className="dsc-timeline-date">{item.datetime ? <time dateTime={item.datetime}>{item.date}</time> : item.date}</span>
          <span className="dsc-timeline-mark" aria-hidden="true" />
          <div>
            <p className="dsc-timeline-title">{item.title}</p>
            {item.description && <p className="dsc-timeline-text">{item.description}</p>}
          </div>
        </li>
      ))}
    </ol>
  );
}

/* ─── Steps ──────────────────────────────────────────────────────────── */

export type StepsProps = Omit<ComponentPropsWithoutRef<"ol">, "children"> & {
  steps: { label: ReactNode; description?: ReactNode }[];
  /** 0-based index of the step in progress. Earlier steps are done. */
  current: number;
  orientation?: "horizontal" | "vertical";
};

/** Where someone is in a task of a few steps: done, current and to do. */
export function Steps({ steps, current, orientation = "horizontal", className, ...props }: StepsProps) {
  return (
    <ol {...props} className={cx("dsc-steps", className)} data-orientation={orientation}>
      {steps.map((step, index) => {
        const state = index < current ? "done" : index === current ? "current" : "todo";
        return (
          <li key={index} data-state={state} aria-current={state === "current" ? "step" : undefined}>
            <span className="dsc-steps-mark">{state === "done" ? <CheckIcon className="dsc-icon" /> : index + 1}</span>
            <span className="dsc-steps-text">
              <span className="dsc-steps-label">{step.label}</span>
              {step.description && <span className="dsc-steps-description">{step.description}</span>}
              <span className="dsc-visually-hidden">{state === "done" ? " (done)" : state === "current" ? " (current)" : ""}</span>
            </span>
          </li>
        );
      })}
    </ol>
  );
}

/* ─── Skeleton and spinner ───────────────────────────────────────────── */

export type SkeletonProps = Omit<ComponentPropsWithoutRef<"span">, "children"> & {
  shape?: "text" | "block" | "circle";
  width?: CSSProperties["width"];
  height?: CSSProperties["height"];
  /** For text: how many lines. */
  lines?: number;
};

/** Holds the place of content that is loading, in its shape, on the surface. */
export function Skeleton({ shape = "text", width, height, lines = 1, className, style, ...props }: SkeletonProps) {
  if (shape === "text" && lines > 1) {
    return (
      <span {...props} className={cx("dsc-skeleton-lines", className)} style={{ width, ...style }} aria-hidden="true">
        {Array.from({ length: lines }, (_, index) => (
          <span key={index} className="dsc-skeleton" data-shape="text" />
        ))}
      </span>
    );
  }
  return <span {...props} className={cx("dsc-skeleton", className)} data-shape={shape} style={{ width, height, ...style }} aria-hidden="true" />;
}

export type SpinnerProps = Omit<ComponentPropsWithoutRef<"span">, "children"> & {
  /** What is loading, for screen readers. */
  label?: string;
  size?: "small" | "regular";
};

/** Says that something is working when its length is unknown: a hairline ring with an ink arc. */
export function Spinner({ label = "Loading", size = "regular", className, ...props }: SpinnerProps) {
  return <span {...props} className={cx("dsc-spinner", className)} data-size={size} role="status" aria-label={label} />;
}

/* ─── Empty state ────────────────────────────────────────────────────── */

export type EmptyStateProps = Omit<ComponentPropsWithoutRef<"div">, "title"> & {
  /** A vector from @hugocxl/vectors/react. */
  vector?: ReactNode;
  title: ReactNode;
  description?: ReactNode;
  /** The action that fills it. */
  action?: ReactNode;
  align?: "start" | "center";
};

/** What a view shows when it has nothing yet: a vector, a title, one sentence and the action that fills it. */
export function EmptyState({ vector, title, description, action, align = "start", className, ...props }: EmptyStateProps) {
  return (
    <div {...props} className={cx("dsc-empty", className)} data-align={align}>
      {vector && <div className="dsc-empty-vector">{vector}</div>}
      <p className="dsc-empty-title">{title}</p>
      {description && <p className="dsc-empty-text">{description}</p>}
      {action && <div className="dsc-empty-action">{action}</div>}
    </div>
  );
}

/* ─── Section head, link list and closer ─────────────────────────────── */

export type SectionHeadProps = Omit<ComponentPropsWithoutRef<"div">, "title"> & {
  /** The index, such as "01 · Approach", in mono in the index column. */
  index?: ReactNode;
  /** The serif headline. */
  title: ReactNode;
  /** The serif lead under it, muted; wrap the phrase that matters in <strong> to set it in ink. */
  description?: ReactNode;
  /** The heading level. Defaults to h2. */
  as?: "h2" | "h3";
};

/** Opens a section on two columns: a mono index, then a serif headline and a muted serif lead. */
export function SectionHead({ index, title, description, as: Heading = "h2", className, ...props }: SectionHeadProps) {
  return (
    <div {...props} className={cx("dsc-section-head", className)}>
      <p className="dsc-section-index">{index}</p>
      <div>
        <Heading>{title}</Heading>
        {description && <p>{description}</p>}
      </div>
    </div>
  );
}

export type LinkListItem = {
  title: ReactNode;
  description?: ReactNode;
  href: string;
  /** The number at the start, such as "3.1". Defaults to 01, 02… */
  label?: ReactNode;
  /** A short tag at the end, after a dot, such as "Always on". */
  tag?: ReactNode;
  /** The tag's dot: muted by default, ink, the yellow signal, or a status tone. */
  tone?: "ink" | "accent" | StatusTone;
};

export type LinkListProps = Omit<ComponentPropsWithoutRef<"ol">, "children"> & {
  items: LinkListItem[];
  /** Number the rows 01, 02… when items carry no label. */
  numbered?: boolean;
  /** Number the rows as a section's points: "3" gives 3.1, 3.2… */
  prefix?: string;
  size?: "regular" | "compact";
};

/** Numbered rows between hairlines: a mono number, a serif name and arrow, one muted line and a tag. */
export function LinkList({ items, numbered = true, prefix, size = "regular", className, ...props }: LinkListProps) {
  return (
    <ol {...props} className={cx("dsc-links", className)} data-size={size}>
      {items.map((item, index) => {
        const number = item.label ?? (prefix ? `${prefix}.${index + 1}` : numbered ? String(index + 1).padStart(2, "0") : null);
        return (
          <li key={index}>
            <a href={item.href}>
              {size === "regular" && <span className="dsc-links-label">{number}</span>}
              <strong>
                {item.title}
                <span className="dsc-links-arrow" aria-hidden="true">
                  →
                </span>
              </strong>
              {item.description ? <small>{item.description}</small> : <span />}
              {item.tag ? (
                <span className="dsc-links-tag" data-tone={item.tone}>
                  <span className="dsc-links-dot" aria-hidden="true" />
                  {item.tag}
                </span>
              ) : null}
            </a>
          </li>
        );
      })}
    </ol>
  );
}

export type CloserProps = Omit<ComponentPropsWithoutRef<"section">, "title"> & {
  index?: ReactNode;
  /** The last line, set huge in serif, with a blinking block caret after it. */
  title: ReactNode;
  description?: ReactNode;
  /** Two to four next steps, as compact rows. */
  links?: LinkListItem[];
  /** Buttons under the description. Never the page's filled button if it already has one. */
  actions?: ReactNode;
  /** A short muted serif line at the bottom start, such as a quote. */
  quote?: ReactNode;
  /** The credit at the bottom end, such as "Built by @hugocxl". */
  credit?: ReactNode;
  /** The blinking caret after the title. Defaults to true; it holds still under reduced motion. */
  caret?: boolean;
};

/** A page's last word before the footer: a huge serif line with a caret, then a quote and a credit. */
export function Closer({ index, title, description, links, actions, quote, credit, caret = true, className, ...props }: CloserProps) {
  return (
    <section {...props} className={cx("dsc-closer", className)}>
      {index && <p className="dsc-section-index">{index}</p>}
      <h2 className="dsc-closer-title">
        {title}
        {caret && <span className="dsc-caret dsc-closer-caret" aria-hidden="true" />}
      </h2>
      {(description || actions) && (
        <div className="dsc-closer-body">
          {description && <p className="dsc-closer-lead">{description}</p>}
          {actions && <div className="dsc-actions">{actions}</div>}
        </div>
      )}
      {links && links.length > 0 && <LinkList items={links} size="compact" />}
      {(quote || credit) && (
        <div className="dsc-closer-foot">
          {quote ? <p className="dsc-closer-quote">{quote}</p> : <span />}
          {credit && <p className="dsc-closer-credit">{credit}</p>}
        </div>
      )}
    </section>
  );
}

/* ─── Swatch ─────────────────────────────────────────────────────────── */

export type SwatchProps = Omit<ComponentPropsWithoutRef<"span">, "color"> & {
  /** Any CSS color, such as a token value "#fafafa" or "var(--ds-ink)". */
  color: string;
  /** The words after the chip: the value or the token's name. Defaults to the color. */
  label?: ReactNode;
};

/** A square color chip with its value in mono, for documenting tokens and palettes. */
export function Swatch({ color, label, className, ...props }: SwatchProps) {
  return (
    <span {...props} className={cx("dsc-swatch", className)}>
      <span className="dsc-swatch-chip" style={{ background: color }} aria-hidden="true" />
      <code>{label ?? color}</code>
    </span>
  );
}
