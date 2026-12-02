import {
  forwardRef,
  useEffect,
  useId,
  useRef,
  useState,
  type ChangeEvent,
  type InputHTMLAttributes,
  type KeyboardEvent,
  type ReactNode,
  type SelectHTMLAttributes,
  type TextareaHTMLAttributes,
} from "react";
import { CheckIcon } from "@hugocxl/icons/react/check";
import { ChevronDownIcon } from "@hugocxl/icons/react/chevron-down";
import { CloseIcon } from "@hugocxl/icons/react/close";
import { FileIcon } from "@hugocxl/icons/react/file";
import { MinusIcon } from "@hugocxl/icons/react/minus";
import { PlusIcon } from "@hugocxl/icons/react/plus";
import { UploadIcon } from "@hugocxl/icons/react/upload";
import { SearchIcon } from "@hugocxl/icons/react/search";
import { cx, flag, renderIcon } from "./utils.js";

type FieldOwnProps = {
  /** Required. Sentence case, no colon. */
  label: ReactNode;
  /** One muted sentence below the field. */
  help?: ReactNode;
  /** Replaces the help with an error dot and the message. */
  error?: ReactNode;
  /** sm 32px, md 40px (the default), lg 48px. */
  size?: "sm" | "md" | "lg";
  /** outline is a square frame on the surface with a 1px edge; underline is a single hairline, for quiet forms. */
  variant?: "outline" | "underline";
  className?: string;
};

function fieldAttrs(className: string | undefined, error: ReactNode, disabled: unknown, size: string | undefined, variant: string | undefined) {
  return {
    className: cx("dsc-field", className),
    "data-invalid": flag(error),
    "data-disabled": flag(disabled),
    "data-size": size && size !== "md" ? size : undefined,
    "data-variant": variant === "underline" ? "underline" : undefined,
  };
}

function useFieldIds(id: string | undefined, help: ReactNode, error: ReactNode) {
  const generated = useId();
  const fieldId = id ?? generated;
  const helpId = help || error ? `${fieldId}-help` : undefined;
  return { fieldId, helpId };
}

function FieldHelp({ id, help, error }: { id?: string; help?: ReactNode; error?: ReactNode }) {
  if (!help && !error) return null;
  return (
    <span id={id} className="dsc-field-help" data-status={error ? "error" : undefined} aria-live={error ? "polite" : undefined}>
      {error || help}
    </span>
  );
}

export type TextFieldProps = FieldOwnProps & {
  /** Grows with its content. */
  multiline?: boolean;
  /** One trailing icon button, such as submit, clear or reveal. */
  action?: ReactNode;
  /** An icon or short text inside the frame before the value, such as a search icon or "https://". */
  leading?: ReactNode;
  /** An icon or short text inside the frame after the value, such as a unit. */
  trailing?: ReactNode;
  /** Called with the new value on every change. */
  onValueChange?: (value: string) => void;
} & Omit<InputHTMLAttributes<HTMLInputElement> & TextareaHTMLAttributes<HTMLTextAreaElement>, "className" | "size">;

/** Lets people type a value in a square field on the surface, with a small muted label above and help or an error below. */
export const TextField = forwardRef<HTMLInputElement & HTMLTextAreaElement, TextFieldProps>(function TextField(
  { label, help, error, multiline, action, leading, trailing, size, variant, className, id, disabled, onChange, onValueChange, rows, ...props },
  ref,
) {
  const { fieldId, helpId } = useFieldIds(id, help, error);
  const shared = {
    id: fieldId,
    disabled,
    "aria-invalid": error ? true : undefined,
    "aria-describedby": helpId,
    onChange: (event: ChangeEvent<HTMLInputElement & HTMLTextAreaElement>) => {
      onChange?.(event);
      onValueChange?.(event.target.value);
    },
  };
  return (
    <div {...fieldAttrs(className, error, disabled, size, variant)}>
      <label className="dsc-field-label" htmlFor={fieldId}>
        {label}
      </label>
      <div className="dsc-field-control" data-multiline={flag(multiline)}>
        {leading && <span className="dsc-field-affix">{renderIcon(leading)}</span>}
        {multiline ? (
          <textarea {...(props as TextareaHTMLAttributes<HTMLTextAreaElement>)} {...shared} ref={ref} rows={rows ?? 3} />
        ) : (
          <input {...(props as InputHTMLAttributes<HTMLInputElement>)} {...shared} ref={ref} />
        )}
        {trailing && <span className="dsc-field-affix">{renderIcon(trailing)}</span>}
        {action}
      </div>
      <FieldHelp id={helpId} help={help} error={error} />
    </div>
  );
});

export type SelectOption = { value: string; label: string; disabled?: boolean };

export type SelectProps = FieldOwnProps & {
  options: SelectOption[];
  onValueChange?: (value: string) => void;
  placeholder?: string;
} & Omit<SelectHTMLAttributes<HTMLSelectElement>, "className" | "size">;

/** Picks one option from a long list, with the platform's own menu. */
export const Select = forwardRef<HTMLSelectElement, SelectProps>(function Select(
  { label, help, error, options, size, variant, className, id, disabled, onChange, onValueChange, placeholder, ...props },
  ref,
) {
  const { fieldId, helpId } = useFieldIds(id, help, error);
  return (
    <div {...fieldAttrs(className, error, disabled, size, variant)}>
      <label className="dsc-field-label" htmlFor={fieldId}>
        {label}
      </label>
      <div className="dsc-field-control">
        <select
          {...props}
          ref={ref}
          id={fieldId}
          disabled={disabled}
          aria-invalid={error ? true : undefined}
          aria-describedby={helpId}
          onChange={(event) => {
            onChange?.(event);
            onValueChange?.(event.target.value);
          }}
        >
          {placeholder !== undefined && (
            <option value="" disabled>
              {placeholder}
            </option>
          )}
          {options.map((option) => (
            <option key={option.value} value={option.value} disabled={option.disabled}>
              {option.label}
            </option>
          ))}
        </select>
        <ChevronDownIcon className="dsc-icon" />
      </div>
      <FieldHelp id={helpId} help={help} error={error} />
    </div>
  );
});

type ChoiceProps = Omit<InputHTMLAttributes<HTMLInputElement>, "type" | "className" | "size"> & {
  label: ReactNode;
  description?: ReactNode;
  className?: string;
  onCheckedChange?: (checked: boolean) => void;
};

function Choice({
  kind,
  label,
  description,
  className,
  disabled,
  onChange,
  onCheckedChange,
  id,
  indeterminate,
  size,
  ...props
}: ChoiceProps & { kind: "checkbox" | "switch"; indeterminate?: boolean; size?: "sm" | "md" }) {
  const inputRef = useRef<HTMLInputElement>(null);
  useEffect(() => {
    if (inputRef.current) inputRef.current.indeterminate = !!indeterminate;
  }, [indeterminate]);
  const generated = useId();
  const inputId = id ?? generated;
  const descriptionId = description ? `${inputId}-description` : undefined;
  return (
    <label className={cx("dsc-choice", className)} data-kind={kind} data-disabled={flag(disabled)} data-size={size === "sm" ? "sm" : undefined} htmlFor={inputId}>
      <input
        {...props}
        ref={inputRef}
        id={inputId}
        aria-checked={indeterminate ? "mixed" : undefined}
        type="checkbox"
        role={kind === "switch" ? "switch" : undefined}
        disabled={disabled}
        aria-describedby={descriptionId}
        onChange={(event) => {
          onChange?.(event);
          onCheckedChange?.(event.target.checked);
        }}
      />
      {kind === "checkbox" ? (
        <span className="dsc-check-box" aria-hidden="true">
          {indeterminate ? <MinusIcon className="dsc-icon" /> : <CheckIcon className="dsc-icon" />}
        </span>
      ) : (
        <span className="dsc-switch-track" aria-hidden="true" />
      )}
      <span className="dsc-choice-text">
        <span>{label}</span>
        {description && (
          <span id={descriptionId} className="dsc-choice-description">
            {description}
          </span>
        )}
      </span>
    </label>
  );
}

export type CheckboxProps = ChoiceProps & {
  /** Some, not all, of the options below it are on. Shows a dash; a click turns all on. */
  indeterminate?: boolean;
};
/** Turns one option on or off when the choice is applied later, as in a form. */
export function Checkbox(props: CheckboxProps) {
  return <Choice {...props} kind="checkbox" />;
}

export type SwitchProps = ChoiceProps & { size?: "sm" | "md" };
/** Turns a setting on or off immediately: an ink thumb on a grey track that turns ink when on. */
export function Switch(props: SwitchProps) {
  return <Choice {...props} kind="switch" />;
}

export type RadioOption = { value: string; label: ReactNode; description?: ReactNode; disabled?: boolean };

export type RadioGroupProps = {
  label: ReactNode;
  options: RadioOption[];
  value?: string;
  defaultValue?: string;
  name?: string;
  disabled?: boolean;
  onValueChange?: (value: string) => void;
  className?: string;
};

/** Picks exactly one option from two to six that are all worth reading. */
export function RadioGroup({ label, options, value, defaultValue, name, disabled, onValueChange, className }: RadioGroupProps) {
  const generated = useId();
  const groupName = name ?? generated;
  return (
    <fieldset className={cx("dsc-radio-group", className)} disabled={disabled}>
      <legend>{label}</legend>
      {options.map((option) => {
        const inputId = `${groupName}-${option.value}`;
        const descriptionId = option.description ? `${inputId}-description` : undefined;
        return (
          <label key={option.value} className="dsc-choice" data-kind="radio" data-disabled={flag(disabled || option.disabled)} htmlFor={inputId}>
            <input
              id={inputId}
              type="radio"
              name={groupName}
              value={option.value}
              disabled={option.disabled}
              aria-describedby={descriptionId}
              {...(value !== undefined ? { checked: value === option.value } : { defaultChecked: defaultValue === option.value })}
              onChange={(event) => event.target.checked && onValueChange?.(option.value)}
            />
            <span className="dsc-check-box" aria-hidden="true" />
            <span className="dsc-choice-text">
              <span>{option.label}</span>
              {option.description && (
                <span id={descriptionId} className="dsc-choice-description">
                  {option.description}
                </span>
              )}
            </span>
          </label>
        );
      })}
    </fieldset>
  );
}

export type SegmentedOption = { value: string; label: ReactNode; icon?: ReactNode; disabled?: boolean };

export type SegmentedControlProps = {
  /** Required: names the control for assistive technology. */
  label: string;
  options: SegmentedOption[];
  value: string;
  onValueChange: (value: string) => void;
  className?: string;
};

/** Switches between two to five views or modes: square cells in one 1px frame, the chosen one raised. */
export function SegmentedControl({ label, options, value, onValueChange, className }: SegmentedControlProps) {
  const refs = useRef<Array<HTMLButtonElement | null>>([]);
  const enabled = options.filter((option) => !option.disabled);
  function onKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
    if (!step) return;
    event.preventDefault();
    const current = enabled.findIndex((option) => option.value === value);
    const next = enabled[(current + step + enabled.length) % enabled.length];
    onValueChange(next.value);
    refs.current[options.indexOf(next)]?.focus();
  }
  return (
    <div className={cx("dsc-segmented", className)} role="radiogroup" aria-label={label} onKeyDown={onKeyDown}>
      {options.map((option, index) => {
        const selected = option.value === value;
        return (
          <button
            key={option.value}
            ref={(element) => {
              refs.current[index] = element;
            }}
            type="button"
            role="radio"
            aria-checked={selected}
            tabIndex={selected ? 0 : -1}
            disabled={option.disabled}
            onClick={() => onValueChange(option.value)}
          >
            {renderIcon(option.icon)}
            {option.label}
          </button>
        );
      })}
    </div>
  );
}

export type SearchFieldProps = Omit<InputHTMLAttributes<HTMLInputElement>, "className" | "value" | "defaultValue" | "type"> & {
  /** Names the field for screen readers; shown when `showLabel` is set. */
  label: string;
  showLabel?: boolean;
  value?: string;
  defaultValue?: string;
  onValueChange?: (value: string) => void;
  /** A key hint at the end, such as "/" or "⌘K". */
  shortcut?: string;
  className?: string;
};

/** Filters what is on screen as people type: a search icon, the field and a clear button. */
export const SearchField = forwardRef<HTMLInputElement, SearchFieldProps>(function SearchField(
  { label, showLabel, value, defaultValue, onValueChange, shortcut, placeholder, className, id, ...props },
  ref,
) {
  const generated = useId();
  const fieldId = id ?? generated;
  const [inner, setInner] = useState(defaultValue ?? "");
  const current = value ?? inner;
  const set = (next: string) => {
    if (value === undefined) setInner(next);
    onValueChange?.(next);
  };
  return (
    <div className={cx("dsc-search", className)} role="search">
      <label className={showLabel ? "dsc-field-label" : "dsc-visually-hidden"} htmlFor={fieldId}>
        {label}
      </label>
      <div className="dsc-search-control">
        <SearchIcon className="dsc-icon" />
        <input
          {...props}
          ref={ref}
          id={fieldId}
          type="search"
          value={current}
          placeholder={placeholder ?? label}
          autoComplete="off"
          onChange={(event) => set(event.target.value)}
          onKeyDown={(event) => {
            props.onKeyDown?.(event);
            if (event.key === "Escape" && current) {
              event.preventDefault();
              set("");
            }
          }}
        />
        {current ? (
          <button type="button" className="dsc-search-clear" aria-label="Clear search" onClick={() => set("")}>
            <CloseIcon className="dsc-icon" />
          </button>
        ) : (
          shortcut && <kbd className="dsc-kbd">{shortcut}</kbd>
        )}
      </div>
    </div>
  );
});

export type OtpFieldProps = {
  label: ReactNode;
  /** How many characters. */
  length?: number;
  value?: string;
  onValueChange?: (value: string) => void;
  /** Called once every box is filled. */
  onComplete?: (value: string) => void;
  /** Digits only, or letters and digits. */
  mode?: "numeric" | "alphanumeric";
  help?: ReactNode;
  error?: ReactNode;
  disabled?: boolean;
  className?: string;
};

/** Takes a one-time code one character per box, with paste and arrow keys that move between boxes. */
export function OtpField({ label, length = 6, value, onValueChange, onComplete, mode = "numeric", help, error, disabled, className }: OtpFieldProps) {
  const id = useId();
  const [inner, setInner] = useState("");
  const current = (value ?? inner).slice(0, length);
  const refs = useRef<(HTMLInputElement | null)[]>([]);
  const allowed = mode === "numeric" ? /[0-9]/ : /[0-9a-z]/i;
  const helpId = help || error ? `${id}-help` : undefined;
  const set = (next: string) => {
    const clean = [...next].filter((char) => allowed.test(char)).join("").slice(0, length).toUpperCase();
    if (value === undefined) setInner(clean);
    onValueChange?.(clean);
    if (clean.length === length) onComplete?.(clean);
    return clean;
  };
  const focus = (index: number) => refs.current[Math.max(0, Math.min(length - 1, index))]?.focus();
  return (
    <fieldset className={cx("dsc-field", "dsc-otp", className)} data-invalid={flag(error)} data-disabled={flag(disabled)} aria-describedby={helpId}>
      <legend className="dsc-field-label">{label}</legend>
      <div className="dsc-otp-boxes">
        {Array.from({ length }, (_, index) => (
          <input
            key={index}
            ref={(node) => {
              refs.current[index] = node;
            }}
            aria-label={`Character ${index + 1} of ${length}`}
            inputMode={mode === "numeric" ? "numeric" : "text"}
            autoComplete={index === 0 ? "one-time-code" : "off"}
            maxLength={length}
            disabled={disabled}
            aria-invalid={error ? true : undefined}
            value={current[index] ?? ""}
            onFocus={(event) => event.target.select()}
            onChange={(event) => {
              const typed = event.target.value.replace(current[index] ?? "", "") || event.target.value;
              const next = set(current.slice(0, index) + typed + current.slice(index + 1));
              focus(Math.min(next.length, index + typed.length));
            }}
            onPaste={(event) => {
              event.preventDefault();
              const next = set(event.clipboardData.getData("text"));
              focus(next.length);
            }}
            onKeyDown={(event) => {
              if (event.key === "Backspace" && !current[index] && index > 0) {
                event.preventDefault();
                set(current.slice(0, index - 1) + current.slice(index));
                focus(index - 1);
              } else if (event.key === "ArrowLeft") {
                event.preventDefault();
                focus(index - 1);
              } else if (event.key === "ArrowRight") {
                event.preventDefault();
                focus(index + 1);
              }
            }}
          />
        ))}
      </div>
      <FieldHelp id={helpId} help={help} error={error} />
    </fieldset>
  );
}

/* ─── NumberField ────────────────────────────────────────────────────── */

export type NumberFieldProps = Omit<FieldOwnProps, "variant"> & {
  value?: number;
  defaultValue?: number;
  onValueChange?: (value: number) => void;
  min?: number;
  max?: number;
  step?: number;
  /** Shown after the number inside the frame, such as "px" or "%". */
  unit?: string;
  disabled?: boolean;
  id?: string;
  name?: string;
};

const clampTo = (value: number, min = -Infinity, max = Infinity) => Math.min(max, Math.max(min, value));
const decimals = (step: number) => (String(step).split(".")[1] ?? "").length;

/** A number with minus and plus buttons. Arrow keys step it, Page keys step by ten, Home and End go to the limits. */
export function NumberField({ label, help, error, size, className, value, defaultValue = 0, onValueChange, min, max, step = 1, unit, disabled, id, name }: NumberFieldProps) {
  const { fieldId, helpId } = useFieldIds(id, help, error);
  const [inner, setInner] = useState(defaultValue);
  const current = value ?? inner;
  const [draft, setDraft] = useState<string | null>(null);
  const set = (next: number) => {
    const clean = Number(clampTo(next, min, max).toFixed(decimals(step)));
    if (value === undefined) setInner(clean);
    onValueChange?.(clean);
  };
  const commit = () => {
    if (draft === null) return;
    const parsed = Number(draft.replace(",", "."));
    if (draft.trim() !== "" && Number.isFinite(parsed)) set(parsed);
    setDraft(null);
  };
  return (
    <div {...fieldAttrs(className, error, disabled, size, "outline")} data-kind="number">
      <label className="dsc-field-label" htmlFor={fieldId}>
        {label}
      </label>
      <div className="dsc-field-control">
        <button type="button" className="dsc-number-step" aria-label="Decrease" tabIndex={-1} disabled={disabled || (min !== undefined && current <= min)} onClick={() => set(current - step)}>
          <MinusIcon className="dsc-icon" />
        </button>
        <input
          id={fieldId}
          name={name}
          type="text"
          role="spinbutton"
          inputMode="decimal"
          autoComplete="off"
          disabled={disabled}
          aria-valuenow={current}
          aria-valuemin={min}
          aria-valuemax={max}
          aria-invalid={error ? true : undefined}
          aria-describedby={helpId}
          value={draft ?? String(current)}
          onChange={(event) => setDraft(event.target.value)}
          onBlur={commit}
          onKeyDown={(event) => {
            const jumps: Record<string, number> = { ArrowUp: step, ArrowDown: -step, PageUp: step * 10, PageDown: -step * 10 };
            if (event.key in jumps) {
              event.preventDefault();
              setDraft(null);
              set(current + jumps[event.key]);
            } else if (event.key === "Home" && min !== undefined) {
              event.preventDefault();
              set(min);
            } else if (event.key === "End" && max !== undefined) {
              event.preventDefault();
              set(max);
            } else if (event.key === "Enter") commit();
          }}
        />
        {unit && <span className="dsc-field-affix">{unit}</span>}
        <button type="button" className="dsc-number-step" aria-label="Increase" tabIndex={-1} disabled={disabled || (max !== undefined && current >= max)} onClick={() => set(current + step)}>
          <PlusIcon className="dsc-icon" />
        </button>
      </div>
      <FieldHelp id={helpId} help={help} error={error} />
    </div>
  );
}

/* ─── FileDrop ───────────────────────────────────────────────────────── */

export type FileDropProps = {
  label: ReactNode;
  /** One muted line, such as the kinds and the largest size. */
  help?: ReactNode;
  error?: ReactNode;
  /** Passed to the file input, such as "image/*,.pdf". */
  accept?: string;
  multiple?: boolean;
  disabled?: boolean;
  /** Files already chosen, listed under the drop area with a remove button each. */
  files?: File[];
  onFilesChange?: (files: File[]) => void;
  className?: string;
};

const formatBytes = (bytes: number) =>
  bytes < 1024 ? `${bytes} B` : bytes < 1024 ** 2 ? `${(bytes / 1024).toFixed(0)} KB` : `${(bytes / 1024 ** 2).toFixed(1)} MB`;

/** Takes files by drop or by browsing, and lists what was chosen. */
export function FileDrop({ label, help, error, accept, multiple, disabled, files, onFilesChange, className }: FileDropProps) {
  const id = useId();
  const [inner, setInner] = useState<File[]>([]);
  const [over, setOver] = useState(false);
  const list = files ?? inner;
  const helpId = help || error ? `${id}-help` : undefined;
  const set = (next: File[]) => {
    if (files === undefined) setInner(next);
    onFilesChange?.(next);
  };
  const add = (picked: FileList | null) => {
    if (!picked?.length) return;
    const incoming = Array.from(picked);
    set(multiple ? [...list, ...incoming] : incoming.slice(0, 1));
  };
  return (
    <div className={cx("dsc-field", "dsc-file-drop", className)} data-invalid={flag(error)} data-disabled={flag(disabled)}>
      <span className="dsc-field-label" id={`${id}-label`}>
        {label}
      </span>
      <label
        className="dsc-file-drop-area"
        data-over={flag(over)}
        onDragOver={(event) => {
          event.preventDefault();
          if (!disabled) setOver(true);
        }}
        onDragLeave={() => setOver(false)}
        onDrop={(event) => {
          event.preventDefault();
          setOver(false);
          if (!disabled) add(event.dataTransfer.files);
        }}
      >
        <input
          className="dsc-visually-hidden"
          type="file"
          accept={accept}
          multiple={multiple}
          disabled={disabled}
          aria-labelledby={`${id}-label`}
          aria-describedby={helpId}
          onChange={(event) => {
            add(event.target.files);
            event.target.value = "";
          }}
        />
        <UploadIcon className="dsc-icon" />
        <span>
          <strong>Drop {multiple ? "files" : "a file"} here</strong> or browse
        </span>
      </label>
      <FieldHelp id={helpId} help={help} error={error} />
      {list.length > 0 && (
        <ul className="dsc-file-list">
          {list.map((file, index) => (
            <li key={`${file.name}-${index}`}>
              <FileIcon className="dsc-icon" />
              <span className="dsc-file-name">{file.name}</span>
              <span className="dsc-file-size">{formatBytes(file.size)}</span>
              <button type="button" className="dsc-search-clear" aria-label={`Remove ${file.name}`} onClick={() => set(list.filter((_, i) => i !== index))}>
                <CloseIcon className="dsc-icon" />
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
