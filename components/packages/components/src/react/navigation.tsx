import {
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type ComponentPropsWithoutRef,
  type KeyboardEvent,
  type ReactNode,
} from "react";
import { ChevronDownIcon } from "@hugocxl/icons/react/chevron-down";
import { ChevronLeftIcon } from "@hugocxl/icons/react/chevron-left";
import { ChevronRightIcon } from "@hugocxl/icons/react/chevron-right";
import { CornerDownLeftIcon } from "@hugocxl/icons/react/corner-down-left";
import { SearchIcon } from "@hugocxl/icons/react/search";
import { cx, flag, renderIcon } from "./utils.js";

/* ─── Subnav ─────────────────────────────────────────────────────────── */

export type SubnavLink = { label: ReactNode; href: string; current?: boolean };

export type SubnavProps = Omit<ComponentPropsWithoutRef<"nav">, "children"> & {
  /** The library or product name, in ink. Links home. */
  name: ReactNode;
  href?: string;
  /** Its pages, at the end of the bar. */
  links?: SubnavLink[];
  /** Mark the name as the current page. */
  current?: boolean;
};

/** A product's own pages on a second bar under the masthead: its serif name, then its pages, muted. */
export function Subnav({ name, href = "./", links = [], current, className, ...props }: SubnavProps) {
  return (
    <nav aria-label={typeof name === "string" ? name : "Section"} {...props} className={cx("dsc-subnav", className)}>
      <a href={href} aria-current={current ? "page" : undefined}>
        {name}
      </a>
      {links.map((link, index) => (
        <a key={`${index}-${link.href}`} href={link.href} aria-current={link.current ? "page" : undefined}>
          {link.label}
        </a>
      ))}
    </nav>
  );
}

/* ─── Breadcrumb ─────────────────────────────────────────────────────── */

export type BreadcrumbItem = { label: ReactNode; href?: string };

export type BreadcrumbProps = Omit<ComponentPropsWithoutRef<"nav">, "children"> & { items: BreadcrumbItem[] };

/** Where this page sits: each parent as a muted link between mono slashes, the page itself in ink. */
export function Breadcrumb({ items, className, ...props }: BreadcrumbProps) {
  return (
    <nav aria-label="Breadcrumb" {...props} className={cx("dsc-breadcrumb", className)}>
      <ol>
        {items.map((item, index) => {
          const last = index === items.length - 1;
          return (
            <li key={index}>
              {last || !item.href ? <span aria-current={last ? "page" : undefined}>{item.label}</span> : <a href={item.href}>{item.label}</a>}
              {!last && (
                <span className="dsc-breadcrumb-sep" aria-hidden="true">
                  /
                </span>
              )}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

/* ─── Pagination ─────────────────────────────────────────────────────── */

export type PaginationProps = Omit<ComponentPropsWithoutRef<"nav">, "children" | "onChange"> & {
  /** 1-based. */
  page: number;
  pages: number;
  onPageChange: (page: number) => void;
  /** Pages shown on each side of the current one. */
  siblings?: number;
};

function pageList(page: number, pages: number, siblings: number): (number | "gap")[] {
  const set = new Set([1, pages]);
  for (let p = page - siblings; p <= page + siblings; p++) if (p >= 1 && p <= pages) set.add(p);
  const sorted = [...set].sort((a, b) => a - b);
  const out: (number | "gap")[] = [];
  sorted.forEach((p, i) => {
    if (i > 0 && p - sorted[i - 1] > 1) out.push(p - sorted[i - 1] === 2 ? p - 1 : "gap");
    out.push(p);
  });
  return out;
}

/** Steps through numbered pages: previous, the pages around the current one, next. */
export function Pagination({ page, pages, onPageChange, siblings = 1, className, ...props }: PaginationProps) {
  const go = (to: number) => onPageChange(Math.min(pages, Math.max(1, to)));
  return (
    <nav aria-label="Pagination" {...props} className={cx("dsc-pagination", className)}>
      <button type="button" aria-label="Previous page" disabled={page <= 1} onClick={() => go(page - 1)}>
        <ChevronLeftIcon className="dsc-icon" />
      </button>
      {pageList(page, pages, siblings).map((item, index) =>
        item === "gap" ? (
          <span key={`gap-${index}`} className="dsc-pagination-gap" aria-hidden="true">
            …
          </span>
        ) : (
          <button key={item} type="button" aria-current={item === page ? "page" : undefined} aria-label={`Page ${item}`} onClick={() => go(item)}>
            {item}
          </button>
        ),
      )}
      <button type="button" aria-label="Next page" disabled={page >= pages} onClick={() => go(page + 1)}>
        <ChevronRightIcon className="dsc-icon" />
      </button>
    </nav>
  );
}

/* ─── Tabs ───────────────────────────────────────────────────────────── */

export type TabItem = { value: string; label: ReactNode; icon?: ReactNode; content: ReactNode; disabled?: boolean };

export type TabsProps = {
  items: TabItem[];
  value?: string;
  defaultValue?: string;
  onValueChange?: (value: string) => void;
  /** Names the tab list for screen readers. */
  label: string;
  /** line underlines the current tab in ink on a hairline; pill sets the tabs in square bordered cells; box frames the cells and the panel in one hairline box. */
  variant?: "line" | "pill" | "box";
  /** vertical puts the tabs in a column beside the panel. */
  orientation?: "horizontal" | "vertical";
  className?: string;
};

/** Switches between views of the same thing in one place. Arrow keys move between tabs. */
export function Tabs({ items, value, defaultValue, onValueChange, label, variant = "line", orientation = "horizontal", className }: TabsProps) {
  const id = useId();
  const [inner, setInner] = useState(defaultValue ?? items[0]?.value);
  const current = value ?? inner;
  const refs = useRef<(HTMLButtonElement | null)[]>([]);
  const select = (next: string) => {
    if (value === undefined) setInner(next);
    onValueChange?.(next);
  };
  const enabled = items.map((item, index) => (item.disabled ? -1 : index)).filter((index) => index >= 0);
  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    const at = items.findIndex((item) => item.value === current);
    const position = enabled.indexOf(at);
    const [next, previous] = orientation === "vertical" ? ["ArrowDown", "ArrowUp"] : ["ArrowRight", "ArrowLeft"];
    const keys: Record<string, number> = { [next]: position + 1, [previous]: position - 1, Home: 0, End: enabled.length - 1 };
    if (!(event.key in keys)) return;
    event.preventDefault();
    const target = enabled[(keys[event.key] + enabled.length) % enabled.length];
    select(items[target].value);
    refs.current[target]?.focus();
  };
  return (
    <div className={cx("dsc-tabs", className)} data-variant={variant} data-orientation={orientation}>
      <div className="dsc-tabs-list" role="tablist" aria-label={label} aria-orientation={orientation} onKeyDown={onKeyDown}>
        {items.map((item, index) => {
          const selected = item.value === current;
          return (
            <button
              key={item.value}
              ref={(node) => {
                refs.current[index] = node;
              }}
              type="button"
              role="tab"
              id={`${id}-tab-${item.value}`}
              aria-selected={selected}
              aria-controls={`${id}-panel-${item.value}`}
              tabIndex={selected ? 0 : -1}
              disabled={item.disabled}
              onClick={() => select(item.value)}
            >
              {renderIcon(item.icon)}
              {item.label}
            </button>
          );
        })}
      </div>
      {items.map((item) =>
        item.value === current ? (
          <div key={item.value} className="dsc-tabs-panel" role="tabpanel" id={`${id}-panel-${item.value}`} aria-labelledby={`${id}-tab-${item.value}`} tabIndex={0}>
            {item.content}
          </div>
        ) : null,
      )}
    </div>
  );
}

/* ─── Menu ───────────────────────────────────────────────────────────── */

export type MenuItem =
  | { label: ReactNode; icon?: ReactNode; onSelect?: () => void; href?: string; shortcut?: string; destructive?: boolean; disabled?: boolean }
  | "separator";

export type MenuProps = {
  /** The trigger's words. With `icon` and no label, the trigger is an icon button. */
  label?: ReactNode;
  /** Names an icon-only trigger. */
  ariaLabel?: string;
  icon?: ReactNode;
  items: MenuItem[];
  align?: "start" | "end";
  className?: string;
};

/** Opens a short list of actions from a ghost button or an icon, on a square elevated panel with mono shortcuts. */
export function Menu({ label, ariaLabel, icon, items, align = "start", className }: MenuProps) {
  const [open, setOpen] = useState(false);
  const root = useRef<HTMLDivElement>(null);
  const trigger = useRef<HTMLButtonElement>(null);
  const id = useId();
  const actionable = () => [...(root.current?.querySelectorAll<HTMLElement>("[role=menuitem]:not([aria-disabled=true])") ?? [])];

  useEffect(() => {
    if (!open) return;
    actionable()[0]?.focus();
    const onPointer = (event: PointerEvent) => {
      if (!root.current?.contains(event.target as Node)) setOpen(false);
    };
    document.addEventListener("pointerdown", onPointer);
    return () => document.removeEventListener("pointerdown", onPointer);
  }, [open]);

  const close = () => {
    setOpen(false);
    trigger.current?.focus();
  };
  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    if (event.key === "Escape") return close();
    if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key)) return;
    event.preventDefault();
    const list = actionable();
    const at = list.indexOf(document.activeElement as HTMLElement);
    const next = event.key === "Home" ? 0 : event.key === "End" ? list.length - 1 : (at + (event.key === "ArrowDown" ? 1 : -1) + list.length) % list.length;
    list[next]?.focus();
  };
  const iconOnly = !label && icon;
  return (
    <div ref={root} className={cx("dsc-menu-root", className)} data-open={flag(open)}>
      <button
        ref={trigger}
        type="button"
        className={iconOnly ? "dsc-icon-button" : "dsc-button"}
        data-variant="ghost"
        aria-haspopup="menu"
        aria-expanded={open}
        aria-controls={id}
        aria-label={iconOnly ? ariaLabel : undefined}
        title={iconOnly ? ariaLabel : undefined}
        onClick={() => setOpen(!open)}
        onKeyDown={(event) => {
          if (event.key === "ArrowDown") {
            event.preventDefault();
            setOpen(true);
          }
        }}
      >
        {renderIcon(icon)}
        {label}
        {label && <ChevronDownIcon className="dsc-icon dsc-menu-chevron" />}
      </button>
      {open && (
        <div className="dsc-popover" role="menu" id={id} data-align={align} onKeyDown={onKeyDown}>
          {items.map((item, index) => {
            if (item === "separator") return <div key={index} className="dsc-popover-separator" role="separator" />;
            const content = (
              <>
                {renderIcon(item.icon)}
                <span>{item.label}</span>
                {item.shortcut && <kbd className="dsc-kbd">{item.shortcut}</kbd>}
              </>
            );
            const shared = {
              role: "menuitem",
              tabIndex: -1,
              className: "dsc-popover-item",
              "data-destructive": flag(item.destructive),
              "aria-disabled": item.disabled || undefined,
            };
            return item.href ? (
              <a key={index} {...shared} href={item.disabled ? undefined : item.href} onClick={() => setOpen(false)}>
                {content}
              </a>
            ) : (
              <button
                key={index}
                type="button"
                {...shared}
                onClick={() => {
                  if (item.disabled) return;
                  item.onSelect?.();
                  close();
                }}
              >
                {content}
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}

/* ─── Command menu ───────────────────────────────────────────────────── */

export type CommandItem = { id: string; label: string; group?: string; icon?: ReactNode; hint?: ReactNode; keywords?: string; onSelect: () => void };

export type CommandMenuProps = {
  open: boolean;
  onClose: () => void;
  items: CommandItem[];
  placeholder?: string;
  /** Shown when nothing matches. */
  empty?: ReactNode;
};

/** Finds and runs any action by typing: a search field over grouped results, driven by the keyboard. */
export function CommandMenu({ open, onClose, items, placeholder = "Search for an action", empty = "Nothing matches." }: CommandMenuProps) {
  const dialog = useRef<HTMLDialogElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const [query, setQuery] = useState("");
  const [active, setActive] = useState(0);
  const listId = useId();

  useEffect(() => {
    const node = dialog.current;
    if (!node) return;
    if (open && !node.open) {
      node.showModal();
      setQuery("");
      setActive(0);
      input.current?.focus();
    }
    if (!open && node.open) node.close();
  }, [open]);

  const results = useMemo(() => {
    const words = query.toLowerCase().trim().split(/\s+/).filter(Boolean);
    return items.filter((item) => {
      const text = `${item.label} ${item.group ?? ""} ${item.keywords ?? ""}`.toLowerCase();
      return words.every((word) => text.includes(word));
    });
  }, [items, query]);

  const groups = useMemo(() => {
    const map = new Map<string, { item: CommandItem; index: number }[]>();
    results.forEach((item, index) => {
      const key = item.group ?? "";
      map.set(key, [...(map.get(key) ?? []), { item, index }]);
    });
    return [...map];
  }, [results]);

  const run = (item?: CommandItem) => {
    if (!item) return;
    onClose();
    item.onSelect();
  };
  const onKeyDown = (event: KeyboardEvent<HTMLInputElement>) => {
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      const by = event.key === "ArrowDown" ? 1 : -1;
      setActive((current) => (results.length ? (current + by + results.length) % results.length : 0));
    } else if (event.key === "Enter") {
      event.preventDefault();
      run(results[active]);
    }
  };

  return (
    <dialog
      ref={dialog}
      className="dsc-dialog dsc-command-menu"
      aria-label="Command menu"
      onCancel={(event) => {
        event.preventDefault();
        onClose();
      }}
      onClick={(event) => {
        if (event.target === dialog.current) onClose();
      }}
    >
      <div className="dsc-command-field">
        <SearchIcon className="dsc-icon" />
        <input
          ref={input}
          type="text"
          role="combobox"
          aria-expanded="true"
          aria-controls={listId}
          aria-activedescendant={results[active] ? `${listId}-${results[active].id}` : undefined}
          aria-label={placeholder}
          placeholder={placeholder}
          value={query}
          autoComplete="off"
          spellCheck={false}
          onChange={(event) => {
            setQuery(event.target.value);
            setActive(0);
          }}
          onKeyDown={onKeyDown}
        />
        <kbd className="dsc-kbd">Esc</kbd>
      </div>
      <div className="dsc-command-list" role="listbox" id={listId} aria-label="Results">
        {results.length === 0 && <p className="dsc-command-empty">{empty}</p>}
        {groups.map(([group, entries]) => (
          <div key={group} role="group" aria-label={group || undefined}>
            {group && <p className="dsc-command-group">{group}</p>}
            {entries.map(({ item, index }) => (
              <div
                key={item.id}
                id={`${listId}-${item.id}`}
                role="option"
                aria-selected={index === active}
                className="dsc-popover-item"
                data-active={flag(index === active)}
                onPointerMove={() => setActive(index)}
                onClick={() => run(item)}
              >
                {renderIcon(item.icon)}
                <span>{item.label}</span>
                {item.hint && <span className="dsc-command-hint">{item.hint}</span>}
                {index === active && <CornerDownLeftIcon className="dsc-icon dsc-command-enter" />}
              </div>
            ))}
          </div>
        ))}
      </div>
    </dialog>
  );
}

/* ─── Sidebar ────────────────────────────────────────────────────────── */

export type SidebarItem = {
  label: ReactNode;
  href?: string;
  onSelect?: () => void;
  icon?: ReactNode;
  /** A count or a short word at the end, such as unread items. */
  badge?: ReactNode;
  current?: boolean;
  /** Nested items, shown under it while it is open. */
  items?: SidebarItem[];
  defaultOpen?: boolean;
};
export type SidebarSection = { title?: ReactNode; items: SidebarItem[] };

export type SidebarProps = Omit<ComponentPropsWithoutRef<"nav">, "children"> & {
  /** Names the navigation for assistive technology. */
  label: string;
  sections: SidebarSection[];
  /** The product or workspace at the top. */
  header?: ReactNode;
  /** The account or settings at the bottom. */
  footer?: ReactNode;
  /** Icons only, with each label as a tooltip. */
  collapsed?: boolean;
};

function SidebarRow({ item, collapsed, depth }: { item: SidebarItem; collapsed?: boolean; depth: number }) {
  const [open, setOpen] = useState(item.defaultOpen ?? !!item.items?.some((child) => child.current));
  const id = useId();
  const content = (
    <>
      {renderIcon(item.icon)}
      <span className="dsc-sidebar-label">{item.label}</span>
      {item.badge !== undefined && <span className="dsc-sidebar-badge">{item.badge}</span>}
    </>
  );
  const title = collapsed && typeof item.label === "string" ? item.label : undefined;
  return (
    <li>
      {item.items ? (
        <button type="button" className="dsc-sidebar-item" aria-expanded={open} aria-controls={id} title={title} onClick={() => setOpen(!open)}>
          {content}
          <ChevronDownIcon className="dsc-icon dsc-sidebar-chevron" />
        </button>
      ) : item.href !== undefined ? (
        <a className="dsc-sidebar-item" href={item.href} aria-current={item.current ? "page" : undefined} title={title}>
          {content}
        </a>
      ) : (
        <button type="button" className="dsc-sidebar-item" aria-current={item.current ? "page" : undefined} title={title} onClick={item.onSelect}>
          {content}
        </button>
      )}
      {item.items && open && !collapsed && (
        <ul id={id} className="dsc-sidebar-list" data-depth={depth + 1}>
          {item.items.map((child, index) => (
            <SidebarRow key={index} item={child} depth={depth + 1} />
          ))}
        </ul>
      )}
    </li>
  );
}

/** An app's main navigation in a column: mono section titles, destinations, nested groups, counts; the current one in ink on a yellow tick. */
export function Sidebar({ label, sections, header, footer, collapsed, className, ...props }: SidebarProps) {
  return (
    <nav {...props} className={cx("dsc-sidebar", className)} aria-label={label} data-collapsed={collapsed ? "" : undefined}>
      {header && <div className="dsc-sidebar-header">{header}</div>}
      <div className="dsc-sidebar-body">
        {sections.map((section, index) => (
          <div className="dsc-sidebar-section" key={index}>
            {section.title && !collapsed && <p className="dsc-sidebar-title">{section.title}</p>}
            <ul className="dsc-sidebar-list" data-depth={0}>
              {section.items.map((item, i) => (
                <SidebarRow key={i} item={item} collapsed={collapsed} depth={0} />
              ))}
            </ul>
          </div>
        ))}
      </div>
      {footer && <div className="dsc-sidebar-footer">{footer}</div>}
    </nav>
  );
}

/* ─── PageIndicator ──────────────────────────────────────────────────── */

export type PageIndicatorProps = {
  /** How many pages. */
  count: number;
  /** The current page, from 0. */
  value: number;
  /** Makes each dot a button that goes to its page. */
  onValueChange?: (page: number) => void;
  /** Names what is paged, such as "Slides". */
  label?: string;
  className?: string;
};

/** Dots for the pages of a carousel or onboarding, the current one a short ink bar. */
export function PageIndicator({ count, value, onValueChange, label = "Pages", className }: PageIndicatorProps) {
  if (!onValueChange) {
    return (
      <div className={cx("dsc-page-indicator", className)} role="img" aria-label={`${label}: ${value + 1} of ${count}`}>
        {Array.from({ length: count }, (_, i) => (
          <span key={i} className="dsc-page-dot" data-current={i === value ? "" : undefined} />
        ))}
      </div>
    );
  }
  return (
    <div className={cx("dsc-page-indicator", className)} role="group" aria-label={label}>
      {Array.from({ length: count }, (_, i) => (
        <button key={i} type="button" className="dsc-page-dot" data-current={i === value ? "" : undefined} aria-label={`${i + 1} of ${count}`} aria-current={i === value ? "step" : undefined} onClick={() => onValueChange(i)} />
      ))}
    </div>
  );
}
