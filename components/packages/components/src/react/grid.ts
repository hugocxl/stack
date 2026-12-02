// The hero grid engine: a glyph field. A dot-matrix of mono glyphs (· - = + and a rare brighter
// mark) on a fixed cell grid, in --ds-glyph at low opacity. Density and brightness fall off from
// a few soft blobs that drift slowly, edges broken up by noise, with a gentle lift under the
// pointer. The colour is read from the canvas's CSS, so a theme switch repaints it. Motion
// stops under prefers-reduced-motion (one static frame), while the canvas is off screen and
// while the tab is hidden. Glyphs are drawn from pre-rendered sprites, so a frame is cheap.
//
// design-system/system/grid.js is this file without types; keep the two the same.

/** A soft blob of glyphs. Position and radii are fractions of the field's width and height. */
export type GlyphBlob = {
  x: number;
  y: number;
  rx: number;
  ry: number;
  /** Peak strength, 0–1. */
  weight?: number;
  /** Draw a ring at this share of the radius instead of a filled blob, 0–1. */
  ring?: number;
};

export type GlyphField = {
  blobs: GlyphBlob[];
  /** Glyphs from the quietest to the brightest. */
  glyphs?: string;
  /** The rare brighter mark. Empty for none. */
  mark?: string;
  /** Row height in CSS pixels; columns are three quarters of it, like a mono cell. */
  cell?: number;
  /** How many cells may hold a glyph where the field is full, 0–1. */
  density?: number;
  /** The opacity of the brightest glyph, 0–1. */
  opacity?: number;
  /** Drift speed; 0 holds the field still. */
  drift?: number;
  /** How much noise breaks up the edges, 0–1. */
  grain?: number;
};

export type GridPreset = "current" | "contour" | "bloom" | "halftone" | "weave" | "rings" | "signal" | "lattice";
/** The first preset names, kept so existing pages keep a pattern. */
export type GridLegacyPreset = "halftone-fade" | "swiss-cross" | "pixel-matrix" | "radar-rings" | "editorial-grain";
/** @deprecated The layered grid is gone; layers are ignored. Use a preset or a GlyphField. */
export type GridLayer = Record<string, unknown>;

const B = (x: number, y: number, rx: number, ry: number, weight = 1, ring?: number): GlyphBlob => ({ x, y, rx, ry, weight, ring });

export const gridPresets: Record<GridPreset, GlyphField> = {
  // A wide dotted ellipse over the upper start and a sliver at the far edge.
  current: { blobs: [B(0.22, 0.3, 0.3, 0.42), B(1.01, 0.42, 0.05, 0.24, 0.7)] },
  // One wide band across the middle, like a horizon line.
  contour: { blobs: [B(0.5, 0.44, 0.62, 0.16), B(0.5, 0.44, 0.4, 0.5, 0.5, 0.82)], glyphs: "·-=" },
  // Two blobs that meet and part.
  bloom: { blobs: [B(0.3, 0.35, 0.26, 0.4), B(0.74, 0.62, 0.22, 0.34, 0.85)] },
  // One soft field, densest at the top, thinning towards the words.
  halftone: { blobs: [B(0.6, 0.12, 0.7, 0.55)], glyphs: "·", mark: "" },
  // Long horizontal runs of dashes.
  weave: { blobs: [B(0.3, 0.25, 0.5, 0.1), B(0.7, 0.55, 0.5, 0.08, 0.8), B(0.4, 0.82, 0.45, 0.07, 0.6)], glyphs: "-=", grain: 0.2 },
  // Concentric rings, like a ripple.
  rings: { blobs: [B(0.72, 0.42, 0.26, 0.44, 1, 0.55), B(0.72, 0.42, 0.42, 0.72, 0.7, 0.85)], glyphs: "·+" },
  // A chain of small blobs on a diagonal.
  signal: { blobs: [B(0.15, 0.2, 0.1, 0.16), B(0.36, 0.38, 0.12, 0.18, 0.9), B(0.58, 0.56, 0.12, 0.18, 0.8), B(0.82, 0.74, 0.12, 0.18, 0.7)], glyphs: "·+" },
  // A quiet even field over everything.
  lattice: { blobs: [B(0.5, 0.5, 1.2, 1.4, 0.55)], glyphs: "·+", grain: 0.15 },
};

const legacy: Record<GridLegacyPreset, GridPreset> = {
  "halftone-fade": "current",
  "swiss-cross": "signal",
  "pixel-matrix": "bloom",
  "radar-rings": "rings",
  "editorial-grain": "contour",
};

export function gridField(preset: string | undefined): GlyphField {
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
const smooth = (v: number) => v * v * (3 - 2 * v);

export type MountGridOptions = {
  preset?: GridPreset | GridLegacyPreset | string;
  /** Same seed, same field. */
  seed?: number;
  /** Your own field, or parts of one, over the preset. */
  field?: Partial<GlyphField>;
  glyphs?: string;
  density?: number;
  cell?: number;
  opacity?: number;
  drift?: number;
  /** Let the pointer lift the glyphs near it. Defaults to true. */
  pointer?: boolean;
  /** center mirrors the field around the middle, for centred headers. */
  align?: "start" | "center";
  /** @deprecated Ignored. */
  layers?: GridLayer[];
  /** @deprecated Ignored: the field no longer clears a space for the words. */
  clear?: HTMLElement | null;
};

const LEVELS = 8;

/** Draw a glyph field on the canvas and keep it drifting. Returns a function that stops it. */
export function mountGrid(canvas: HTMLCanvasElement, options: MountGridOptions = {}): () => void {
  const ctx = canvas.getContext("2d");
  if (!ctx || typeof window === "undefined") return () => {};
  const base = gridField(options.preset);
  const f: Required<GlyphField> = {
    glyphs: "·-=+",
    mark: "▪",
    cell: 12,
    density: 0.9,
    opacity: 0.34,
    drift: 1,
    grain: 0.5,
    ...base,
    ...options.field,
    ...(options.glyphs !== undefined && { glyphs: options.glyphs }),
    ...(options.density !== undefined && { density: options.density }),
    ...(options.cell !== undefined && { cell: options.cell }),
    ...(options.opacity !== undefined && { opacity: options.opacity }),
    ...(options.drift !== undefined && { drift: options.drift }),
  };
  const blobs = (f.blobs.length ? f.blobs : gridPresets.current.blobs).map((b) => (options.align === "center" ? { ...b, x: 0.5 + (b.x - 0.5) * 0.4 } : b));
  const glyphs = Array.from(f.glyphs || "·");
  const mark = Array.from(f.mark ?? "")[0] ?? "";
  const seed = options.seed ?? 74;
  const usePointer = options.pointer !== false;
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const rowH = Math.max(6, f.cell);
  const colW = Math.max(5, Math.round(rowH * 0.75));
  const radius = rowH * 11;
  let sprites: HTMLCanvasElement[][] = [];
  let width = 0;
  let height = 0;
  let dpr = 1;
  let frame = 0;
  let last = 0;
  let time = hash(seed, 3, 7) * 100;
  let visible = true;
  const pointer = { x: -1e4, y: -1e4, tx: -1e4, ty: -1e4, k: 0, tk: 0 };

  // One small canvas per glyph and brightness level, so a frame is drawImage calls only.
  const buildSprites = () => {
    const style = getComputedStyle(canvas);
    const color = style.getPropertyValue("--ds-glyph").trim() || style.getPropertyValue("--ds-ink").trim() || style.color;
    const font = style.getPropertyValue("--ds-mono").trim() || "ui-monospace, monospace";
    const chars = mark ? [...glyphs, mark] : glyphs;
    sprites = chars.map((ch) =>
      Array.from({ length: LEVELS }, (_, level) => {
        const sprite = document.createElement("canvas");
        sprite.width = Math.ceil(colW * dpr);
        sprite.height = Math.ceil(rowH * dpr);
        const c = sprite.getContext("2d")!;
        c.scale(dpr, dpr);
        c.globalAlpha = ((level + 1) / LEVELS) * (ch === mark ? Math.min(1, f.opacity * 1.8) : f.opacity);
        c.fillStyle = color;
        c.font = `400 ${Math.round(rowH * 0.9)}px ${font}`;
        c.textAlign = "center";
        c.textBaseline = "middle";
        c.fillText(ch, colW / 2, rowH / 2);
        return sprite;
      }),
    );
  };

  // The field's strength at a point, 0–1.
  const strength = (x: number, y: number, t: number) => {
    let value = 0;
    for (let n = 0; n < blobs.length; n++) {
      const b = blobs[n];
      const p = hash(n, seed, 11) * 6.283;
      const cx = (b.x + 0.025 * Math.sin(t * 0.21 + p)) * width;
      const cy = (b.y + 0.035 * Math.cos(t * 0.17 + p * 1.3)) * height;
      const dx = (x - cx) / Math.max(1, b.rx * width);
      const dy = (y - cy) / Math.max(1, b.ry * height);
      let d = Math.sqrt(dx * dx + dy * dy);
      if (b.ring !== undefined) d = Math.abs(d - b.ring) / Math.max(0.12, 1 - b.ring);
      if (d >= 1.25) continue;
      const v = smooth(clamp(1 - d)) * (b.weight ?? 1);
      if (v > value) value = v;
    }
    // Noise frays the edges and opens holes inside, but never scatters glyphs outside a blob.
    if (f.grain > 0 && value > 0) value *= 1 + (noise(x / 80 + t * 0.06, y / 80 - t * 0.04, seed) - 0.5) * 2 * f.grain;
    if (pointer.k > 0.01) {
      const dx = x - pointer.x;
      const dy = y - pointer.y;
      const d = Math.sqrt(dx * dx + dy * dy) / radius;
      if (d < 1) value += smooth(1 - d) * 0.45 * pointer.k;
    }
    return clamp(value);
  };

  const draw = () => {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (!sprites.length) return;
    const cols = Math.ceil(width / colW) + 1;
    const rows = Math.ceil(height / rowH) + 1;
    const sw = colW * dpr;
    const sh = rowH * dpr;
    for (let j = 0; j < rows; j++) {
      const y = j * rowH + rowH / 2;
      for (let i = 0; i < cols; i++) {
        const x = i * colW + colW / 2;
        const v = strength(x, y, time);
        if (v <= 0.06) continue;
        const keep = hash(i, j, seed);
        if (keep > v * f.density + 0.04) continue;
        // Quiet glyphs everywhere, the brighter ones only towards a blob's core.
        const tone = clamp(0.8 * v ** 2.5 + (hash(i, j, seed + 5) - 0.5) * 0.3);
        let g = Math.min(glyphs.length - 1, Math.floor(tone * glyphs.length));
        if (mark && hash(i, j, seed + 9) < 0.006 * v) g = glyphs.length;
        const level = Math.min(LEVELS - 1, Math.floor((0.2 + 0.8 * v) * LEVELS));
        ctx.drawImage(sprites[g][level], Math.round(i * colW * dpr), Math.round(j * rowH * dpr), sw, sh);
      }
    }
  };

  const settling = () => Math.abs(pointer.tk - pointer.k) > 0.01 || (pointer.k > 0.01 && Math.abs(pointer.tx - pointer.x) + Math.abs(pointer.ty - pointer.y) > 0.5);
  const moving = () => !reduced.matches && (f.drift > 0 || (usePointer && settling()));
  const tick = (now: number) => {
    frame = 0;
    if (!visible || document.hidden || reduced.matches) return;
    // About 24 frames a second: the drift is slow, so more would only cost battery.
    if (now - last >= 40) {
      const dt = last ? Math.min((now - last) / 1000, 0.1) : 0;
      time += dt * f.drift * 0.5;
      pointer.x += (pointer.tx - pointer.x) * 0.18;
      pointer.y += (pointer.ty - pointer.y) * 0.18;
      pointer.k += (pointer.tk - pointer.k) * 0.12;
      draw();
      last = now;
    }
    if (moving()) frame = requestAnimationFrame(tick);
  };
  const start = () => {
    if (!frame && visible && !document.hidden && moving()) {
      last = 0;
      frame = requestAnimationFrame(tick);
    }
  };
  const stop = () => {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
  };

  const resize = () => {
    const rect = canvas.getBoundingClientRect();
    width = Math.max(1, rect.width);
    height = Math.max(1, rect.height);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    buildSprites();
    draw();
  };
  const repaint = () => {
    buildSprites();
    draw();
  };
  const onMotion = () => {
    if (reduced.matches) {
      stop();
      pointer.k = pointer.tk = 0;
      draw();
    } else start();
  };
  const onPointer = (event: PointerEvent) => {
    if (reduced.matches || !visible) return;
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    const inside = x >= 0 && y >= 0 && x <= rect.width && y <= rect.height;
    if (inside && pointer.k < 0.01) {
      pointer.x = x;
      pointer.y = y;
    }
    pointer.tx = x;
    pointer.ty = y;
    pointer.tk = inside ? 1 : 0;
    start();
  };
  const onVisibility = () => (document.hidden ? stop() : start());

  const resizer = new ResizeObserver(resize);
  resizer.observe(canvas);
  const viewer = new IntersectionObserver((entries) => {
    visible = entries.some((e) => e.isIntersecting);
    if (visible) start();
    else stop();
  });
  viewer.observe(canvas);
  const themer = new MutationObserver(repaint);
  themer.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "class"] });
  reduced.addEventListener("change", onMotion);
  document.addEventListener("visibilitychange", onVisibility);
  if (usePointer) window.addEventListener("pointermove", onPointer, { passive: true });

  resize();
  start();
  document.fonts?.ready.then(repaint);

  return () => {
    stop();
    resizer.disconnect();
    viewer.disconnect();
    themer.disconnect();
    reduced.removeEventListener("change", onMotion);
    document.removeEventListener("visibilitychange", onVisibility);
    window.removeEventListener("pointermove", onPointer);
  };
}
