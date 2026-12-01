// Procedural geometric & halftone grid renderer for jumbo and hero headers,
// inspired by gridplayground.com. Zero dependencies, theme-aware, motion-safe.
//
// Usage:
//   <canvas class="ds-hero-grid" data-ds-grid="halftone-fade" data-seed="74" aria-hidden="true"></canvas>
//
// Presets:
//   halftone-fade   — Organic 2D noise halftone dots fading downward (Stack home)
//   swiss-cross     — Precision architectural crosses on a diagonal wave (Design system)
//   pixel-matrix    — Rounded micro-squares with calm horizontal drift (Components)
//   radar-rings     — Concentric radial pulse dots (Icons / Vectors / Sounds)
//   editorial-grain — Quiet vertical micro-dot curtain (Brand)

const PRESETS = {
  "halftone-fade": {
    shape: "dot",
    size: 10,
    gap: 4,
    scale: 0.011,
    speed: 0.14,
    threshold: 0.08,
    fade: "top",
    opacity: 0.22,
  },
  "swiss-cross": {
    shape: "cross",
    size: 12,
    gap: 8,
    scale: 0.009,
    speed: 0.1,
    threshold: 0.18,
    fade: "diagonal",
    opacity: 0.2,
  },
  "pixel-matrix": {
    shape: "square",
    size: 9,
    gap: 5,
    scale: 0.013,
    speed: 0.16,
    threshold: 0.14,
    fade: "top",
    opacity: 0.18,
  },
  "radar-rings": {
    shape: "ring",
    size: 12,
    gap: 6,
    scale: 0.012,
    speed: 0.18,
    threshold: 0.15,
    fade: "radial",
    opacity: 0.2,
  },
  "editorial-grain": {
    shape: "dot",
    size: 6,
    gap: 8,
    scale: 0.016,
    speed: 0.08,
    threshold: 0.22,
    fade: "top",
    opacity: 0.18,
  },
};

// Fast deterministic 2D value noise with smooth quintic interpolation.
function makeNoise(seed) {
  let s = (seed | 0) || 74;
  const hash = (x, y) => {
    let h = (x * 374761393 + y * 668265263 + s * 1442695041) | 0;
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    return ((h ^ (h >>> 16)) >>> 0) / 4294967295;
  };
  const fade = (t) => t * t * t * (t * (t * 6 - 15) + 10);
  const lerp = (a, b, t) => a + (b - a) * t;
  return (x, y) => {
    const xi = Math.floor(x);
    const yi = Math.floor(y);
    const xf = fade(x - xi);
    const yf = fade(y - yi);
    const n00 = hash(xi, yi);
    const n10 = hash(xi + 1, yi);
    const n01 = hash(xi, yi + 1);
    const n11 = hash(xi + 1, yi + 1);
    return lerp(lerp(n00, n10, xf), lerp(n01, n11, xf), yf);
  };
}

function fbm(noise, x, y) {
  return noise(x, y) * 0.65 + noise(x * 2.03 + 11.7, y * 2.03 + 5.3) * 0.35;
}

export function mountGrid(canvas) {
  if (!(canvas instanceof HTMLCanvasElement)) return () => {};
  const name = canvas.dataset.dsGrid || "halftone-fade";
  const preset = PRESETS[name] || PRESETS["halftone-fade"];
  const seed = Number(canvas.dataset.seed) || 74;
  const noise = makeNoise(seed);
  const ctx = canvas.getContext("2d");
  if (!ctx) return () => {};

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  let visible = true;
  let raf = 0;
  let width = 0;
  let height = 0;
  let dpr = 1;
  let color = "#1d1d1f";

  const readColor = () => {
    const style = getComputedStyle(canvas);
    color = style.color || "#1d1d1f";
  };

  const resize = () => {
    const rect = canvas.getBoundingClientRect();
    width = Math.max(1, Math.floor(rect.width));
    height = Math.max(1, Math.floor(rect.height));
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(width * dpr);
    canvas.height = Math.floor(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    readColor();
    draw(performance.now() * 0.001);
  };

  const draw = (t) => {
    ctx.clearRect(0, 0, width, height);
    ctx.fillStyle = color;
    ctx.strokeStyle = color;
    const step = preset.size + preset.gap;
    const cols = Math.ceil(width / step) + 1;
    const rows = Math.ceil(height / step) + 1;
    const cx = width * 0.5;
    const cy = height * 0.35;
    const maxDist = Math.hypot(cx, Math.max(cy, height - cy)) || 1;
    const drift = reduced.matches ? 0 : t * preset.speed;

    ctx.globalAlpha = preset.opacity;

    for (let r = 0; r < rows; r++) {
      const y = r * step + step * 0.5;
      const ny = y / height;
      for (let c = 0; c < cols; c++) {
        const x = c * step + step * 0.5;
        const nx = x / width;

        // Spatial gradient envelope
        let env = 1;
        if (preset.fade === "top") {
          env = Math.max(0, 1 - Math.pow(ny, 1.35));
        } else if (preset.fade === "diagonal") {
          env = Math.max(0, 1 - Math.pow(ny * 0.78 + nx * 0.32, 1.25));
        } else if (preset.fade === "radial") {
          const d = Math.hypot(x - cx, y - cy) / maxDist;
          const wave = 0.5 + 0.5 * Math.sin(d * 10 - drift * 2.4);
          env = Math.max(0, (1 - d * 1.15) * (0.45 + 0.55 * wave));
        }

        const n = fbm(noise, x * preset.scale + drift, y * preset.scale + drift * 0.4);
        const v = n * 0.62 + env * 0.58 - 0.18;
        if (v <= preset.threshold) continue;

        const norm = Math.min(1, (v - preset.threshold) / (1 - preset.threshold));
        const radius = (preset.size * 0.48) * norm;
        if (radius < 0.45) continue;

        if (preset.shape === "dot") {
          ctx.beginPath();
          ctx.arc(x, y, radius, 0, Math.PI * 2);
          ctx.fill();
        } else if (preset.shape === "square") {
          const s = radius * 1.75;
          const rr = Math.min(2.5, s * 0.28);
          ctx.beginPath();
          ctx.roundRect(x - s * 0.5, y - s * 0.5, s, s, rr);
          ctx.fill();
        } else if (preset.shape === "cross") {
          const arm = radius * 1.05;
          ctx.lineWidth = Math.max(1, norm * 1.5);
          ctx.beginPath();
          ctx.moveTo(x - arm, y);
          ctx.lineTo(x + arm, y);
          ctx.moveTo(x, y - arm);
          ctx.lineTo(x, y + arm);
          ctx.stroke();
        } else if (preset.shape === "ring") {
          ctx.lineWidth = Math.max(1, norm * 1.4);
          ctx.beginPath();
          ctx.arc(x, y, radius, 0, Math.PI * 2);
          ctx.stroke();
        }
      }
    }
    ctx.globalAlpha = 1;
  };

  const loop = (now) => {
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

  const onMotion = () => {
    if (reduced.matches && raf) {
      cancelAnimationFrame(raf);
      raf = 0;
      draw(0);
    } else {
      start();
    }
  };
  reduced.addEventListener("change", onMotion);

  resize();
  start();

  return () => {
    if (raf) cancelAnimationFrame(raf);
    ro.disconnect();
    io.disconnect();
    mo.disconnect();
    reduced.removeEventListener("change", onMotion);
  };
}

export function initGrids(root = document) {
  const cleanups = [];
  for (const canvas of root.querySelectorAll("canvas[data-ds-grid]")) {
    cleanups.push(mountGrid(canvas));
  }
  return () => cleanups.forEach((fn) => fn());
}

if (typeof document !== "undefined") {
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => initGrids(), { once: true });
  } else {
    initGrids();
  }
}
