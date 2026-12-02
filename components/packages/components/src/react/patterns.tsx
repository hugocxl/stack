import {
  Children,
  useCallback,
  useEffect,
  useId,
  useRef,
  useState,
  type CSSProperties,
  type KeyboardEvent,
  type PointerEvent as ReactPointerEvent,
  type ReactNode,
} from "react";
import { CheckIcon } from "@hugocxl/icons/react/check";
import { ChevronLeftIcon } from "@hugocxl/icons/react/chevron-left";
import { ChevronRightIcon } from "@hugocxl/icons/react/chevron-right";
import { CloseIcon } from "@hugocxl/icons/react/close";
import { GripVerticalIcon } from "@hugocxl/icons/react/grip-vertical";
import { MinusIcon } from "@hugocxl/icons/react/minus";
import { PanelLeftIcon } from "@hugocxl/icons/react/panel-left";
import { IconButton } from "./actions.js";
import { PageIndicator } from "./navigation.js";
import { cx, flag, renderIcon } from "./utils.js";

/* ─── Carousel ───────────────────────────────────────────────────────── */

export type CarouselProps = {
  /** Names the carousel, such as "Featured projects". */
  label: string;
  /** One child per slide. */
  children: ReactNode;
  /** Slides visible at once on a wide screen. Phones always show one and a peek of the next. */
  perView?: 1 | 2 | 3 | 4;
  className?: string;
};

/** A row of slides people swipe or step through, with snap points, arrows and page dots. Never auto-plays. */
export function Carousel({ label, children, perView = 1, className }: CarouselProps) {
  const slides = Children.toArray(children);
  const track = useRef<HTMLDivElement>(null);
  const [page, setPage] = useState(0);
  const pages = Math.max(1, slides.length - perView + 1);
  const onScroll = useCallback(() => {
    const node = track.current;
    if (!node) return;
    const width = node.firstElementChild instanceof HTMLElement ? node.firstElementChild.offsetWidth : node.clientWidth;
    setPage(Math.min(pages - 1, Math.round(node.scrollLeft / Math.max(1, width))));
  }, [pages]);
  const go = (index: number) => {
    const node = track.current;
    const slide = node?.children[Math.max(0, Math.min(pages - 1, index))] as HTMLElement | undefined;
    if (node && slide) node.scrollTo({ left: slide.offsetLeft - node.offsetLeft, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  };
  return (
    <section className={cx("dsc-carousel", className)} aria-roledescription="carousel" aria-label={label} style={{ "--dsc-per-view": perView } as CSSProperties}>
      <div ref={track} className="dsc-carousel-track" onScroll={onScroll} tabIndex={0} aria-label={`${label}, scroll horizontally`}>
        {slides.map((slide, index) => (
          <div key={index} className="dsc-carousel-slide" role="group" aria-roledescription="slide" aria-label={`${index + 1} of ${slides.length}`}>
            {slide}
          </div>
        ))}
      </div>
      {pages > 1 && (
        <div className="dsc-carousel-controls">
          <PageIndicator count={pages} value={page} onValueChange={go} label={label} />
          <span className="dsc-carousel-arrows">
            <IconButton size="sm" label="Previous" icon={<ChevronLeftIcon />} disabled={page === 0} onClick={() => go(page - 1)} />
            <IconButton size="sm" label="Next" icon={<ChevronRightIcon />} disabled={page >= pages - 1} onClick={() => go(page + 1)} />
          </span>
        </div>
      )}
    </section>
  );
}

/* ─── Message ────────────────────────────────────────────────────────── */

export type MessageProps = {
  /** in is from someone else, in a hairline frame; out is from the reader, on the raised grey. */
  direction?: "in" | "out";
  children: ReactNode;
  /** Who sent it, shown above the first message of a run. */
  author?: ReactNode;
  /** An Avatar beside incoming messages. */
  avatar?: ReactNode;
  /** When it was sent, or a delivery state such as "Read". */
  meta?: ReactNode;
  className?: string;
};

/** One message in a conversation, in a square box. Stack them in a MessageList. */
export function Message({ direction = "in", children, author, avatar, meta, className }: MessageProps) {
  return (
    <div className={cx("dsc-message", className)} data-direction={direction}>
      {direction === "in" && <span className="dsc-message-avatar">{avatar}</span>}
      <div className="dsc-message-body">
        {author && <p className="dsc-message-author">{author}</p>}
        <div className="dsc-message-bubble">{children}</div>
        {meta && <p className="dsc-message-meta">{meta}</p>}
      </div>
    </div>
  );
}

/** A conversation: messages in order, newest last, announced as they arrive. */
export function MessageList({ label, children, className }: { label: string; children: ReactNode; className?: string }) {
  return (
    <div className={cx("dsc-message-list", className)} role="log" aria-label={label} aria-live="polite">
      {children}
    </div>
  );
}

/* ─── ImageViewer ────────────────────────────────────────────────────── */

export type ViewerImage = { src: string; alt: string; caption?: ReactNode };

export type ImageViewerProps = {
  images: ViewerImage[];
  /** The image shown, from 0. null keeps the viewer closed. */
  index: number | null;
  onIndexChange: (index: number | null) => void;
  className?: string;
};

/** Shows images full screen, one at a time, with arrow keys, swipe and a caption. Escape closes it. */
export function ImageViewer({ images, index, onIndexChange, className }: ImageViewerProps) {
  const ref = useRef<HTMLDialogElement>(null);
  const start = useRef<number | null>(null);
  const titleId = useId();
  const open = index !== null && !!images[index];
  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;
    if (open && !dialog.open) dialog.showModal();
    if (!open && dialog.open) dialog.close();
  }, [open]);
  const go = (step: number) => index !== null && onIndexChange((index + step + images.length) % images.length);
  const image = open ? images[index!] : null;
  return (
    <dialog
      ref={ref}
      className={cx("dsc-image-viewer", className)}
      aria-labelledby={titleId}
      onCancel={(event) => {
        event.preventDefault();
        onIndexChange(null);
      }}
      onKeyDown={(event) => {
        if (event.key === "ArrowRight") go(1);
        if (event.key === "ArrowLeft") go(-1);
      }}
      onPointerDown={(event) => (start.current = event.clientX)}
      onPointerUp={(event) => {
        if (start.current === null) return;
        const dx = event.clientX - start.current;
        start.current = null;
        if (Math.abs(dx) > 60) go(dx < 0 ? 1 : -1);
      }}
    >
      {image && (
        <>
          <div className="dsc-image-viewer-bar">
            <p id={titleId} className="dsc-image-viewer-count">
              {index! + 1} of {images.length}
            </p>
            <IconButton variant="ghost" label="Close" icon={<CloseIcon />} onClick={() => onIndexChange(null)} />
          </div>
          <figure className="dsc-image-viewer-figure">
            <img src={image.src} alt={image.alt} draggable={false} />
            {image.caption && <figcaption>{image.caption}</figcaption>}
          </figure>
          {images.length > 1 && (
            <>
              <IconButton className="dsc-image-viewer-prev" variant="secondary" label="Previous image" icon={<ChevronLeftIcon />} onClick={() => go(-1)} />
              <IconButton className="dsc-image-viewer-next" variant="secondary" label="Next image" icon={<ChevronRightIcon />} onClick={() => go(1)} />
            </>
          )}
        </>
      )}
    </dialog>
  );
}

/* ─── AppShell ───────────────────────────────────────────────────────── */

export type AppShellProps = {
  /** A Sidebar. On a phone it becomes a sheet behind the menu button. */
  sidebar: ReactNode;
  /** The bar above the content: a title, search, actions. */
  header?: ReactNode;
  children: ReactNode;
  /** Start with the sidebar as icons only. */
  defaultCollapsed?: boolean;
  className?: string;
};

/** The frame of an app: a sidebar, a header bar and the content, divided by hairlines. */
export function AppShell({ sidebar, header, children, defaultCollapsed, className }: AppShellProps) {
  const [collapsed, setCollapsed] = useState(!!defaultCollapsed);
  const [drawer, setDrawer] = useState(false);
  return (
    <div className={cx("dsc-app-shell", className)} data-collapsed={flag(collapsed)} data-drawer={flag(drawer)}>
      <aside className="dsc-app-shell-sidebar" onClick={(event) => (event.target as HTMLElement).closest("a") && setDrawer(false)}>
        {sidebar}
      </aside>
      <button type="button" className="dsc-app-shell-scrim" aria-label="Close the menu" tabIndex={drawer ? 0 : -1} onClick={() => setDrawer(false)} />
      <div className="dsc-app-shell-main">
        <header className="dsc-app-shell-header">
          <button
            type="button"
            className="dsc-icon-button dsc-app-shell-toggle"
            data-variant="ghost"
            data-size="sm"
            aria-label={collapsed ? "Expand the sidebar" : "Collapse the sidebar"}
            aria-expanded={!collapsed}
            onClick={() => (matchMedia("(max-width: 760px)").matches ? setDrawer(!drawer) : setCollapsed(!collapsed))}
          >
            <PanelLeftIcon className="dsc-icon" />
          </button>
          {header}
        </header>
        <div className="dsc-app-shell-content">{children}</div>
      </div>
    </div>
  );
}

/* ─── SplitView ──────────────────────────────────────────────────────── */

export type SplitViewProps = {
  /** Names the divider, such as "Resize the file list". */
  label: string;
  start: ReactNode;
  end: ReactNode;
  /** The start pane's share, from 0 to 100. */
  defaultSize?: number;
  min?: number;
  max?: number;
  orientation?: "horizontal" | "vertical";
  onSizeChange?: (size: number) => void;
  className?: string;
};

/** Two panes and a divider people drag, or move with arrow keys, to share the space. */
export function SplitView({ label, start, end, defaultSize = 40, min = 15, max = 85, orientation = "horizontal", onSizeChange, className }: SplitViewProps) {
  const [size, setSize] = useState(defaultSize);
  const root = useRef<HTMLDivElement>(null);
  const set = (next: number) => {
    const clean = Math.round(Math.min(max, Math.max(min, next)));
    setSize(clean);
    onSizeChange?.(clean);
  };
  const onPointerDown = (event: ReactPointerEvent<HTMLDivElement>) => {
    const box = root.current?.getBoundingClientRect();
    if (!box) return;
    event.currentTarget.setPointerCapture(event.pointerId);
    const move = (e: PointerEvent) => set(orientation === "horizontal" ? ((e.clientX - box.left) / box.width) * 100 : ((e.clientY - box.top) / box.height) * 100);
    const up = () => {
      window.removeEventListener("pointermove", move);
      window.removeEventListener("pointerup", up);
      root.current?.removeAttribute("data-dragging");
    };
    root.current?.setAttribute("data-dragging", "");
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", up);
  };
  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    const keys: Record<string, number> = orientation === "horizontal" ? { ArrowLeft: -2, ArrowRight: 2 } : { ArrowUp: -2, ArrowDown: 2 };
    if (event.key in keys) {
      event.preventDefault();
      set(size + keys[event.key] * (event.shiftKey ? 5 : 1));
    } else if (event.key === "Home") set(min);
    else if (event.key === "End") set(max);
  };
  return (
    <div ref={root} className={cx("dsc-split", className)} data-orientation={orientation} style={{ "--dsc-split": `${size}%` } as CSSProperties}>
      <div className="dsc-split-pane">{start}</div>
      <div
        className="dsc-split-divider"
        role="separator"
        tabIndex={0}
        aria-label={label}
        aria-orientation={orientation === "horizontal" ? "vertical" : "horizontal"}
        aria-valuenow={size}
        aria-valuemin={min}
        aria-valuemax={max}
        onPointerDown={onPointerDown}
        onKeyDown={onKeyDown}
        onDoubleClick={() => set(defaultSize)}
      />
      <div className="dsc-split-pane">{end}</div>
    </div>
  );
}

/* ─── ActionBar ──────────────────────────────────────────────────────── */

export type ActionBarProps = {
  /** How many things are selected. The bar hides at 0. */
  count: number;
  /** What one thing is called, for "3 files selected". */
  noun?: [singular: string, plural: string];
  /** Buttons for the selection: ghost or secondary, at most one destructive. */
  children: ReactNode;
  onClear: () => void;
  className?: string;
};

/** A floating square bar of actions for the current selection, at the bottom of the view. */
export function ActionBar({ count, noun = ["item", "items"], children, onClear, className }: ActionBarProps) {
  if (count <= 0) return null;
  return (
    <div className={cx("dsc-action-bar", className)} role="toolbar" aria-label="Selection">
      <p className="dsc-action-bar-count" aria-live="polite">
        {count} {count === 1 ? noun[0] : noun[1]} selected
      </p>
      <div className="dsc-action-bar-actions">{children}</div>
      <IconButton variant="ghost" size="sm" label="Clear the selection" icon={<CloseIcon />} onClick={onClear} />
    </div>
  );
}

/* ─── ReorderList ────────────────────────────────────────────────────── */

export type ReorderItem = { id: string; label: ReactNode; description?: ReactNode; icon?: ReactNode };

export type ReorderListProps = {
  /** Names the list, such as "Playlist order". */
  label: string;
  items: ReorderItem[];
  onReorder: (items: ReorderItem[]) => void;
  className?: string;
};

/** A list people put in order by dragging the grip, or with Space and the arrow keys. */
export function ReorderList({ label, items, onReorder, className }: ReorderListProps) {
  const [grabbed, setGrabbed] = useState<string | null>(null);
  const [dragging, setDragging] = useState<string | null>(null);
  const [announce, setAnnounce] = useState("");
  const textOf = (item: ReorderItem) => (typeof item.label === "string" ? item.label : "Item");
  const move = (id: string, to: number) => {
    const from = items.findIndex((item) => item.id === id);
    if (from < 0 || to < 0 || to >= items.length || to === from) return;
    const next = [...items];
    const [item] = next.splice(from, 1);
    next.splice(to, 0, item);
    onReorder(next);
    setAnnounce(`${textOf(item)}, position ${to + 1} of ${items.length}`);
    requestAnimationFrame(() => document.querySelector<HTMLElement>(`[data-reorder-handle="${id}"]`)?.focus());
  };
  return (
    <>
      <ul className={cx("dsc-reorder", className)} aria-label={label}>
        {items.map((item, index) => (
          <li
            key={item.id}
            className="dsc-reorder-item"
            data-grabbed={flag(grabbed === item.id || dragging === item.id)}
            onDragOver={(event) => {
              if (!dragging) return;
              event.preventDefault();
              if (dragging !== item.id) move(dragging, index);
            }}
          >
            <button
              type="button"
              className="dsc-reorder-handle"
              data-reorder-handle={item.id}
              draggable
              aria-label={`Move ${textOf(item)}`}
              aria-describedby={`${label}-hint`}
              aria-pressed={grabbed === item.id}
              onDragStart={(event) => {
                event.dataTransfer.effectAllowed = "move";
                event.dataTransfer.setData("text/plain", item.id);
                setDragging(item.id);
              }}
              onDragEnd={() => setDragging(null)}
              onBlur={() => setGrabbed(null)}
              onKeyDown={(event) => {
                if (event.key === " " || event.key === "Enter") {
                  event.preventDefault();
                  setGrabbed(grabbed === item.id ? null : item.id);
                  setAnnounce(grabbed === item.id ? `${textOf(item)} dropped` : `${textOf(item)} grabbed. Use the arrow keys to move it.`);
                } else if (grabbed === item.id && (event.key === "ArrowUp" || event.key === "ArrowDown")) {
                  event.preventDefault();
                  move(item.id, index + (event.key === "ArrowUp" ? -1 : 1));
                } else if (event.key === "Escape") setGrabbed(null);
              }}
            >
              <GripVerticalIcon className="dsc-icon" />
            </button>
            {renderIcon(item.icon)}
            <span className="dsc-reorder-text">
              <span>{item.label}</span>
              {item.description && <small>{item.description}</small>}
            </span>
            <span className="dsc-reorder-position" aria-hidden="true">
              {index + 1}
            </span>
          </li>
        ))}
      </ul>
      <p id={`${label}-hint`} className="dsc-visually-hidden">
        Press Space to grab, the arrow keys to move and Space again to drop.
      </p>
      <p className="dsc-visually-hidden" aria-live="assertive">
        {announce}
      </p>
    </>
  );
}

/* ─── SelectionList ──────────────────────────────────────────────────── */

export type SelectionItem = { id: string; label: ReactNode; description?: ReactNode; meta?: ReactNode; icon?: ReactNode; disabled?: boolean };

export type SelectionListProps = {
  label: string;
  items: SelectionItem[];
  value: string[];
  onValueChange: (value: string[]) => void;
  /** Shows a row that selects or clears every item. */
  selectAll?: boolean;
  className?: string;
};

/** Rows people pick several of, each with a checkbox; Shift-click picks a run. */
export function SelectionList({ label, items, value, onValueChange, selectAll = true, className }: SelectionListProps) {
  const id = useId();
  const last = useRef<number | null>(null);
  const shift = useRef(false);
  const enabled = items.filter((item) => !item.disabled).map((item) => item.id);
  const all = enabled.length > 0 && enabled.every((item) => value.includes(item));
  const some = !all && enabled.some((item) => value.includes(item));
  const headRef = useRef<HTMLInputElement>(null);
  useEffect(() => {
    if (headRef.current) headRef.current.indeterminate = some;
  }, [some]);
  const toggle = (index: number, shift: boolean) => {
    const item = items[index];
    const on = !value.includes(item.id);
    let ids = [item.id];
    if (shift && last.current !== null) {
      const [a, b] = [Math.min(last.current, index), Math.max(last.current, index)];
      ids = items.slice(a, b + 1).filter((it) => !it.disabled).map((it) => it.id);
    }
    last.current = index;
    onValueChange(on ? Array.from(new Set([...value, ...ids])) : value.filter((v) => !ids.includes(v)));
  };
  return (
    <div className={cx("dsc-selection", className)} role="group" aria-label={label}>
      {selectAll && (
        <label className="dsc-selection-row" data-head="">
          <input ref={headRef} type="checkbox" checked={all} aria-checked={some ? "mixed" : all} onChange={() => onValueChange(all ? [] : enabled)} />
          <span className="dsc-check-box" aria-hidden="true">
            {some ? <MinusIcon className="dsc-icon" /> : <CheckIcon className="dsc-icon" />}
          </span>
          <span className="dsc-selection-text">
            <span>{all ? "Clear all" : "Select all"}</span>
          </span>
          <span className="dsc-selection-meta">
            {value.length} of {items.length}
          </span>
        </label>
      )}
      {items.map((item, index) => (
        <label key={item.id} className="dsc-selection-row" data-selected={flag(value.includes(item.id))} data-disabled={flag(item.disabled)} htmlFor={`${id}-${item.id}`}>
          <input
            id={`${id}-${item.id}`}
            type="checkbox"
            checked={value.includes(item.id)}
            disabled={item.disabled}
            onClick={(event) => (shift.current = event.shiftKey)}
            onChange={() => {
              toggle(index, shift.current);
              shift.current = false;
            }}
          />
          <span className="dsc-check-box" aria-hidden="true">
            <CheckIcon className="dsc-icon" />
          </span>
          {renderIcon(item.icon)}
          <span className="dsc-selection-text">
            <span>{item.label}</span>
            {item.description && <small>{item.description}</small>}
          </span>
          {item.meta && <span className="dsc-selection-meta">{item.meta}</span>}
        </label>
      ))}
    </div>
  );
}
