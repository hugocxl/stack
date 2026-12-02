// The hero grid engine: layers of marks on a grid, each kept or dropped by a noise field whose
// phase drifts, so islands, contours and bands grow, travel and dissolve. Colours are tokens
// (`ink`, `muted`, `faint`, `rule`, or a hue) read from the canvas's CSS, so a theme switch
// repaints it. Motion stops under prefers-reduced-motion and while the canvas is off screen.
//
// design-system/system/grid.js is this file without types; keep the two the same.

export type GridShape = "dot" | "square" | "tile" | "triangle" | "star" | "ring" | "cross" | "glyph";
export type GridMode = "smooth" | "fractal" | "snakes" | "blobs" | "drift" | "fade" | "random";
export type GridZone = "full" | "diagonal" | "upper" | "lower" | "crosscurrent" | "orbit";
export type GridTone = "ink" | "muted" | "faint" | "rule" | "red" | "orange" | "yellow" | "green" | "blue" | "purple";

export type GridLayer = {
  shape: GridShape;
  mode: GridMode;
  tone: GridTone;
  /** Mark size in CSS pixels. */
  size: number;
  /** Space between marks; negative values overlap them. */
  gap: number;
  /** Width over height for squares and glyphs. */
  aspect?: number;
  /** The share of the field that is cut away, 0–100. */
  cut: number;
  /** How much a mark shrinks where the field is weak, 0–100. */
  range?: number;
  /** The share of grid cells that may hold a mark, 0–100. */
  density?: number;
  /** The size of the noise features in pixels. */
  scale: number;
  /** Drift speed; 1 is the playground's default pace. */
  speed?: number;
  zone?: GridZone;
  /** Grid offset in pixels. */
  x?: number;
  y?: number;
  /** Outline instead of fill, with this stroke width. */
  stroke?: number;
  chars?: string;
  /** Layers that share a salt share their noise, so their cuts nest. */
  salt?: number;
};

export type GridPreset = "current" | "contour" | "bloom" | "halftone" | "weave" | "rings" | "signal" | "lattice";
/** The first preset names, kept so existing pages keep a pattern. */
export type GridLegacyPreset = "halftone-fade" | "swiss-cross" | "pixel-matrix" | "radar-rings" | "editorial-grain";

const L = (layer: GridLayer): GridLayer => layer;

export const gridPresets: Record<GridPreset, GridLayer[]> = {
  // A diagonal current of pixels, a contour line, clustered dots and a triangle crosscurrent.
  current: [
    L({ shape: "square", mode: "drift", tone: "rule", zone: "diagonal", size: 14, gap: -1, cut: 42, density: 92, scale: 80 }),
    L({ shape: "square", mode: "snakes", tone: "faint", size: 5, gap: 2, cut: 66, scale: 170, salt: 2 }),
    L({ shape: "dot", mode: "blobs", tone: "muted", zone: "lower", size: 6, gap: 3, cut: 46, scale: 80, range: 32, salt: 3 }),
    L({ shape: "triangle", mode: "fractal", tone: "ink", zone: "crosscurrent", size: 18, gap: -2, density: 70, cut: 50, scale: 130, salt: 4 }),
    L({ shape: "dot", mode: "smooth", tone: "faint", zone: "crosscurrent", size: 14, gap: 3, cut: 58, density: 45, scale: 110, x: 9, y: 8, salt: 5 }),
  ],
  // Three isolines at different scales, like a survey map.
  contour: [
    L({ shape: "square", mode: "snakes", tone: "rule", size: 5, gap: 2, cut: 60, scale: 240, salt: 11 }),
    L({ shape: "square", mode: "snakes", tone: "faint", size: 5, gap: 2, cut: 64, scale: 160, salt: 12 }),
    L({ shape: "square", mode: "snakes", tone: "ink", size: 5, gap: 2, cut: 70, scale: 110, salt: 13 }),
  ],
  // Three cuts of one noise field nest into concentric blooms, with sparse pollen on top.
  bloom: [
    L({ shape: "tile", mode: "blobs", tone: "rule", size: 13, gap: 2, cut: 6, scale: 180, salt: 5 }),
    L({ shape: "tile", mode: "blobs", tone: "faint", size: 13, gap: 2, cut: 38, scale: 180, salt: 5 }),
    L({ shape: "tile", mode: "blobs", tone: "ink", size: 13, gap: 2, cut: 70, scale: 180, salt: 5 }),
    L({ shape: "dot", mode: "random", tone: "muted", size: 5, gap: 10, cut: 0, density: 8, scale: 100, x: 3, y: 3, salt: 77 }),
  ],
  // Halftone dots that grow and shrink with the field and thin out towards the bottom.
  halftone: [L({ shape: "dot", mode: "fade", tone: "faint", size: 11, gap: 2, cut: 0, range: 100, scale: 130 })],
  // Warp and weft bars with knots where they cross.
  weave: [
    L({ shape: "square", aspect: 0.3, mode: "drift", tone: "rule", size: 22, gap: 4, cut: 44, scale: 170, salt: 21 }),
    L({ shape: "square", aspect: 3.2, mode: "drift", tone: "faint", size: 6, gap: 5, cut: 52, scale: 150, salt: 22 }),
    L({ shape: "square", mode: "smooth", tone: "ink", size: 5, gap: 21, cut: 56, scale: 90, salt: 23 }),
  ],
  // Outlined rings breathing over a few solid cores.
  rings: [
    L({ shape: "ring", stroke: 1.6, mode: "smooth", tone: "faint", size: 28, gap: 4, cut: 30, range: 85, scale: 150, salt: 31 }),
    L({ shape: "dot", mode: "snakes", tone: "ink", size: 6, gap: 26, cut: 50, scale: 120, x: 14, y: 14, salt: 32 }),
  ],
  // Glyphs: a field of crosses with a winding line of slashes through it.
  signal: [
    L({ shape: "glyph", chars: "+·", mode: "fade", tone: "rule", size: 16, gap: 4, cut: 10, range: 60, scale: 160, salt: 41 }),
    L({ shape: "glyph", chars: "/\\", mode: "snakes", tone: "ink", size: 16, gap: 4, cut: 70, scale: 130, salt: 42 }),
  ],
  // A quiet dot field under clusters of four-point stars.
  lattice: [
    L({ shape: "dot", mode: "random", tone: "rule", size: 3, gap: 14, cut: 0, density: 70, range: 60, scale: 100, x: 6, y: 6, salt: 51 }),
    L({ shape: "star", mode: "blobs", tone: "faint", size: 22, gap: 4, cut: 24, range: 55, scale: 150, salt: 52 }),
  ],
};

const legacy: Record<GridLegacyPreset, GridPreset> = {
  "halftone-fade": "current",
  "swiss-cross": "signal",
  "pixel-matrix": "bloom",
  "radar-rings": "rings",
  "editorial-grain": "contour",
};

export function gridLayers(preset: string | undefined): GridLayer[] {
  const name = (legacy as Record<string, GridPreset>)[preset ?? ""] ?? preset;
  return gridPresets[name as GridPreset] ?? gridPresets.current;
}

// ─── Noise ───────────────────────────────────────────────────────────────
function hash(x: number, y: number, s: number) {
  let v = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(s, 144269);
  v = Math.imul(v ^ (v >>> 13), 1274126177);
  return ((v ^ (v >>> 16)) >>> 0) / 4294967296;
}
function noise(x: number, y: number, s: number) {
  const i = Math.floor(x);
  const j = Math.floor(y);
  let u = x - i;
  let v = y - j;
  u = u * u * (3 - 2 * u);
  v = v * v * (3 - 2 * v);
  const a = hash(i, j, s);
  const b = hash(i + 1, j, s);
  const c = hash(i, j + 1, s);
  const d = hash(i + 1, j + 1, s);
  return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v;
}
const clamp = (v: number) => (v < 0 ? 0 : v > 1 ? 1 : v);

function field(l: GridLayer, x: number, y: number, h: number, s: number, i: number, j: number, phase: number) {
  const u = x / l.scale + phase;
  const v = y / l.scale + phase * 0.41;
  const n = noise(u, v, s);
  switch (l.mode) {
    case "random": return hash(i, j, s + 19);
    case "smooth": return n;
    case "fractal": return n * 0.62 + noise(u * 2, v * 2, s + 8) * 0.26 + noise(u * 4, v * 4, s + 12) * 0.12;
    case "blobs": return clamp((n + 0.25 * noise(u * 2, v * 2, s + 3) - 0.41) * 2.3);
    case "snakes": return clamp(1 - Math.abs(n + 0.16 * noise(u * 2, v * 2, s + 9) - 0.56) * 6);
    case "drift": return clamp(0.55 + 0.33 * Math.sin(3 * v + u + 5 * n) + 0.35 * (n - 0.5));
    case "fade": return clamp(1.18 - (1.55 * y) / h + 1.15 * (n - 0.5));
    default: return n;
  }
}

function inside(zone: GridZone, x: number, y: number, w: number, h: number, s: number) {
  if (zone === "full") return true;
  let u = x / w;
  let v = y / h;
  const wobble = 0.085 * (noise(u * 7, v * 7, s) - 0.5);
  u += wobble;
  v += wobble;
  switch (zone) {
    case "diagonal": return Math.abs(v - (0.19 + 0.65 * u + 0.1 * Math.sin(u * 8))) < 0.08 + 0.12 * Math.sin(u * 3) ** 2;
    case "upper": return ((u - 0.55) / 0.5) ** 2 + ((v - 0.22) / 0.3) ** 2 < 1;
    case "lower": return ((u - 0.6) / 0.45) ** 2 + ((v - 0.72) / 0.26) ** 2 < 1;
    case "crosscurrent": return Math.abs(v - (0.64 - 0.28 * u + 0.11 * Math.sin(u * 9))) < 0.13;
    case "orbit": return ((u - 0.6) / 0.42) ** 2 + ((v - 0.48) / 0.4) ** 2 < 1;
    default: return true;
  }
}

function mark(p: Path2D, shape: GridShape, x: number, y: number, w: number, h: number) {
  const a = w / 2;
  const b = h / 2;
  switch (shape) {
    case "dot":
    case "ring":
      p.moveTo(x + a, y);
      p.arc(x, y, a, 0, Math.PI * 2);
      break;
    case "triangle":
      p.moveTo(x, y - b);
      p.lineTo(x + a, y + b);
      p.lineTo(x - a, y + b);
      p.closePath();
      break;
    case "square":
      p.rect(x - a, y - b, w, h);
      break;
    case "tile":
      p.roundRect(x - a, y - b, w, h, w * 0.28);
      break;
    case "cross": {
      const t = Math.max(1, w * 0.16);
      p.rect(x - a, y - t / 2, w, t);
      p.rect(x - t / 2, y - b, t, h);
      break;
    }
    case "star":
      p.moveTo(x, y - b);
      p.quadraticCurveTo(x + a * 0.16, y - b * 0.16, x + a, y);
      p.quadraticCurveTo(x + a * 0.16, y + b * 0.16, x, y + b);
      p.quadraticCurveTo(x - a * 0.16, y + b * 0.16, x - a, y);
      p.quadraticCurveTo(x - a * 0.16, y - b * 0.16, x, y - b);
      p.closePath();
      break;
    case "glyph":
      break;
  }
}

function moving(l: GridLayer) {
  return (l.speed ?? 1) > 0 && l.mode !== "random" && (l.cut > 0 || (l.range ?? 0) > 0);
}

export type MountGridOptions = {
  preset?: string;
  seed?: number;
  layers?: GridLayer[];
  /** Content the grid keeps clear of: the canvas gets --dsc-grid-clear, where that text ends. */
  clear?: HTMLElement | null;
};

/** How far from the canvas's left edge the words in `clear` reach, in pixels. */
function textEdge(canvas: HTMLCanvasElement, clear: HTMLElement) {
  const left = canvas.getBoundingClientRect().left;
  const walker = document.createTreeWalker(clear, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  let right = 0;
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    if (!node.textContent?.trim()) continue;
    range.selectNodeContents(node);
    for (const rect of range.getClientRects()) right = Math.max(right, rect.right);
  }
  for (const control of clear.querySelectorAll("a, button")) right = Math.max(right, control.getBoundingClientRect().right);
  return right ? right - left : 0;
}

/** Draw a hero grid on the canvas and keep it moving. Returns a function that stops it. */
export function mountGrid(canvas: HTMLCanvasElement, options: MountGridOptions = {}): () => void {
  const ctx = canvas.getContext("2d");
  if (!ctx || typeof window === "undefined") return () => {};
  const layers = (options.layers ?? gridLayers(options.preset)).map((l, index) => ({ ...l, salt: l.salt ?? 101 * index }));
  const seed = options.seed ?? 74;
  const phases = layers.map(() => 0);
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const animated = layers.some(moving);
  let colors: Record<string, string> = {};
  let font = "sans-serif";
  let width = 0;
  let height = 0;
  let frame = 0;
  let last = 0;
  let visible = true;

  const readColors = () => {
    const style = getComputedStyle(canvas);
    colors = {};
    for (const l of layers) colors[l.tone] ||= style.getPropertyValue(`--ds-${l.tone}`).trim() || style.color;
    font = style.getPropertyValue("--ds-sans").trim() || "sans-serif";
  };

  const draw = () => {
    ctx.clearRect(0, 0, width, height);
    layers.forEach((l, index) => {
      const s = seed + (l.salt ?? 0);
      const h = l.size;
      const w = l.size * (l.shape === "square" || l.shape === "glyph" ? l.aspect ?? 1 : 1);
      const dx = Math.max(3, w + l.gap);
      const dy = Math.max(3, h + l.gap);
      const ox = l.x ?? 0;
      const oy = l.y ?? 0;
      const density = (l.density ?? 100) / 100;
      const cut = l.cut / 100;
      const range = (l.range ?? 0) / 100;
      const zone = l.zone ?? "full";
      const phase = phases[index];
      const path = new Path2D();
      const glyphs: [string, number, number, number, number][] = [];
      const chars = Array.from(l.chars ?? "+");
      for (let j = Math.floor((-h - oy) / dy); j <= (height + h - oy) / dy; j++) {
        const y = j * dy + oy;
        for (let i = Math.floor((-w - ox) / dx); i <= (width + w - ox) / dx; i++) {
          const x = i * dx + ox;
          if (density < 1 && hash(i, j, s + 1) >= density) continue;
          if (!inside(zone, x, y, width, height, s)) continue;
          const f = field(l, x, y, height, s, i, j, phase);
          if (f < cut) continue;
          const k = 1 - (1 - f) * range;
          if (h * k < 0.35) continue;
          if (l.shape === "glyph") glyphs.push([chars[Math.floor(hash(i, j, s + 34) * chars.length)], x, y, Math.max(1, Math.round(h * k)), w * k]);
          else mark(path, l.shape, x, y, w * k, h * k);
        }
      }
      ctx.fillStyle = ctx.strokeStyle = colors[l.tone];
      if (l.shape === "glyph") {
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        let size = 0;
        for (const [ch, x, y, gh, gw] of glyphs) {
          if (gh !== size) ctx.font = `500 ${(size = gh)}px ${font}`;
          ctx.fillText(ch, x, y, gw);
        }
      } else if (l.shape === "ring" || l.stroke) {
        ctx.lineWidth = l.stroke ?? 1.5;
        ctx.stroke(path);
      } else ctx.fill(path);
    });
  };

  const tick = (now: number) => {
    frame = 0;
    if (!visible || reduced.matches) return;
    // About 30 frames a second, like the playground: smooth enough, half the work.
    if (now - last >= 32) {
      const dt = last ? Math.min((now - last) / 1000, 0.1) : 0;
      layers.forEach((l, index) => {
        if (moving(l)) phases[index] += dt * (l.speed ?? 1) * 0.32;
      });
      draw();
      last = now;
    }
    frame = requestAnimationFrame(tick);
  };
  const start = () => {
    if (!frame && animated && visible && !reduced.matches) {
      last = 0;
      frame = requestAnimationFrame(tick);
    }
  };
  const stop = () => {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
  };

  const keepClear = () => {
    if (options.clear) canvas.style.setProperty("--dsc-grid-clear", `${Math.round(textEdge(canvas, options.clear) + 24)}px`);
  };
  const resize = () => {
    keepClear();
    const rect = canvas.getBoundingClientRect();
    width = Math.max(1, rect.width);
    height = Math.max(1, rect.height);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    draw();
  };
  const repaint = () => {
    readColors();
    draw();
  };
  const onMotion = () => (reduced.matches ? stop() : start());

  const resizer = new ResizeObserver(resize);
  resizer.observe(canvas);
  const viewer = new IntersectionObserver((entries) => {
    visible = entries.some((e) => e.isIntersecting);
    if (visible) start();
    else stop();
  });
  viewer.observe(canvas);
  const themer = new MutationObserver(repaint);
  themer.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  const scheme = window.matchMedia("(prefers-color-scheme: dark)");
  scheme.addEventListener("change", repaint);
  reduced.addEventListener("change", onMotion);

  readColors();
  resize();
  start();
  document.fonts?.ready.then(keepClear);

  return () => {
    stop();
    resizer.disconnect();
    viewer.disconnect();
    themer.disconnect();
    scheme.removeEventListener("change", repaint);
    reduced.removeEventListener("change", onMotion);
  };
}
