import {
  cloneElement,
  createContext,
  isValidElement,
  useCallback,
  useContext,
  useEffect,
  useId,
  useRef,
  useState,
  type ComponentPropsWithoutRef,
  type ReactElement,
  type ReactNode,
} from "react";
import { CircleCheckIcon } from "@hugocxl/icons/react/circle-check";
import { CircleInfoIcon } from "@hugocxl/icons/react/circle-info";
import { CircleXIcon } from "@hugocxl/icons/react/circle-x";
import { CloseIcon } from "@hugocxl/icons/react/close";
import { TriangleAlertIcon } from "@hugocxl/icons/react/triangle-alert";
import { IconButton } from "./actions.js";
import { cx } from "./utils.js";

/* ─── Tooltip ────────────────────────────────────────────────────────── */

export type TooltipProps = {
  /** A few words. Never the only place something is said. */
  content: ReactNode;
  /** One focusable element, such as an IconButton. */
  children: ReactElement<{ "aria-describedby"?: string }>;
  side?: "top" | "bottom";
  className?: string;
};

/** Names what a control does on hover and focus, in a small ink label. */
export function Tooltip({ content, children, side = "top", className }: TooltipProps) {
  const id = useId();
  const trigger = isValidElement(children) ? cloneElement(children, { "aria-describedby": id }) : children;
  return (
    <span className={cx("dsc-tooltip", className)} data-side={side}>
      {trigger}
      <span role="tooltip" id={id} className="dsc-tooltip-content">
        {content}
      </span>
    </span>
  );
}

/* ─── Toast ──────────────────────────────────────────────────────────── */

export type ToastTone = "neutral" | "success" | "warning" | "error" | "info";

export type ToastProps = Omit<ComponentPropsWithoutRef<"div">, "title"> & {
  tone?: ToastTone;
  title: ReactNode;
  description?: ReactNode;
  /** One ghost button, such as Undo. */
  action?: ReactNode;
  onDismiss?: () => void;
};

const toastIcons = { success: CircleCheckIcon, warning: TriangleAlertIcon, error: CircleXIcon, info: CircleInfoIcon, neutral: CircleInfoIcon };

/** A short message about something that just happened, on an elevated card that leaves by itself. */
export function Toast({ tone = "neutral", title, description, action, onDismiss, className, ...props }: ToastProps) {
  const Icon = toastIcons[tone];
  return (
    <div {...props} className={cx("dsc-toast", className)} data-tone={tone} role={tone === "error" ? "alert" : "status"}>
      <Icon className="dsc-icon" />
      <div className="dsc-toast-body">
        <p className="dsc-toast-title">{title}</p>
        {description && <p className="dsc-toast-text">{description}</p>}
      </div>
      {action && <div className="dsc-toast-action">{action}</div>}
      {onDismiss && <IconButton variant="ghost" label="Dismiss" icon={<CloseIcon />} onClick={onDismiss} />}
    </div>
  );
}

type ToastInput = Pick<ToastProps, "tone" | "title" | "description" | "action"> & {
  /** Milliseconds on screen. Infinity keeps it until dismissed. Defaults to 5000. */
  duration?: number;
};
type QueuedToast = ToastInput & { key: number };
const ToastContext = createContext<((toast: ToastInput) => void) | null>(null);

/** Shows toasts at the bottom of the window. Wrap the app once; call useToast() to show one. */
export function ToastProvider({ children }: { children?: ReactNode }) {
  const [toasts, setToasts] = useState<QueuedToast[]>([]);
  const next = useRef(0);
  const dismiss = useCallback((key: number) => setToasts((list) => list.filter((toast) => toast.key !== key)), []);
  const show = useCallback((toast: ToastInput) => {
    const key = ++next.current;
    setToasts((list) => [...list.slice(-2), { ...toast, key }]);
    if (toast.duration !== Infinity) setTimeout(() => dismiss(key), toast.duration ?? 5000);
  }, [dismiss]);
  return (
    <ToastContext.Provider value={show}>
      {children}
      <div className="dsc-toast-region" aria-live="polite">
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
  side?: "end" | "bottom";
  children?: ReactNode;
  className?: string;
};

/** A panel that slides in from the edge for a task beside the page: filters, details, settings. */
export function Sheet({ open, onClose, title, description, actions, side = "end", children, className }: SheetProps) {
  const ref = useRef<HTMLDialogElement>(null);
  const titleId = useId();
  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;
    if (open && !dialog.open) dialog.showModal();
    if (!open && dialog.open) dialog.close();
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
