import {
  cloneElement,
  createContext,
  isValidElement,
  useCallback,
  useContext,
  useEffect,
  useId,
  useRef,
  useMemo,
  useState,
  type ComponentPropsWithoutRef,
  type CSSProperties,
  type MouseEvent,
  type ReactElement,
  type ReactNode,
} from "react";
import { CircleCheckIcon } from "@hugocxl/icons/react/circle-check";
import { CircleInfoIcon } from "@hugocxl/icons/react/circle-info";
import { CircleXIcon } from "@hugocxl/icons/react/circle-x";
import { CloseIcon } from "@hugocxl/icons/react/close";
import { TriangleAlertIcon } from "@hugocxl/icons/react/triangle-alert";
import { IconButton } from "./actions.js";
import { useDismiss } from "./pickers.js";
import { cx, renderIcon } from "./utils.js";

/* ─── Tooltip ────────────────────────────────────────────────────────── */

export type TooltipProps = {
  /** A few words. Never the only place something is said. */
  content: ReactNode;
  /** One focusable element, such as an IconButton. */
  children: ReactElement<{ "aria-describedby"?: string }>;
  side?: "top" | "bottom" | "start" | "end";
  /** Milliseconds before it shows. Defaults to 300; 0 for toolbars people scan quickly. */
  delay?: number;
  className?: string;
};

/** Names what a control does on hover and focus, in a small square elevated label. Escape hides it. */
export function Tooltip({ content, children, side = "top", delay, className }: TooltipProps) {
  const id = useId();
  const [hidden, setHidden] = useState(false);
  const trigger = isValidElement(children) ? cloneElement(children, { "aria-describedby": id }) : children;
  return (
    <span
      className={cx("dsc-tooltip", className)}
      data-side={side}
      data-hidden={hidden ? "" : undefined}
      style={delay !== undefined ? ({ "--dsc-tooltip-delay": `${delay}ms` } as CSSProperties) : undefined}
      onKeyDown={(event) => event.key === "Escape" && setHidden(true)}
      onPointerLeave={() => setHidden(false)}
      onBlur={() => setHidden(false)}
    >
      {trigger}
      <span role="tooltip" id={id} className="dsc-tooltip-content">
        {content}
      </span>
    </span>
  );
}

/* ─── Toast ──────────────────────────────────────────────────────────── */

export type ToastTone = "neutral" | "success" | "warning" | "error" | "info" | "loading";

export type ToastProps = Omit<ComponentPropsWithoutRef<"div">, "title"> & {
  tone?: ToastTone;
  title: ReactNode;
  description?: ReactNode;
  /** One ghost button, such as Undo. */
  action?: ReactNode;
  onDismiss?: () => void;
};

const toastIcons = { success: CircleCheckIcon, warning: TriangleAlertIcon, error: CircleXIcon, info: CircleInfoIcon, neutral: CircleInfoIcon };

/** A short message about something that just happened, on a square elevated panel that leaves by itself. */
export function Toast({ tone = "neutral", title, description, action, onDismiss, className, ...props }: ToastProps) {
  const Icon = tone === "loading" ? null : toastIcons[tone];
  return (
    <div {...props} className={cx("dsc-toast", className)} data-tone={tone} role={tone === "error" ? "alert" : "status"} aria-busy={tone === "loading" || undefined}>
      {Icon ? <Icon className="dsc-icon" /> : <span className="dsc-spinner" data-size="small" aria-hidden="true" />}
      <div className="dsc-toast-body">
        <p className="dsc-toast-title">{title}</p>
        {description && <p className="dsc-toast-text">{description}</p>}
      </div>
      {action && <div className="dsc-toast-action">{action}</div>}
      {onDismiss && <IconButton variant="ghost" label="Dismiss" icon={<CloseIcon />} onClick={onDismiss} />}
    </div>
  );
}

export type ToastInput = Pick<ToastProps, "tone" | "title" | "description" | "action"> & {
  /** Milliseconds on screen. Infinity keeps it until dismissed. Defaults to 5000; loading toasts stay. */
  duration?: number;
};
type QueuedToast = ToastInput & { key: number };

/** Shows a toast and returns its id. Also: dismiss(id), dismiss() for all, update(id, toast) and promise(). */
export type ShowToast = ((toast: ToastInput) => number) & {
  dismiss: (id?: number) => void;
  update: (id: number, toast: ToastInput) => void;
  /** A loading toast that turns into success or error when the promise settles. */
  promise: <T>(promise: Promise<T>, messages: { loading: ReactNode; success: ReactNode | ((value: T) => ReactNode); error: ReactNode | ((error: unknown) => ReactNode) }) => Promise<T>;
};
const ToastContext = createContext<ShowToast | null>(null);

/** Shows toasts at the bottom of the window, three at most. Wrap the app once; call useToast() to show one. */
export function ToastProvider({ children, position = "end" }: { children?: ReactNode; position?: "end" | "center" }) {
  const [toasts, setToasts] = useState<QueuedToast[]>([]);
  const next = useRef(0);
  const timers = useRef(new Map<number, ReturnType<typeof setTimeout>>());
  useEffect(() => () => timers.current.forEach(clearTimeout), []);
  const dismiss = useCallback((key?: number) => {
    if (key === undefined) {
      timers.current.forEach(clearTimeout);
      timers.current.clear();
      setToasts([]);
      return;
    }
    clearTimeout(timers.current.get(key));
    timers.current.delete(key);
    setToasts((list) => list.filter((toast) => toast.key !== key));
  }, []);
  const schedule = useCallback(
    (key: number, toast: ToastInput) => {
      clearTimeout(timers.current.get(key));
      const duration = toast.duration ?? (toast.tone === "loading" ? Infinity : 5000);
      if (duration !== Infinity) timers.current.set(key, setTimeout(() => dismiss(key), duration));
    },
    [dismiss],
  );
  const show = useMemo(() => {
    const fn = ((toast: ToastInput) => {
      const key = ++next.current;
      setToasts((list) => [...list.slice(-2), { ...toast, key }]);
      schedule(key, toast);
      return key;
    }) as ShowToast;
    fn.dismiss = dismiss;
    fn.update = (key, toast) => {
      setToasts((list) => list.map((item) => (item.key === key ? { ...toast, key } : item)));
      schedule(key, toast);
    };
    fn.promise = async (promise, messages) => {
      const key = fn({ tone: "loading", title: messages.loading });
      try {
        const value = await promise;
        fn.update(key, { tone: "success", title: typeof messages.success === "function" ? messages.success(value) : messages.success });
        return value;
      } catch (error) {
        fn.update(key, { tone: "error", title: typeof messages.error === "function" ? messages.error(error) : messages.error });
        throw error;
      }
    };
    return fn;
  }, [dismiss, schedule]);
  return (
    <ToastContext.Provider value={show}>
      {children}
      <div className="dsc-toast-region" data-position={position} role="region" aria-label="Notifications">
        {toasts.map(({ key, duration: _duration, ...toast }) => (
          <Toast key={key} {...toast} onDismiss={() => dismiss(key)} />
        ))}
      </div>
    </ToastContext.Provider>
  );
}

/** Returns a function that shows a toast. Needs a ToastProvider above it. */
export function useToast() {
  const show = useContext(ToastContext);
  if (!show) throw new Error("useToast needs a <ToastProvider> above it.");
  return show;
}

/* ─── Sheet ──────────────────────────────────────────────────────────── */

export type SheetProps = {
  open: boolean;
  onClose: () => void;
  title: ReactNode;
  description?: ReactNode;
  /** Buttons at the bottom, secondary first and primary last. */
  actions?: ReactNode;
  /** The edge it slides from. bottom also shows a grab handle, like a drawer. */
  side?: "start" | "end" | "top" | "bottom";
  children?: ReactNode;
  className?: string;
};

/** A panel that slides in from the edge for a task beside the page: filters, details, settings. */
export function Sheet({ open, onClose, title, description, actions, side = "end", children, className }: SheetProps) {
  const ref = useRef<HTMLDialogElement>(null);
  const titleId = useId();
  const opener = useRef<Element | null>(null);
  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;
    if (open && !dialog.open) {
      opener.current = document.activeElement;
      dialog.showModal();
    }
    if (!open && dialog.open) {
      dialog.close();
      if (opener.current instanceof HTMLElement) opener.current.focus();
    }
  }, [open]);
  return (
    <dialog
      ref={ref}
      className={cx("dsc-sheet", className)}
      data-side={side}
      aria-labelledby={titleId}
      onCancel={(event) => {
        event.preventDefault();
        onClose();
      }}
      onClick={(event) => {
        if (event.target === ref.current) onClose();
      }}
    >
      {side === "bottom" && <span className="dsc-sheet-handle" aria-hidden="true" />}
      <div className="dsc-sheet-head">
        <div>
          <h2 id={titleId} className="dsc-dialog-title">
            {title}
          </h2>
          {description && <p className="dsc-dialog-description">{description}</p>}
        </div>
        <IconButton variant="ghost" label="Close" icon={<CloseIcon />} onClick={onClose} />
      </div>
      <div className="dsc-sheet-body">{children}</div>
      {actions && <div className="dsc-sheet-actions dsc-button-group" data-align="end">{actions}</div>}
    </dialog>
  );
}

/* ─── Popover ────────────────────────────────────────────────────────── */

export type PopoverProps = {
  /** The button that opens it. Its aria-expanded and aria-controls are set for you. */
  trigger: ReactElement<{ onClick?: (event: MouseEvent) => void; "aria-expanded"?: boolean; "aria-controls"?: string; "aria-haspopup"?: "dialog" }>;
  children: ReactNode;
  /** Names the panel for assistive technology. */
  label: string;
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
  side?: "bottom" | "top";
  align?: "start" | "center" | "end";
  className?: string;
};

/** A small panel of controls or details anchored to a button: filters, a share sheet, a color. */
export function Popover({ trigger, children, label, open, onOpenChange, side = "bottom", align = "start", className }: PopoverProps) {
  const id = useId();
  const [inner, setInner] = useState(false);
  const shown = open ?? inner;
  const root = useRef<HTMLSpanElement>(null);
  const panel = useRef<HTMLDivElement>(null);
  const set = (next: boolean) => {
    if (open === undefined) setInner(next);
    onOpenChange?.(next);
  };
  useDismiss(shown, () => set(false), root);
  useEffect(() => {
    if (shown) panel.current?.querySelector<HTMLElement>("button, [href], input, select, textarea, [tabindex]:not([tabindex='-1'])")?.focus();
  }, [shown]);
  const button = cloneElement(trigger, {
    "aria-expanded": shown,
    "aria-controls": id,
    "aria-haspopup": "dialog",
    onClick: (event: MouseEvent) => {
      trigger.props.onClick?.(event);
      set(!shown);
    },
  });
  return (
    <span ref={root} className={cx("dsc-popover-root", className)}>
      {button}
      {shown && (
        <div
          ref={panel}
          id={id}
          role="dialog"
          aria-label={label}
          className="dsc-popover dsc-popover-panel"
          data-side={side}
          data-align={align}
          onKeyDown={(event) => {
            if (event.key === "Escape") root.current?.querySelector<HTMLElement>("[aria-controls]")?.focus();
          }}
        >
          {children}
        </div>
      )}
    </span>
  );
}

/* ─── HoverCard ──────────────────────────────────────────────────────── */

export type HoverCardProps = {
  /** A link or a name people point at. */
  children: ReactElement;
  /** A preview: a profile, a page, a commit. Never the only way to reach what it shows. */
  content: ReactNode;
  side?: "bottom" | "top";
  /** Milliseconds before it opens. */
  openDelay?: number;
  className?: string;
};

/** A preview of what a link leads to, on hover or keyboard focus, for people who want a look first. */
export function HoverCard({ children, content, side = "bottom", openDelay = 500, className }: HoverCardProps) {
  const id = useId();
  const [open, setOpen] = useState(false);
  const timer = useRef<ReturnType<typeof setTimeout>>(undefined);
  useEffect(() => () => clearTimeout(timer.current), []);
  const show = () => {
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setOpen(true), openDelay);
  };
  const hide = () => {
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setOpen(false), 150);
  };
  return (
    <span
      className={cx("dsc-hover-card", className)}
      onPointerEnter={show}
      onPointerLeave={hide}
      onFocus={show}
      onBlur={hide}
      onKeyDown={(event) => event.key === "Escape" && setOpen(false)}
    >
      {cloneElement(children as ReactElement<{ "aria-describedby"?: string }>, { "aria-describedby": open ? id : undefined })}
      {open && (
        <span id={id} className="dsc-popover dsc-hover-card-panel" data-side={side} role="tooltip">
          {content}
        </span>
      )}
    </span>
  );
}

/* ─── ContextMenu ────────────────────────────────────────────────────── */

export type ContextMenuItem =
  | { type?: "item"; label: string; icon?: ReactNode; shortcut?: string; destructive?: boolean; disabled?: boolean; onSelect: () => void }
  | { type: "separator" };

export type ContextMenuProps = {
  items: ContextMenuItem[];
  /** The area that has the menu. It is focusable so the keyboard can open the menu too. */
  children: ReactNode;
  /** Names the area for assistive technology. */
  label: string;
  className?: string;
};

/** Actions for the thing under the pointer, on right click, long press, Shift+F10 or the menu key. */
export function ContextMenu({ items, children, label, className }: ContextMenuProps) {
  const [at, setAt] = useState<{ x: number; y: number } | null>(null);
  const [active, setActive] = useState(0);
  const area = useRef<HTMLDivElement>(null);
  const menu = useRef<HTMLDivElement>(null);
  const actionable = items.flatMap((item, index) => (item.type !== "separator" && !item.disabled ? [index] : []));
  const close = () => {
    setAt(null);
    area.current?.focus();
  };
  useDismiss(!!at, () => setAt(null), menu);
  useEffect(() => {
    if (at) menu.current?.focus();
  }, [at]);
  const openAt = (x: number, y: number) => {
    const width = 224;
    const height = items.length * 36 + 8;
    setActive(actionable[0] ?? 0);
    setAt({ x: Math.min(x, window.innerWidth - width - 8), y: Math.min(y, window.innerHeight - height - 8) });
  };
  const select = (index: number) => {
    const item = items[index];
    if (!item || item.type === "separator" || item.disabled) return;
    close();
    item.onSelect();
  };
  return (
    <div
      ref={area}
      className={cx("dsc-context-area", className)}
      tabIndex={0}
      aria-label={label}
      aria-haspopup="menu"
      onContextMenu={(event) => {
        event.preventDefault();
        openAt(event.clientX, event.clientY);
      }}
      onKeyDown={(event) => {
        if ((event.key === "F10" && event.shiftKey) || event.key === "ContextMenu") {
          event.preventDefault();
          const box = area.current!.getBoundingClientRect();
          openAt(box.left + 16, box.top + 16);
        }
      }}
    >
      {children}
      {at && (
        <div
          ref={menu}
          className="dsc-popover dsc-context-menu"
          role="menu"
          aria-label={label}
          tabIndex={-1}
          aria-activedescendant={`dsc-context-${active}`}
          style={{ left: at.x, top: at.y }}
          onKeyDown={(event) => {
            const at = actionable.indexOf(active);
            if (event.key === "ArrowDown" || event.key === "ArrowUp") {
              event.preventDefault();
              const step = event.key === "ArrowDown" ? 1 : -1;
              setActive(actionable[(at + step + actionable.length) % actionable.length]);
            } else if (event.key === "Enter" || event.key === " ") {
              event.preventDefault();
              select(active);
            } else if (event.key === "Escape" || event.key === "Tab") {
              event.preventDefault();
              close();
            }
          }}
        >
          {items.map((item, index) =>
            item.type === "separator" ? (
              <div key={index} className="dsc-popover-separator" role="separator" />
            ) : (
              <div
                key={index}
                id={`dsc-context-${index}`}
                role="menuitem"
                aria-disabled={item.disabled || undefined}
                className="dsc-popover-item"
                data-active={index === active ? "" : undefined}
                data-destructive={item.destructive ? "" : undefined}
                onPointerMove={() => !item.disabled && setActive(index)}
                onClick={() => select(index)}
              >
                {renderIcon(item.icon)}
                <span>{item.label}</span>
                {item.shortcut && <kbd className="dsc-command-hint">{item.shortcut}</kbd>}
              </div>
            ),
          )}
        </div>
      )}
    </div>
  );
}
