import { useEffect, useRef, type ReactNode } from "react";
import { cx } from "./utils.js";

/* ─── HeroGrid (procedural halftone / geometric canvas, gridplayground.com-inspired) ─ */

export type HeroGridPreset = "halftone-fade" | "swiss-cross" | "pixel-matrix" | "radar-rings" | "editorial-grain";

export type HeroGridProps = {
  preset?: HeroGridPreset;
  seed?: number;
  align?: "start" | "center";
  className?: string;
  children?: ReactNode;
};

const PRESETS: Record<
  HeroGridPreset,
  { shape: "dot" | "square" | "cross" | "ring"; size: number; gap: number; scale: number; speed: number; threshold: number; fade: "top" | "diagonal" | "radial"; opacity: number }
> = {
  "halftone-fade": { shape: "dot", size: 10, gap: 4, scale: 0.011, speed: 0.14, threshold: 0.08, fade: "top", opacity: 0.22 },
  "swiss-cross": { shape: "cross", size: 12, gap: 8, scale: 0.009, speed: 0.1, threshold: 0.18, fade: "diagonal", opacity: 0.2 },
  "pixel-matrix": { shape: "square", size: 9, gap: 5, scale: 0.013, speed: 0.16, threshold: 0.14, fade: "top", opacity: 0.18 },
  "radar-rings": { shape: "ring", size: 12, gap: 6, scale: 0.012, speed: 0.18, threshold: 0.15, fade: "radial", opacity: 0.2 },
  "editorial-grain": { shape: "dot", size: 6, gap: 8, scale: 0.016, speed: 0.08, threshold: 0.22, fade: "top", opacity: 0.18 },
};

function makeNoise(seed: number) {
  const s = (seed | 0) || 74;
  const hash = (x: number, y: number) => {
    let h = (x * 374761393 + y * 668265263 + s * 1442695041) | 0;
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    return ((h ^ (h >>> 16)) >>> 0) / 4294967295;
  };
  const fade = (t: number) => t * t * t * (t * (t * 6 - 15) + 10);
  const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
  return (x: number, y: number) => {
    const xi = Math.floor(x);
    const yi = Math.floor(y);
    const xf = fade(x - xi);
    const yf = fade(y - yi);
    return lerp(lerp(hash(xi, yi), hash(xi + 1, yi), xf), lerp(hash(xi, yi + 1), hash(xi + 1, yi + 1), xf), yf);
  };
}

export function HeroGrid({ preset = "halftone-fade", seed = 74, align = "start", className, children }: HeroGridProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const cfg = PRESETS[preset] ?? PRESETS["halftone-fade"];
    const noise = makeNoise(seed);
    const fbm = (x: number, y: number) => noise(x, y) * 0.65 + noise(x * 2.03 + 11.7, y * 2.03 + 5.3) * 0.35;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");

    let visible = true;
    let raf = 0;
    let width = 0;
    let height = 0;
    let color = "#1d1d1f";

    const readColor = () => {
      color = getComputedStyle(canvas).color || "#1d1d1f";
    };

    const draw = (t: number) => {
      ctx.clearRect(0, 0, width, height);
      ctx.fillStyle = color;
      ctx.strokeStyle = color;
      const step = cfg.size + cfg.gap;
      const cols = Math.ceil(width / step) + 1;
      const rows = Math.ceil(height / step) + 1;
      const cx = width * 0.5;
      const cy = height * 0.35;
      const maxDist = Math.hypot(cx, Math.max(cy, height - cy)) || 1;
      const drift = reduced.matches ? 0 : t * cfg.speed;

      ctx.globalAlpha = cfg.opacity;
      for (let r = 0; r < rows; r++) {
        const y = r * step + step * 0.5;
        const ny = y / height;
        for (let c = 0; c < cols; c++) {
          const x = c * step + step * 0.5;
          const nx = x / width;
          let env = 1;
          if (cfg.fade === "top") env = Math.max(0, 1 - Math.pow(ny, 1.35));
          else if (cfg.fade === "diagonal") env = Math.max(0, 1 - Math.pow(ny * 0.78 + nx * 0.32, 1.25));
          else if (cfg.fade === "radial") {
            const d = Math.hypot(x - cx, y - cy) / maxDist;
            const wave = 0.5 + 0.5 * Math.sin(d * 10 - drift * 2.4);
            env = Math.max(0, (1 - d * 1.15) * (0.45 + 0.55 * wave));
          }
          const n = fbm(x * cfg.scale + drift, y * cfg.scale + drift * 0.4);
          const v = n * 0.62 + env * 0.58 - 0.18;
          if (v <= cfg.threshold) continue;
          const norm = Math.min(1, (v - cfg.threshold) / (1 - cfg.threshold));
          const radius = cfg.size * 0.48 * norm;
          if (radius < 0.45) continue;

          if (cfg.shape === "dot") {
            ctx.beginPath();
            ctx.arc(x, y, radius, 0, Math.PI * 2);
            ctx.fill();
          } else if (cfg.shape === "square") {
            const s = radius * 1.75;
            ctx.beginPath();
            ctx.roundRect(x - s * 0.5, y - s * 0.5, s, s, Math.min(2.5, s * 0.28));
            ctx.fill();
          } else if (cfg.shape === "cross") {
            const arm = radius * 1.05;
            ctx.lineWidth = Math.max(1, norm * 1.5);
            ctx.beginPath();
            ctx.moveTo(x - arm, y);
            ctx.lineTo(x + arm, y);
            ctx.moveTo(x, y - arm);
            ctx.lineTo(x, y + arm);
            ctx.stroke();
          } else if (cfg.shape === "ring") {
            ctx.lineWidth = Math.max(1, norm * 1.4);
            ctx.beginPath();
            ctx.arc(x, y, radius, 0, Math.PI * 2);
            ctx.stroke();
          }
        }
      }
      ctx.globalAlpha = 1;
    };

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      width = Math.max(1, Math.floor(rect.width));
      height = Math.max(1, Math.floor(rect.height));
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      readColor();
      draw(performance.now() * 0.001);
    };

    const loop = (now: number) => {
      if (visible && !reduced.matches) {
        draw(now * 0.001);
        raf = requestAnimationFrame(loop);
      } else {
        raf = 0;
      }
    };

    const start = () => {
      if (!raf && visible && !reduced.matches) raf = requestAnimationFrame(loop);
    };

    const ro = new ResizeObserver(resize);
    ro.observe(canvas);
    const io = new IntersectionObserver((entries) => {
      visible = entries.some((e) => e.isIntersecting);
      if (visible) start();
      else if (raf) {
        cancelAnimationFrame(raf);
        raf = 0;
      }
    });
    io.observe(canvas);
    const mo = new MutationObserver(() => {
      readColor();
      if (reduced.matches || !raf) draw(performance.now() * 0.001);
    });
    mo.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

    resize();
    start();

    return () => {
      if (raf) cancelAnimationFrame(raf);
      ro.disconnect();
      io.disconnect();
      mo.disconnect();
    };
  }, [preset, seed]);

  return (
    <section className={cx("dsc-hero-banner", className)} data-align={align === "center" ? "center" : undefined}>
      <canvas ref={canvasRef} className="dsc-hero-grid" data-preset={preset} aria-hidden="true" />
      <div className="dsc-hero-banner-inner">{children}</div>
    </section>
  );
}

/* ─── BentoGrid & BentoTile (Vector Bento layouts) ──────────────────── */

export type BentoGridProps = {
  className?: string;
  children: ReactNode;
};

export function BentoGrid({ className, children }: BentoGridProps) {
  return <div className={cx("dsc-bento", className)}>{children}</div>;
}

export type BentoTileProps = {
  span?: 4 | 6 | 8 | 12;
  rows?: 1 | 2;
  label?: string;
  title: string;
  description?: string;
  href?: string;
  visual?: ReactNode;
  className?: string;
  children?: ReactNode;
};

export function BentoTile({ span = 4, rows = 1, label, title, description, href, visual, className, children }: BentoTileProps) {
  return (
    <article
      className={cx("dsc-bento-tile", className)}
      data-span={span}
      data-rows={rows === 2 ? "2" : undefined}
    >
      {label ? <span className="dsc-label">{label}</span> : null}
      {visual ? <div className="dsc-bento-stage">{visual}</div> : null}
      {children}
      <div className="dsc-bento-copy">
        <h3>{href ? <a href={href}>{title}</a> : title}</h3>
        {description ? <p>{description}</p> : null}
      </div>
    </article>
  );
}

/* ─── DocsShell (reacticx.com-inspired calm tick-marked sidebar) ─────── */

export type DocsNavItem = {
  label: string;
  href: string;
  active?: boolean;
};

export type DocsNavGroup = {
  title: string;
  items: DocsNavItem[];
};

export type DocsShellProps = {
  sidebar: DocsNavGroup[];
  className?: string;
  children: ReactNode;
};

export function DocsShell({ sidebar, className, children }: DocsShellProps) {
  return (
    <div className={cx("dsc-docs-shell", className)}>
      <aside className="dsc-docs-sidebar" aria-label="Documentation navigation">
        {sidebar.map((group) => (
          <div className="dsc-docs-group" key={group.title}>
            <p className="dsc-docs-group-title">{group.title}</p>
            <ul className="dsc-docs-nav">
              {group.items.map((item) => (
                <li key={item.href + item.label}>
                  <a href={item.href} aria-current={item.active ? "page" : undefined}>
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </aside>
      <div className="dsc-docs-main">{children}</div>
    </div>
  );
}

/* ─── Accordion (reacticx.com-inspired calm stacked cards) ──────────── */

export type AccordionItem = {
  question: string;
  answer: ReactNode;
  open?: boolean;
};

export type AccordionProps = {
  items: AccordionItem[];
  className?: string;
};

export function Accordion({ items, className }: AccordionProps) {
  return (
    <div className={cx("dsc-accordion", className)}>
      {items.map((item) => (
        <details key={item.question} open={item.open}>
          <summary>{item.question}</summary>
          <div className="dsc-accordion-body">{item.answer}</div>
        </details>
      ))}
    </div>
  );
}
