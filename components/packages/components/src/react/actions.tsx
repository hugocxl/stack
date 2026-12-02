import { forwardRef, useRef, useState, type AnchorHTMLAttributes, type ButtonHTMLAttributes, type ComponentPropsWithoutRef, type KeyboardEvent, type ReactNode } from "react";
import { arrow as goArrow, cx, flag, renderIcon } from "./utils.js";

/**
 * primary: the one white (Paper: black) square of a view. secondary and outline: a 1px edge on the
 * canvas. tinted: the quiet grey fill. ghost: no frame until hover. plain: text only.
 * destructive: words in the error role on a 1px edge. link: ink words underlined 4px below.
 */
export type ButtonVariant = "primary" | "secondary" | "outline" | "tinted" | "ghost" | "plain" | "destructive" | "link";
/** xs 28px, sm 32px, md 36px (the default), lg 40px (beside fields), xl 48px. */
export type ButtonSize = "xs" | "sm" | "md" | "lg" | "xl";

type ButtonOwnProps = {
  variant?: ButtonVariant;
  size?: ButtonSize;
  /** An icon from @hugocxl/icons/react, shown before the label. */
  icon?: ReactNode;
  /** An icon after the label, such as a chevron. */
  iconEnd?: ReactNode;
  /** A text "→" after the label, for an action that goes somewhere. */
  arrow?: boolean;
  /** Shows a spinner in place of the icon, keeps the width and blocks presses. */
  loading?: boolean;
  fullWidth?: boolean;
  children?: ReactNode;
};

export type ButtonProps = ButtonOwnProps &
  Omit<ButtonHTMLAttributes<HTMLButtonElement>, "children"> & {
    /** Render a link that looks like a button. */
    href?: string;
    target?: AnchorHTMLAttributes<HTMLAnchorElement>["target"];
    rel?: string;
  };

/** Starts an action. Square; one primary button per view. */
export const Button = forwardRef<HTMLButtonElement & HTMLAnchorElement, ButtonProps>(function Button(
  { variant = "primary", size = "md", icon, iconEnd, arrow, loading, fullWidth, className, children, href, target, rel, type = "button", disabled, ...props },
  ref,
) {
  const shared = {
    className: cx("dsc-button", className),
    "data-variant": variant,
    "data-size": size === "md" ? undefined : size,
    "data-full-width": flag(fullWidth),
    "data-loading": flag(loading),
    "aria-busy": loading || undefined,
  };
  const lead = loading ? <span className="dsc-spinner" data-size="small" aria-hidden="true" /> : renderIcon(icon);
  if (href !== undefined) {
    return (
      <a
        {...(props as AnchorHTMLAttributes<HTMLAnchorElement>)}
        {...shared}
        ref={ref}
        href={disabled ? undefined : href}
        target={target}
        rel={rel ?? (target === "_blank" ? "noopener noreferrer" : undefined)}
        aria-disabled={disabled || undefined}
        tabIndex={disabled ? -1 : props.tabIndex}
      >
        {lead}
        {children}
        {renderIcon(iconEnd)}
        {arrow && goArrow()}
      </a>
    );
  }
  return (
    <button {...props} {...shared} ref={ref} type={type} disabled={disabled || loading}>
      {lead}
      {children}
      {renderIcon(iconEnd)}
      {arrow && goArrow()}
    </button>
  );
});

export type ButtonGroupProps = ComponentPropsWithoutRef<"div"> & {
  align?: "start" | "end";
  /** attached joins the buttons into one segmented bar with shared edges. */
  attached?: boolean;
};

/** Buttons side by side: secondary first, primary last. */
export function ButtonGroup({ align = "start", attached, className, ...props }: ButtonGroupProps) {
  return <div role={attached ? "group" : undefined} {...props} className={cx("dsc-button-group", className)} data-align={align} data-attached={flag(attached)} />;
}

export type IconButtonProps = Omit<ButtonHTMLAttributes<HTMLButtonElement>, "children"> & {
  /** An icon from @hugocxl/icons/react. */
  icon: ReactNode;
  /** Required: read by assistive technology and shown as a tooltip. */
  label: string;
  variant?: "outline" | "ghost" | "secondary" | "primary";
  /** xs 28px, sm 32px, md 36px (the default), lg 40px. */
  size?: Exclude<ButtonSize, "xl">;
};

/** An action shown only as an icon, in a square. */
export const IconButton = forwardRef<HTMLButtonElement, IconButtonProps>(function IconButton(
  { icon, label, variant = "outline", size = "md", className, type = "button", title, ...props },
  ref,
) {
  return (
    <button {...props} ref={ref} type={type} className={cx("dsc-icon-button", className)} data-variant={variant} data-size={size === "md" ? undefined : size} aria-label={label} title={title ?? label}>
      {renderIcon(icon)}
    </button>
  );
});

export type LinkProps = AnchorHTMLAttributes<HTMLAnchorElement> & {
  variant?: "inline" | "standalone";
  icon?: ReactNode;
  /** Open in a new tab, with a muted "↗" after the words. */
  external?: boolean;
  /** A text "→" after the words, for a go-link. */
  arrow?: boolean;
};

/** Takes people somewhere, inline in a sentence or standalone in navigation. */
export const Link = forwardRef<HTMLAnchorElement, LinkProps>(function Link(
  { variant = "inline", icon, external, arrow, className, children, target, rel, ...props },
  ref,
) {
  return (
    <a
      {...props}
      ref={ref}
      className={cx("dsc-link", className)}
      data-variant={variant}
      target={target ?? (external ? "_blank" : undefined)}
      rel={rel ?? (external ? "noopener noreferrer" : undefined)}
    >
      {renderIcon(icon)}
      {children}
      {arrow && goArrow()}
      {external && (
        <>
          <span className="dsc-link-external" aria-hidden="true">
            ↗
          </span>
          <span className="dsc-visually-hidden">(opens in a new tab)</span>
        </>
      )}
    </a>
  );
});

/* ─── Toggle and ToggleGroup ─────────────────────────────────────────── */

export type ToggleProps = Omit<ButtonHTMLAttributes<HTMLButtonElement>, "children" | "onChange"> & {
  pressed?: boolean;
  defaultPressed?: boolean;
  onPressedChange?: (pressed: boolean) => void;
  icon?: ReactNode;
  /** Words on the toggle. Without them, give a label. */
  children?: ReactNode;
  /** Required when the toggle shows only an icon. */
  label?: string;
  variant?: "ghost" | "outline";
  size?: "sm" | "md" | "lg";
};

/** A square button that stays pressed: a filter, mute, a view. aria-pressed tells assistive technology. */
export const Toggle = forwardRef<HTMLButtonElement, ToggleProps>(function Toggle(
  { pressed, defaultPressed = false, onPressedChange, icon, children, label, variant = "ghost", size = "md", className, onClick, type = "button", ...props },
  ref,
) {
  const [inner, setInner] = useState(defaultPressed);
  const on = pressed ?? inner;
  return (
    <button
      {...props}
      ref={ref}
      type={type}
      className={cx("dsc-toggle", className)}
      data-variant={variant}
      data-size={size === "md" ? undefined : size}
      data-icon-only={flag(!children)}
      aria-pressed={on}
      aria-label={children ? undefined : label}
      title={children ? props.title : props.title ?? label}
      onClick={(event) => {
        onClick?.(event);
        if (event.defaultPrevented) return;
        if (pressed === undefined) setInner(!on);
        onPressedChange?.(!on);
      }}
    >
      {renderIcon(icon)}
      {children}
    </button>
  );
});

export type ToggleGroupItem = { value: string; label: string; icon?: ReactNode; disabled?: boolean; showLabel?: boolean };

export type ToggleGroupProps = {
  /** Names the group for assistive technology. */
  label: string;
  items: ToggleGroupItem[];
  /** single: at most one on, like alignment. multiple: any number, like bold and italic. */
  type?: "single" | "multiple";
  value?: string[];
  defaultValue?: string[];
  onValueChange?: (value: string[]) => void;
  variant?: "ghost" | "outline";
  size?: "sm" | "md" | "lg";
  className?: string;
};

/** A row of toggles that share one frame, with arrow keys between them. */
export function ToggleGroup({ label, items, type = "multiple", value, defaultValue = [], onValueChange, variant = "outline", size = "md", className }: ToggleGroupProps) {
  const [inner, setInner] = useState(defaultValue);
  const current = value ?? inner;
  const refs = useRef<Array<HTMLButtonElement | null>>([]);
  const set = (next: string[]) => {
    if (value === undefined) setInner(next);
    onValueChange?.(next);
  };
  const toggle = (item: string) => {
    const on = current.includes(item);
    if (type === "single") set(on ? [] : [item]);
    else set(on ? current.filter((v) => v !== item) : [...current, item]);
  };
  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
    if (!step) return;
    event.preventDefault();
    const enabled = refs.current.filter((node): node is HTMLButtonElement => !!node && !node.disabled);
    const index = enabled.indexOf(document.activeElement as HTMLButtonElement);
    enabled[(index + step + enabled.length) % enabled.length]?.focus();
  };
  return (
    <div className={cx("dsc-toggle-group", className)} role="group" aria-label={label} data-variant={variant} onKeyDown={onKeyDown}>
      {items.map((item, index) => (
        <Toggle
          key={item.value}
          ref={(node) => {
            refs.current[index] = node;
          }}
          variant="ghost"
          size={size}
          icon={item.icon}
          label={item.label}
          disabled={item.disabled}
          pressed={current.includes(item.value)}
          onPressedChange={() => toggle(item.value)}
        >
          {item.icon && !item.showLabel ? undefined : item.label}
        </Toggle>
      ))}
    </div>
  );
}
