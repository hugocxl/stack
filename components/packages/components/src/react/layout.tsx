import { useEffect, useRef, type ComponentPropsWithoutRef, type ReactNode } from "react";
import { ChevronDownIcon } from "@hugocxl/icons/react/chevron-down";
import { VolumeIcon } from "@hugocxl/icons/react/volume";
import { VolumeOffIcon } from "@hugocxl/icons/react/volume-off";
import { ThemeToggle } from "./theme.js";
import { arrow, cx, renderIcon } from "./utils.js";

export type PageProps = Omit<ComponentPropsWithoutRef<"div">, "children"> & {
  /** The page layout. Night has one: plain. */
  layout?: "plain";
  masthead?: ReactNode;
  footer?: ReactNode;
  /** Wrap the content in the reading column with the opening space. Defaults to true. */
  column?: boolean;
  children?: ReactNode;
};

/** The Night canvas, gutter and reading column every page sits in. */
export function Page({ layout = "plain", masthead, footer, column = true, className, children, ...props }: PageProps) {
  return (
    <div {...props} className={cx("dsc-page", className)} data-layout={layout}>
      {masthead}
      <main>{column ? <article className="dsc-column dsc-opening">{children}</article> : children}</main>
      {footer}
    </div>
  );
}

/** A link in the masthead's nav: its words on wide screens, its icon (from @hugocxl/icons/react) alone on narrow ones. */
export type NavLink = { label: ReactNode; href: string; current?: boolean; icon?: ReactNode };

/** A link in the masthead's menu: an icon tile, a name and one line. */
export type MenuLink = NavLink & { description?: ReactNode };

/** More nav items than the bar holds, in a menu after the links. */
export type NavMenu = { label: ReactNode; icon?: ReactNode; items: MenuLink[] };

/** The sound switch, for sites that play @hugocxl/sounds. */
export type SoundSwitch = { on: boolean; onChange: (on: boolean) => void; label?: string };

export type MastheadProps = Omit<ComponentPropsWithoutRef<"header">, "children"> & {
  wordmark: ReactNode;
  /** Where the wordmark goes: home. */
  href?: string;
  /** Up to three items: muted sans words, each with an icon for narrow screens. */
  links?: NavLink[];
  /** More items, in a menu after the links. */
  menu?: NavMenu;
  /** The bar's one action, as a small white square button "Label →", such as Docs or GitHub. */
  pageLink?: NavLink;
  /** The sound switch. Leave it out on sites that play no sounds. */
  sound?: SoundSwitch;
  /** Defaults to true. */
  themeToggle?: boolean;
  /**
   * @deprecated Before design system 0.3 this was a row of links above the wordmark. It now
   * becomes the menu, under its label, when `menu` is not set.
   */
  nav?: { label: string; links: NavLink[] };
  /** Extra items at the end, before the switches. */
  children?: ReactNode;
};

/**
 * The fixed nav bar: the serif wordmark on the left; muted sans links, an optional menu, the page
 * link as a small white square button "Label →" and the sound and theme switches on the right.
 * Transparent at the top, it takes the blurred material and a bottom hairline once the page has
 * scrolled under it.
 */
export function Masthead({ wordmark, href = "/", links = [], menu, pageLink, sound, themeToggle = true, nav, className, children, ...props }: MastheadProps) {
  const ref = useRef<HTMLElement>(null);
  const resolvedMenu: NavMenu | undefined = menu ?? (nav ? { label: nav.label, items: nav.links } : undefined);

  useEffect(() => {
    const header = ref.current;
    if (!header) return;
    const mark = () => header.toggleAttribute("data-scrolled", window.scrollY > 0);
    mark();
    window.addEventListener("scroll", mark, { passive: true });
    // An open menu closes on a click outside it and on Escape.
    const menus = () => [...header.querySelectorAll<HTMLDetailsElement>(".dsc-menu[open]")];
    const onClick = (event: MouseEvent) => {
      for (const details of menus()) if (!details.contains(event.target as Node)) details.open = false;
    };
    const onKey = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      for (const details of menus()) {
        details.open = false;
        details.querySelector("summary")?.focus();
      }
    };
    document.addEventListener("click", onClick);
    document.addEventListener("keydown", onKey);
    return () => {
      window.removeEventListener("scroll", mark);
      document.removeEventListener("click", onClick);
      document.removeEventListener("keydown", onKey);
    };
  }, []);

  const hasNav = links.length > 0 || resolvedMenu !== undefined;
  return (
    <header {...props} ref={ref} className={cx("dsc-masthead", className)}>
      <a className="dsc-wordmark" href={href}>
        {wordmark}
      </a>
      {hasNav && (
        <nav aria-label="Main">
          {links.map((link, index) => (
            <a key={`${index}-${link.href}`} href={link.href} aria-current={link.current ? "page" : undefined}>
              {renderIcon(link.icon)}
              {link.label}
            </a>
          ))}
          {resolvedMenu && (
            <details className="dsc-menu">
              <summary>
                {renderIcon(resolvedMenu.icon)}
                {resolvedMenu.label}
                <ChevronDownIcon className="dsc-icon" />
              </summary>
              <div className="dsc-menu-panel">
                {resolvedMenu.items.map((item, index) => (
                  <a
                    key={`${index}-${item.href}`}
                    href={item.href}
                    aria-current={item.current ? "page" : undefined}
                    onClick={(event) => {
                      const details = event.currentTarget.closest("details");
                      if (details) details.open = false;
                    }}
                  >
                    {renderIcon(item.icon)}
                    <strong>{item.label}</strong>
                    {item.description && <small>{item.description}</small>}
                  </a>
                ))}
              </div>
            </details>
          )}
        </nav>
      )}
      {pageLink && (
        <a className="dsc-masthead-link" href={pageLink.href} aria-current={pageLink.current ? "page" : undefined}>
          {renderIcon(pageLink.icon)}
          {pageLink.label}
          {arrow()}
        </a>
      )}
      {children}
      {sound && (
        <button
          type="button"
          className="dsc-masthead-switch"
          aria-label={sound.label ?? "Sound"}
          aria-pressed={sound.on}
          title={sound.label ?? "Sound"}
          onClick={() => sound.onChange(!sound.on)}
        >
          {sound.on ? <VolumeIcon className="dsc-icon" /> : <VolumeOffIcon className="dsc-icon" />}
        </button>
      )}
      {themeToggle && <ThemeToggle className="dsc-masthead-switch" variant="ghost" />}
    </header>
  );
}

/** A footer item: a link, or plain words such as the copyright. */
export type FooterItem = { label: ReactNode; href?: string };

export type FooterProps = Omit<ComponentPropsWithoutRef<"footer">, "children"> & {
  /** The words at the start, such as "© 2026 Hugo Corta". */
  links: FooterItem[];
  /** The links at the end: GitHub, npm. */
  secondary?: FooterItem[];
};

/** One hairline, then small muted sans words at both ends. Never a list of projects or pages. */
export function Footer({ links, secondary = [], className, ...props }: FooterProps) {
  const group = (items: FooterItem[]) => (
    <ul>
      {items.map((item, index) => (
        <li key={index}>{item.href ? <a href={item.href}>{item.label}</a> : item.label}</li>
      ))}
    </ul>
  );
  return (
    <footer {...props} className={cx("dsc-footer", className)}>
      {group(links)}
      {secondary.length > 0 && group(secondary)}
    </footer>
  );
}
