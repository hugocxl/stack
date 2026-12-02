import { useEffect, useId, useMemo, useRef, useState, type KeyboardEvent, type ReactNode } from "react";
import { CalendarIcon } from "@hugocxl/icons/react/calendar";
import { CheckIcon } from "@hugocxl/icons/react/check";
import { ChevronDownIcon } from "@hugocxl/icons/react/chevron-down";
import { ChevronLeftIcon } from "@hugocxl/icons/react/chevron-left";
import { ChevronRightIcon } from "@hugocxl/icons/react/chevron-right";
import { cx, flag, renderIcon } from "./utils.js";

/** Closes something when a press lands outside it or Escape is pressed. */
export function useDismiss(open: boolean, close: () => void, ...refs: Array<{ current: HTMLElement | null }>) {
  useEffect(() => {
    if (!open) return;
    const onPointer = (event: PointerEvent) => {
      if (refs.every((ref) => !ref.current?.contains(event.target as Node))) close();
    };
    const onKey = (event: globalThis.KeyboardEvent) => {
      if (event.key === "Escape") close();
    };
    document.addEventListener("pointerdown", onPointer);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("pointerdown", onPointer);
      document.removeEventListener("keydown", onKey);
    };
    // The refs are stable objects; close may change identity every render.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);
}

/* ─── Combobox ───────────────────────────────────────────────────────── */

export type ComboboxOption = { value: string; label: string; description?: string; icon?: ReactNode; disabled?: boolean };

export type ComboboxProps = {
  label: ReactNode;
  options: ComboboxOption[];
  value?: string | null;
  defaultValue?: string | null;
  onValueChange?: (value: string | null) => void;
  placeholder?: string;
  help?: ReactNode;
  error?: ReactNode;
  /** What the list says when nothing matches. */
  empty?: ReactNode;
  size?: "sm" | "md" | "lg";
  disabled?: boolean;
  className?: string;
};

/** Picks one option from a long list by typing to filter it: countries, people, repositories. */
export function Combobox({
  label,
  options,
  value,
  defaultValue = null,
  onValueChange,
  placeholder = "Search",
  help,
  error,
  empty = "No matches.",
  size,
  disabled,
  className,
}: ComboboxProps) {
  const id = useId();
  const [inner, setInner] = useState<string | null>(defaultValue);
  const current = value === undefined ? inner : value;
  const selected = options.find((option) => option.value === current) ?? null;
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState<string | null>(null);
  const [active, setActive] = useState(0);
  const root = useRef<HTMLDivElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const shown = useMemo(() => {
    const q = (query ?? "").trim().toLowerCase();
    return q ? options.filter((option) => `${option.label} ${option.description ?? ""}`.toLowerCase().includes(q)) : options;
  }, [options, query]);
  const close = () => {
    setOpen(false);
    setQuery(null);
  };
  useDismiss(open, close, root);
  const choose = (option: ComboboxOption) => {
    if (option.disabled) return;
    if (value === undefined) setInner(option.value);
    onValueChange?.(option.value);
    close();
    input.current?.focus();
  };
  const move = (step: number) => {
    if (!shown.length) return;
    let next = active;
    for (let i = 0; i < shown.length; i++) {
      next = (next + step + shown.length) % shown.length;
      if (!shown[next].disabled) break;
    }
    setActive(next);
    document.getElementById(`${id}-option-${next}`)?.scrollIntoView({ block: "nearest" });
  };
  const onKeyDown = (event: KeyboardEvent<HTMLInputElement>) => {
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      if (!open) {
        setOpen(true);
        setActive(Math.max(0, shown.findIndex((option) => option.value === current)));
      } else move(event.key === "ArrowDown" ? 1 : -1);
    } else if (event.key === "Enter" && open && shown[active]) {
      event.preventDefault();
      choose(shown[active]);
    } else if (event.key === "Escape" && open) {
      event.preventDefault();
      close();
    }
  };
  const helpId = help || error ? `${id}-help` : undefined;
  return (
    <div ref={root} className={cx("dsc-field", "dsc-combobox", className)} data-invalid={flag(error)} data-disabled={flag(disabled)} data-size={size && size !== "md" ? size : undefined}>
      <label className="dsc-field-label" htmlFor={`${id}-input`}>
        {label}
      </label>
      <div className="dsc-field-control">
        {selected?.icon && query === null && <span className="dsc-field-affix">{renderIcon(selected.icon)}</span>}
        <input
          ref={input}
          id={`${id}-input`}
          role="combobox"
          aria-expanded={open}
          aria-controls={`${id}-list`}
          aria-autocomplete="list"
          aria-activedescendant={open && shown[active] ? `${id}-option-${active}` : undefined}
          aria-invalid={error ? true : undefined}
          aria-describedby={helpId}
          autoComplete="off"
          disabled={disabled}
          placeholder={placeholder}
          value={query ?? selected?.label ?? ""}
          onChange={(event) => {
            setQuery(event.target.value);
            setActive(0);
            setOpen(true);
          }}
          onFocus={(event) => event.target.select()}
          onClick={() => setOpen(true)}
          onKeyDown={onKeyDown}
        />
        <button type="button" className="dsc-number-step" tabIndex={-1} aria-label={open ? "Close the list" : "Open the list"} disabled={disabled} onClick={() => (open ? close() : (setOpen(true), input.current?.focus()))}>
          <ChevronDownIcon className="dsc-icon" />
        </button>
      </div>
      {open && (
        <div className="dsc-popover dsc-listbox" id={`${id}-list`} role="listbox" aria-label={typeof label === "string" ? label : undefined}>
          {shown.length === 0 && <p className="dsc-command-empty">{empty}</p>}
          {shown.map((option, index) => (
            <div
              key={option.value}
              id={`${id}-option-${index}`}
              role="option"
              aria-selected={option.value === current}
              aria-disabled={option.disabled || undefined}
              className="dsc-popover-item"
              data-active={flag(index === active)}
              onPointerDown={(event) => event.preventDefault()}
              onPointerMove={() => setActive(index)}
              onClick={() => choose(option)}
            >
              {renderIcon(option.icon)}
              <span>
                {option.label}
                {option.description && <small className="dsc-listbox-description">{option.description}</small>}
              </span>
              {option.value === current && <CheckIcon className="dsc-icon dsc-listbox-check" />}
            </div>
          ))}
        </div>
      )}
      {(help || error) && (
        <span id={helpId} className="dsc-field-help" data-status={error ? "error" : undefined}>
          {error || help}
        </span>
      )}
    </div>
  );
}

/* ─── Calendar ───────────────────────────────────────────────────────── */

export type DateRange = { start: Date; end: Date | null };

export type CalendarProps = {
  /** single picks a day; range picks a first and a last day. */
  mode?: "single" | "range";
  value?: Date | DateRange | null;
  defaultValue?: Date | DateRange | null;
  onValueChange?: (value: Date | DateRange | null) => void;
  /** Days before or after these cannot be picked. */
  min?: Date;
  max?: Date;
  /** Return true for days that cannot be picked, such as weekends. */
  isDisabled?: (day: Date) => boolean;
  /** A BCP 47 locale for month and weekday names. Defaults to the reader's. */
  locale?: string;
  /** 0 is Sunday, 1 is Monday. */
  weekStartsOn?: 0 | 1;
  /** Move focus to the focused day when the calendar appears, as in a picker's popover. */
  autoFocus?: boolean;
  className?: string;
};

const startOfDay = (d: Date) => new Date(d.getFullYear(), d.getMonth(), d.getDate());
const sameDay = (a: Date | null | undefined, b: Date | null | undefined) => !!a && !!b && a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate();
const addDays = (d: Date, n: number) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
const addMonths = (d: Date, n: number) => {
  const target = new Date(d.getFullYear(), d.getMonth() + n, 1);
  const last = new Date(target.getFullYear(), target.getMonth() + 1, 0).getDate();
  return new Date(target.getFullYear(), target.getMonth(), Math.min(d.getDate(), last));
};
const isRange = (v: unknown): v is DateRange => !!v && typeof v === "object" && "start" in (v as DateRange);

/** A month of days to pick one day or a range from, with arrow keys between days and Page keys between months. */
export function Calendar({ mode = "single", value, defaultValue = null, onValueChange, min, max, isDisabled, locale, weekStartsOn = 1, autoFocus, className }: CalendarProps) {
  const [inner, setInner] = useState(defaultValue);
  const current = value === undefined ? inner : value;
  const anchor = isRange(current) ? current.start : current instanceof Date ? current : null;
  const [focus, setFocus] = useState(() => startOfDay(anchor ?? new Date()));
  const [hover, setHover] = useState<Date | null>(null);
  const grid = useRef<HTMLDivElement>(null);
  const today = startOfDay(new Date());
  const monthName = new Intl.DateTimeFormat(locale, { month: "long", year: "numeric" }).format(focus);
  const dayName = new Intl.DateTimeFormat(locale, { weekday: "short" });
  const fullName = new Intl.DateTimeFormat(locale, { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  const first = new Date(focus.getFullYear(), focus.getMonth(), 1);
  const lead = (first.getDay() - weekStartsOn + 7) % 7;
  const days = Array.from({ length: 42 }, (_, i) => addDays(first, i - lead));
  const weeks = Array.from({ length: 6 }, (_, w) => days.slice(w * 7, w * 7 + 7));
  const weekdays = days.slice(0, 7).map((d) => dayName.format(d));
  const blocked = (d: Date) => (min && d < startOfDay(min)) || (max && d > startOfDay(max)) || !!isDisabled?.(d);
  const set = (next: Date | DateRange | null) => {
    if (value === undefined) setInner(next);
    onValueChange?.(next);
  };
  const pick = (day: Date) => {
    if (blocked(day)) return;
    if (mode === "single") return set(day);
    if (!isRange(current) || current.end) return set({ start: day, end: null });
    set(day < current.start ? { start: day, end: current.start } : { start: current.start, end: day });
  };
  const inRange = (d: Date) => {
    if (!isRange(current)) return false;
    const end = current.end ?? hover;
    if (!end) return false;
    const [a, b] = [startOfDay(current.start), startOfDay(end)].sort((x, y) => +x - +y);
    return d > a && d < b;
  };
  const selected = (d: Date) => (isRange(current) ? sameDay(d, current.start) || sameDay(d, current.end) : sameDay(d, current as Date | null));
  useEffect(() => {
    if (autoFocus) grid.current?.querySelector<HTMLButtonElement>("[tabindex='0']")?.focus();
    // Only on mount.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const moveFocus = (next: Date) => {
    setFocus(next);
    requestAnimationFrame(() => grid.current?.querySelector<HTMLButtonElement>("[tabindex='0']")?.focus());
  };
  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    const moves: Record<string, () => Date> = {
      ArrowLeft: () => addDays(focus, -1),
      ArrowRight: () => addDays(focus, 1),
      ArrowUp: () => addDays(focus, -7),
      ArrowDown: () => addDays(focus, 7),
      PageUp: () => addMonths(focus, event.shiftKey ? -12 : -1),
      PageDown: () => addMonths(focus, event.shiftKey ? 12 : 1),
      Home: () => addDays(focus, -((focus.getDay() - weekStartsOn + 7) % 7)),
      End: () => addDays(focus, 6 - ((focus.getDay() - weekStartsOn + 7) % 7)),
    };
    if (moves[event.key]) {
      event.preventDefault();
      moveFocus(moves[event.key]());
    }
  };
  return (
    <div className={cx("dsc-calendar", className)}>
      <div className="dsc-calendar-head">
        <p className="dsc-calendar-month" aria-live="polite">
          {monthName}
        </p>
        <button type="button" className="dsc-icon-button" data-variant="ghost" data-size="sm" aria-label="Previous month" onClick={() => setFocus(addMonths(focus, -1))}>
          <ChevronLeftIcon className="dsc-icon" />
        </button>
        <button type="button" className="dsc-icon-button" data-variant="ghost" data-size="sm" aria-label="Next month" onClick={() => setFocus(addMonths(focus, 1))}>
          <ChevronRightIcon className="dsc-icon" />
        </button>
      </div>
      <div ref={grid} role="grid" aria-label={monthName} onKeyDown={onKeyDown} onPointerLeave={() => setHover(null)}>
        <div role="row" className="dsc-calendar-row">
          {weekdays.map((name) => (
            <span key={name} role="columnheader" className="dsc-calendar-weekday" aria-label={name}>
              {name.slice(0, 2)}
            </span>
          ))}
        </div>
        {weeks.map((week, w) => (
          <div role="row" className="dsc-calendar-row" key={w}>
            {week.map((day) => {
              const outside = day.getMonth() !== focus.getMonth();
              const isSelected = selected(day);
              return (
                <span role="gridcell" key={day.toISOString()} aria-selected={isSelected || undefined}>
                  <button
                    type="button"
                    className="dsc-calendar-day"
                    tabIndex={sameDay(day, focus) ? 0 : -1}
                    aria-label={fullName.format(day)}
                    aria-current={sameDay(day, today) ? "date" : undefined}
                    aria-pressed={isSelected}
                    disabled={blocked(day)}
                    data-outside={flag(outside)}
                    data-in-range={flag(inRange(day))}
                    data-selected={flag(isSelected)}
                    onClick={() => {
                      setFocus(day);
                      pick(day);
                    }}
                    onPointerEnter={() => setHover(day)}
                  >
                    {day.getDate()}
                  </button>
                </span>
              );
            })}
          </div>
        ))}
      </div>
    </div>
  );
}

/* ─── DatePicker ─────────────────────────────────────────────────────── */

export type DatePickerProps = Omit<CalendarProps, "className"> & {
  label: ReactNode;
  placeholder?: string;
  help?: ReactNode;
  error?: ReactNode;
  size?: "sm" | "md" | "lg";
  disabled?: boolean;
  /** How the chosen day reads in the field. */
  format?: Intl.DateTimeFormatOptions;
  className?: string;
};

/** A field that opens a calendar: one day, or a first and a last day. */
export function DatePicker({ label, placeholder = "Pick a date", help, error, size, disabled, format = { day: "numeric", month: "short", year: "numeric" }, className, value, defaultValue = null, onValueChange, mode = "single", ...calendar }: DatePickerProps) {
  const id = useId();
  const [inner, setInner] = useState(defaultValue);
  const current = value === undefined ? inner : value;
  const [open, setOpen] = useState(false);
  const root = useRef<HTMLDivElement>(null);
  const trigger = useRef<HTMLButtonElement>(null);
  useDismiss(open, () => setOpen(false), root);
  const fmt = new Intl.DateTimeFormat(calendar.locale, format);
  const text = isRange(current) ? `${fmt.format(current.start)} – ${current.end ? fmt.format(current.end) : "…"}` : current instanceof Date ? fmt.format(current) : "";
  const helpId = help || error ? `${id}-help` : undefined;
  return (
    <div ref={root} className={cx("dsc-field", "dsc-date-picker", className)} data-invalid={flag(error)} data-disabled={flag(disabled)} data-size={size && size !== "md" ? size : undefined}>
      <span className="dsc-field-label" id={`${id}-label`}>
        {label}
      </span>
      <div className="dsc-field-control">
        <button
          ref={trigger}
          type="button"
          className="dsc-field-trigger"
          aria-labelledby={`${id}-label ${id}-value`}
          aria-haspopup="dialog"
          aria-expanded={open}
          aria-describedby={helpId}
          disabled={disabled}
          onClick={() => setOpen(!open)}
        >
          <span id={`${id}-value`} data-placeholder={flag(!text)}>
            {text || placeholder}
          </span>
          <CalendarIcon className="dsc-icon" />
        </button>
      </div>
      {open && (
        <div className="dsc-popover dsc-date-picker-panel" role="dialog" aria-label={typeof label === "string" ? label : "Calendar"}>
          <Calendar
            {...calendar}
            autoFocus
            mode={mode}
            value={current}
            onValueChange={(next) => {
              if (value === undefined) setInner(next);
              onValueChange?.(next);
              if (mode === "single" || (isRange(next) && next.end)) {
                setOpen(false);
                trigger.current?.focus();
              }
            }}
          />
        </div>
      )}
      {(help || error) && (
        <span id={helpId} className="dsc-field-help" data-status={error ? "error" : undefined}>
          {error || help}
        </span>
      )}
    </div>
  );
}
