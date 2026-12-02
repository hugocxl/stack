import { useEffect, useId, useRef, type ComponentPropsWithoutRef, type ReactNode } from "react";
import { CircleCheckIcon } from "@hugocxl/icons/react/circle-check";
import { CircleInfoIcon } from "@hugocxl/icons/react/circle-info";
import { CircleXIcon } from "@hugocxl/icons/react/circle-x";
import { CloseIcon } from "@hugocxl/icons/react/close";
import { TriangleAlertIcon } from "@hugocxl/icons/react/triangle-alert";
import { Button, IconButton } from "./actions.js";
import { cx, flag, renderIcon } from "./utils.js";

export type StatusTone = "accent" | "success" | "warning" | "error" | "info" | "neutral";

const statusIcons = {
  success: CircleCheckIcon,
  warning: TriangleAlertIcon,
  error: CircleXIcon,
  info: CircleInfoIcon,
} as const;

function StatusIcon({ tone }: { tone: StatusTone }) {
  const Icon = tone in statusIcons ? statusIcons[tone as keyof typeof statusIcons] : null;
  return Icon ? <Icon className="dsc-icon" /> : <span className="dsc-status-dot" aria-hidden="true" />;
}

export type StatusProps = ComponentPropsWithoutRef<"span"> & {
  tone?: StatusTone;
  /** A dot, or the status icon (success, warning, error and info only). */
  mark?: "dot" | "icon";
  /** label is a muted label in sentence case; text follows the surrounding type. */
  appearance?: "label" | "text";
};

/** Names a state with words and a mark in the state's color. */
export function Status({ tone = "accent", mark = "dot", appearance = "label", className, children, ...props }: StatusProps) {
  return (
    <span {...props} className={cx("dsc-status", className)} data-tone={tone} data-appearance={appearance}>
      {mark === "icon" ? <StatusIcon tone={tone} /> : <span className="dsc-status-dot" aria-hidden="true" />}
      {children}
    </span>
  );
}

export type NoticeProps = Omit<ComponentPropsWithoutRef<"div">, "title"> & {
  tone?: Exclude<StatusTone, "accent">;
  /** Required. One short sentence. */
  title: ReactNode;
  /** One ghost button. */
  action?: ReactNode;
  /** Shows a close button that calls this. */
  onDismiss?: () => void;
  /** filled sits on the surface, like a callout; outline is a hairline frame on the canvas. */
  variant?: "filled" | "outline";
};

/** A short message about the page or a task, with a status icon. It stays until the task changes. */
export function Notice({ tone = "info", title, action, onDismiss, variant = "filled", className, children, ...props }: NoticeProps) {
  const urgent = tone === "error" || tone === "warning";
  return (
    <div {...props} className={cx("dsc-notice", className)} data-tone={tone} data-variant={variant} role={urgent ? "alert" : "status"}>
      {tone === "neutral" ? <CircleInfoIcon className="dsc-icon" /> : <StatusIcon tone={tone} />}
      <div className="dsc-notice-body">
        <p className="dsc-notice-title">{title}</p>
        {children && <div className="dsc-notice-text">{children}</div>}
        {action && <div className="dsc-notice-action">{action}</div>}
      </div>
      {onDismiss && <IconButton variant="ghost" label="Dismiss" icon={<CloseIcon />} onClick={onDismiss} />}
    </div>
  );
}

export type DialogProps = {
  open: boolean;
  /** Called when the dialog asks to close: Escape, the close button or a cancel action. */
  onClose: () => void;
  title: ReactNode;
  description?: ReactNode;
  /** Buttons, secondary first and primary last. */
  actions?: ReactNode;
  /** sm 24rem, md 32rem (the default), lg 44rem. */
  size?: "sm" | "md" | "lg";
  children?: ReactNode;
  className?: string;
};

function useModal(open: boolean) {
  const ref = useRef<HTMLDialogElement>(null);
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
  return ref;
}

/** Asks for a decision or a few values before going on, above a veil of the canvas. */
export function Dialog({ open, onClose, title, description, actions, size = "md", children, className }: DialogProps) {
  const ref = useModal(open);
  const titleId = useId();
  const descriptionId = useId();
  return (
    <dialog
      ref={ref}
      className={cx("dsc-dialog", className)}
      data-size={size === "md" ? undefined : size}
      aria-labelledby={titleId}
      aria-describedby={description ? descriptionId : undefined}
      onCancel={(event) => {
        event.preventDefault();
        onClose();
      }}
      onClick={(event) => {
        if (event.target === ref.current) onClose();
      }}
    >
      <h2 id={titleId} className="dsc-dialog-title">
        {title}
      </h2>
      {description && (
        <p id={descriptionId} className="dsc-dialog-description">
          {description}
        </p>
      )}
      {children && <div className="dsc-dialog-content">{children}</div>}
      {actions && <div className="dsc-dialog-actions dsc-button-group" data-align="end">{actions}</div>}
      <IconButton className="dsc-dialog-close" variant="ghost" label="Close" icon={<CloseIcon />} onClick={onClose} />
    </dialog>
  );
}

export type ProgressProps = Omit<ComponentPropsWithoutRef<"div">, "children"> & {
  /** From 0 to 1. Leave empty when the length is unknown. */
  value?: number;
  label?: ReactNode;
  /** Show the percentage next to the label. */
  showValue?: boolean;
};

/** Shows how far a task has come, or that it is working, on a thin rounded track. */
export function Progress({ value, label, showValue = true, size = "md", className, ...props }: ProgressProps & { size?: "sm" | "md" | "lg" }) {
  const indeterminate = value === undefined;
  const clamped = indeterminate ? 0 : Math.min(1, Math.max(0, value));
  const percent = Math.round(clamped * 100);
  return (
    <div
      {...props}
      className={cx("dsc-progress", className)}
      data-indeterminate={flag(indeterminate)}
      data-size={size === "md" ? undefined : size}
      role="progressbar"
      aria-valuemin={0}
      aria-valuemax={100}
      aria-valuenow={indeterminate ? undefined : percent}
      aria-label={typeof label === "string" ? label : props["aria-label"]}
    >
      {label && (
        <div className="dsc-progress-header">
          <span>{label}</span>
          {showValue && !indeterminate && <span>{percent}%</span>}
        </div>
      )}
      <div className="dsc-progress-track">
        <div className="dsc-progress-fill" style={indeterminate ? undefined : { width: `${percent}%` }} />
      </div>
    </div>
  );
}

/* ─── AlertDialog ────────────────────────────────────────────────────── */

export type AlertDialogProps = {
  open: boolean;
  /** Called by Cancel and Escape. A press on the veil does nothing: the choice must be made. */
  onCancel: () => void;
  onConfirm: () => void;
  title: ReactNode;
  description?: ReactNode;
  /** The words on the confirming button: what happens, such as "Delete project". */
  confirmLabel: ReactNode;
  cancelLabel?: ReactNode;
  /** The confirming button deletes or ends something. */
  destructive?: boolean;
  /** Shows a spinner on the confirming button while the action runs. */
  busy?: boolean;
  /** An icon from @hugocxl/icons/react above the title. */
  icon?: ReactNode;
  size?: "sm" | "md";
  className?: string;
};

/** Interrupts to confirm a choice that is hard to undo. Focus starts on Cancel. */
export function AlertDialog({ open, onCancel, onConfirm, title, description, confirmLabel, cancelLabel = "Cancel", destructive, busy, icon, size = "sm", className }: AlertDialogProps) {
  const ref = useModal(open);
  const titleId = useId();
  const descriptionId = useId();
  const cancel = useRef<HTMLButtonElement & HTMLAnchorElement>(null);
  useEffect(() => {
    if (open) cancel.current?.focus();
  }, [open]);
  return (
    <dialog
      ref={ref}
      role="alertdialog"
      className={cx("dsc-dialog", "dsc-alert-dialog", className)}
      data-size={size === "md" ? undefined : size}
      aria-labelledby={titleId}
      aria-describedby={description ? descriptionId : undefined}
      onCancel={(event) => {
        event.preventDefault();
        if (!busy) onCancel();
      }}
    >
      {icon && <span className="dsc-alert-dialog-icon" data-tone={destructive ? "error" : undefined}>{renderIcon(icon)}</span>}
      <h2 id={titleId} className="dsc-dialog-title">
        {title}
      </h2>
      {description && (
        <p id={descriptionId} className="dsc-dialog-description">
          {description}
        </p>
      )}
      <div className="dsc-dialog-actions dsc-button-group" data-align="end">
        <Button ref={cancel} variant="secondary" onClick={onCancel} disabled={busy}>
          {cancelLabel}
        </Button>
        <Button variant={destructive ? "destructive" : "primary"} onClick={onConfirm} loading={busy}>
          {confirmLabel}
        </Button>
      </div>
    </dialog>
  );
}

/* ─── Banner ─────────────────────────────────────────────────────────── */

export type BannerProps = Omit<ComponentPropsWithoutRef<"div">, "title"> & {
  tone?: Exclude<StatusTone, "accent">;
  children: ReactNode;
  /** One link or ghost button, such as "Update now". */
  action?: ReactNode;
  onDismiss?: () => void;
};

/** One line across the top of the page or an app about the whole product: an outage, a release, a trial. */
export function Banner({ tone = "neutral", children, action, onDismiss, className, ...props }: BannerProps) {
  return (
    <div {...props} className={cx("dsc-banner", className)} data-tone={tone} role={tone === "error" || tone === "warning" ? "alert" : "status"}>
      <div className="dsc-banner-inner">
        {tone === "neutral" ? <span className="dsc-status-dot" aria-hidden="true" /> : <StatusIcon tone={tone} />}
        <p className="dsc-banner-text">{children}</p>
        {action && <div className="dsc-banner-action">{action}</div>}
        {onDismiss && <IconButton variant="ghost" size="sm" label="Dismiss" icon={<CloseIcon />} onClick={onDismiss} />}
      </div>
    </div>
  );
}
