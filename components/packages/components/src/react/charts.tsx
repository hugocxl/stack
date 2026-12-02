// Charts: thin marks, hairline axes with mono ticks, square bars, a legend for two or more
// series, a hover layer on every plot and a table for assistive technology. Series are
// monochrome: --dsc-chart-1 to 4 run from ink to a dim grey (lines past the second also dash),
// and the one series a chart is about can be highlighted in the yellow signal. A fifth series
// and beyond are drawn in the dimmest grey, so fold small ones into "Other" before they get there.
import { useEffect, useId, useMemo, useRef, useState, type CSSProperties, type ReactNode } from "react";
import { cx } from "./utils.js";

export type ChartSeries = { key: string; label: string };
export type ChartDatum = { label: string } & Record<string, number | string>;

type Format = (value: number) => string;
const defaultFormat: Format = (v) => (Math.abs(v) >= 10000 ? new Intl.NumberFormat(undefined, { notation: "compact", maximumFractionDigits: 1 }).format(v) : new Intl.NumberFormat().format(v));
const greys = (index: number) => `var(--dsc-chart-${Math.min(index, 3) + 1})`;
/** The colour of series `index`; the highlighted one is the signal, the rest step down the greys. */
const paint = (index: number, key?: string, highlight?: string) => (highlight === undefined ? greys(index) : key === highlight ? "var(--dsc-series-highlight)" : greys(index + 1));
const dashFor = (index: number) => (index === 2 ? "6 4" : index >= 3 ? "1 4" : undefined);

function useWidth<T extends HTMLElement>() {
  const ref = useRef<T>(null);
  const [width, setWidth] = useState(0);
  useEffect(() => {
    const node = ref.current;
    if (!node) return;
    const observer = new ResizeObserver(([entry]) => setWidth(Math.round(entry.contentRect.width)));
    observer.observe(node);
    setWidth(Math.round(node.getBoundingClientRect().width));
    return () => observer.disconnect();
  }, []);
  return [ref, width] as const;
}

/** Round axis steps: 1, 2 or 5 times a power of ten. */
function niceTicks(max: number, min = 0, count = 4) {
  const span = Math.max(1e-9, max - min);
  const raw = span / count;
  const power = 10 ** Math.floor(Math.log10(raw));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * power).find((s) => s >= raw) ?? raw;
  const lo = Math.floor(min / step) * step;
  const hi = Math.ceil(max / step) * step;
  const ticks: number[] = [];
  for (let v = lo; v <= hi + step / 2; v += step) ticks.push(Number(v.toFixed(10)));
  return ticks;
}

function Legend({ series, highlight }: { series: ChartSeries[]; highlight?: string }) {
  if (series.length < 2) return null;
  return (
    <ul className="dsc-chart-legend">
      {series.map((s, i) => (
        <li key={s.key}>
          <span className="dsc-chart-swatch" style={{ background: paint(i, s.key, highlight) }} aria-hidden="true" />
          {s.label}
        </li>
      ))}
    </ul>
  );
}

function DataTable({ caption, data, series, format }: { caption: string; data: ChartDatum[]; series: ChartSeries[]; format: Format }) {
  return (
    <table className="dsc-visually-hidden">
      <caption>{caption}</caption>
      <thead>
        <tr>
          <th scope="col">Label</th>
          {series.map((s) => (
            <th scope="col" key={s.key}>
              {s.label}
            </th>
          ))}
        </tr>
      </thead>
      <tbody>
        {data.map((d) => (
          <tr key={d.label}>
            <th scope="row">{d.label}</th>
            {series.map((s) => (
              <td key={s.key}>{format(Number(d[s.key] ?? 0))}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

type Tip = { x: number; y: number; title: ReactNode; rows: { label: string; value: string; color: string }[] } | null;

function Tooltip({ tip, width }: { tip: Tip; width: number }) {
  if (!tip) return null;
  const left = Math.min(Math.max(tip.x, 70), Math.max(70, width - 70));
  return (
    <div className="dsc-chart-tooltip" style={{ left, top: tip.y }} aria-hidden="true">
      <p className="dsc-chart-tooltip-title">{tip.title}</p>
      {tip.rows.map((row) => (
        <p key={row.label} className="dsc-chart-tooltip-row">
          <span className="dsc-chart-swatch" style={{ background: row.color }} />
          <span>{row.label}</span>
          <strong>{row.value}</strong>
        </p>
      ))}
    </div>
  );
}

type ChartFrameProps = { title?: ReactNode; description?: ReactNode; className?: string; children: ReactNode; label: string };

function ChartFrame({ title, description, className, children, label }: ChartFrameProps) {
  return (
    <figure className={cx("dsc-chart", className)} aria-label={label}>
      {(title || description) && (
        <figcaption className="dsc-chart-head">
          {title && <p className="dsc-chart-title">{title}</p>}
          {description && <p className="dsc-chart-description">{description}</p>}
        </figcaption>
      )}
      {children}
    </figure>
  );
}

/* ─── LineChart and AreaChart ────────────────────────────────────────── */

export type LineChartProps = {
  data: ChartDatum[];
  series: ChartSeries[];
  /** A sentence for assistive technology, such as "Visits per day, last two weeks". */
  label: string;
  title?: ReactNode;
  description?: ReactNode;
  height?: number;
  format?: Format;
  /** A wash under each line, to show volume. */
  area?: boolean;
  /** Stack the areas, so the top line is the total. */
  stacked?: boolean;
  /** Draw curves through the points instead of straight segments. */
  curve?: boolean;
  /** The key of the series the chart is about: drawn in the yellow signal, the rest in greys. */
  highlight?: string;
  className?: string;
};

function pathFor(points: [number, number][], curve?: boolean) {
  if (!points.length) return "";
  if (!curve || points.length < 3) return points.map(([x, y], i) => `${i ? "L" : "M"}${x},${y}`).join("");
  // Monotone-ish cubic: control points a third of the way along, with neighbour slopes.
  let d = `M${points[0][0]},${points[0][1]}`;
  for (let i = 0; i < points.length - 1; i++) {
    const [x0, y0] = points[i - 1] ?? points[i];
    const [x1, y1] = points[i];
    const [x2, y2] = points[i + 1];
    const [x3, y3] = points[i + 2] ?? points[i + 1];
    const c1 = [x1 + (x2 - x0) / 6, y1 + (y2 - y0) / 6];
    const c2 = [x2 - (x3 - x1) / 6, y2 - (y3 - y1) / 6];
    d += `C${c1[0]},${c1[1]} ${c2[0]},${c2[1]} ${x2},${y2}`;
  }
  return d;
}

/** Change over time for one to four series, with a crosshair that reads every value at a point. */
export function LineChart({ data, series, label, title, description, height = 240, format = defaultFormat, area, stacked, curve, highlight, className }: LineChartProps) {
  const [ref, width] = useWidth<HTMLDivElement>();
  const [hover, setHover] = useState<number | null>(null);
  const pad = { top: 12, right: 12, bottom: 28, left: 44 };
  const innerW = Math.max(0, width - pad.left - pad.right);
  const innerH = height - pad.top - pad.bottom;
  const values = useMemo(() => {
    const totals = data.map(() => 0);
    return series.map((s) =>
      data.map((d, i) => {
        const v = Number(d[s.key] ?? 0);
        if (!stacked) return [0, v] as const;
        const base = totals[i];
        totals[i] += v;
        return [base, totals[i]] as const;
      }),
    );
  }, [data, series, stacked]);
  const max = Math.max(0, ...values.flat().map(([, v]) => v));
  const ticks = niceTicks(max);
  const top = ticks[ticks.length - 1] || 1;
  const x = (i: number) => pad.left + (data.length < 2 ? innerW / 2 : (i / (data.length - 1)) * innerW);
  const y = (v: number) => pad.top + innerH - (v / top) * innerH;
  const every = Math.max(1, Math.ceil(data.length / Math.max(1, Math.floor(innerW / 64))));
  const tip: Tip =
    hover === null
      ? null
      : {
          x: x(hover),
          y: pad.top,
          title: data[hover].label,
          rows: series.map((s, i) => ({ label: s.label, value: format(Number(data[hover][s.key] ?? 0)), color: paint(i, s.key, highlight) })),
        };
  return (
    <ChartFrame title={title} description={description} className={className} label={label}>
      <div ref={ref} className="dsc-chart-plot" style={{ height }}>
        {width > 0 && (
          <svg width={width} height={height} role="img" aria-label={label}>
            {ticks.map((t) => (
              <g key={t}>
                <line className="dsc-chart-grid" x1={pad.left} x2={width - pad.right} y1={y(t)} y2={y(t)} />
                <text className="dsc-chart-axis" x={pad.left - 8} y={y(t)} dy="0.32em" textAnchor="end">
                  {format(t)}
                </text>
              </g>
            ))}
            {data.map((d, i) =>
              i % every === 0 ? (
                <text key={d.label} className="dsc-chart-axis" x={x(i)} y={height - 8} textAnchor={i === 0 && data.length > 1 ? "start" : i === data.length - 1 && data.length > 1 ? "end" : "middle"}>
                  {d.label}
                </text>
              ) : null,
            )}
            {area &&
              values.map((points, si) => {
                const upper = points.map(([, v], i) => [x(i), y(v)] as [number, number]);
                const lower = points.map(([b], i) => [x(i), y(b)] as [number, number]).reverse();
                const d = `${pathFor(upper, curve)}L${lower.map(([px, py]) => `${px},${py}`).join("L")}Z`;
                return <path key={series[si].key} d={d} fill={paint(si, series[si].key, highlight)} className="dsc-chart-area" />;
              })}
            {values.map((points, si) => (
              <path key={series[si].key} d={pathFor(points.map(([, v], i) => [x(i), y(v)]), curve)} stroke={paint(si, series[si].key, highlight)} strokeDasharray={series[si].key === highlight ? undefined : dashFor(si)} className="dsc-chart-line" data-highlight={series[si].key === highlight ? "" : undefined} />
            ))}
            {hover !== null && (
              <g>
                <line className="dsc-chart-crosshair" x1={x(hover)} x2={x(hover)} y1={pad.top} y2={pad.top + innerH} />
                {values.map((points, si) => (
                  <circle key={series[si].key} className="dsc-chart-dot" cx={x(hover)} cy={y(points[hover][1])} r={3.5} fill={paint(si, series[si].key, highlight)} />
                ))}
              </g>
            )}
            <rect
              x={pad.left}
              y={pad.top}
              width={innerW}
              height={innerH}
              fill="transparent"
              onPointerMove={(event) => {
                const box = (event.currentTarget.ownerSVGElement as SVGSVGElement).getBoundingClientRect();
                const i = Math.round(((event.clientX - box.left - pad.left) / Math.max(1, innerW)) * (data.length - 1));
                setHover(Math.max(0, Math.min(data.length - 1, i)));
              }}
              onPointerLeave={() => setHover(null)}
            />
          </svg>
        )}
        <Tooltip tip={tip} width={width} />
      </div>
      <Legend series={series} highlight={highlight} />
      <DataTable caption={label} data={data} series={series} format={format} />
    </ChartFrame>
  );
}

/** Volume over time: a line chart with a wash under each line, stacked when the parts make a whole. */
export function AreaChart(props: Omit<LineChartProps, "area">) {
  return <LineChart {...props} area />;
}

/* ─── BarChart ───────────────────────────────────────────────────────── */

export type BarChartProps = {
  data: ChartDatum[];
  series: ChartSeries[];
  label: string;
  title?: ReactNode;
  description?: ReactNode;
  height?: number;
  format?: Format;
  /** Stack the series in one bar per label; otherwise they stand side by side. */
  stacked?: boolean;
  /** Bars along the horizontal, for long labels or a ranking. */
  horizontal?: boolean;
  /** Show each bar's value at its end (single series only). */
  showValues?: boolean;
  /** The key of the series the chart is about: drawn in the yellow signal, the rest in greys. */
  highlight?: string;
  className?: string;
};

/** Compares amounts across labels, grouped or stacked, upright or lying down. */
export function BarChart({ data, series, label, title, description, height, format = defaultFormat, stacked, horizontal, showValues, highlight, className }: BarChartProps) {
  const [ref, width] = useWidth<HTMLDivElement>();
  const [hover, setHover] = useState<number | null>(null);
  const h = height ?? (horizontal ? data.length * 36 + 36 : 240);
  const pad = horizontal ? { top: 4, right: showValues ? 56 : 16, bottom: 24, left: Math.min(160, Math.max(64, ...data.map((d) => d.label.length * 7 + 12))) } : { top: 16, right: 12, bottom: 28, left: 44 };
  const innerW = Math.max(0, width - pad.left - pad.right);
  const innerH = h - pad.top - pad.bottom;
  const totals = data.map((d) => series.reduce((sum, s) => sum + Number(d[s.key] ?? 0), 0));
  const max = stacked ? Math.max(0, ...totals) : Math.max(0, ...data.flatMap((d) => series.map((s) => Number(d[s.key] ?? 0))));
  const ticks = niceTicks(max);
  const top = ticks[ticks.length - 1] || 1;
  const band = (horizontal ? innerH : innerW) / Math.max(1, data.length);
  const groups = stacked ? 1 : series.length;
  const thick = Math.min(24, Math.max(4, (band * 0.7 - (groups - 1) * 2) / groups));
  const scale = (v: number) => (v / top) * (horizontal ? innerW : innerH);
  const tip: Tip =
    hover === null
      ? null
      : {
          x: horizontal ? pad.left + scale(stacked ? totals[hover] : Number(data[hover][series[0].key])) / 2 : pad.left + band * (hover + 0.5),
          y: horizontal ? pad.top + band * hover : pad.top,
          title: data[hover].label,
          rows: series.map((s, i) => ({ label: s.label, value: format(Number(data[hover][s.key] ?? 0)), color: paint(i, s.key, highlight) })),
        };
  // A square bar: no rounded ends.
  const bar = (x0: number, y0: number, w: number, len: number) => {
    if (len <= 0) return "";
    if (horizontal) return `M${x0},${y0}h${len}v${w}h${-len}Z`;
    return `M${x0},${y0}v${-len}h${w}v${len}Z`;
  };
  return (
    <ChartFrame title={title} description={description} className={className} label={label}>
      <div ref={ref} className="dsc-chart-plot" style={{ height: h }}>
        {width > 0 && (
          <svg width={width} height={h} role="img" aria-label={label}>
            {ticks.map((t) =>
              horizontal ? (
                <g key={t}>
                  <line className="dsc-chart-grid" x1={pad.left + scale(t)} x2={pad.left + scale(t)} y1={pad.top} y2={pad.top + innerH} />
                  <text className="dsc-chart-axis" x={pad.left + scale(t)} y={h - 6} textAnchor="middle">
                    {format(t)}
                  </text>
                </g>
              ) : (
                <g key={t}>
                  <line className="dsc-chart-grid" x1={pad.left} x2={width - pad.right} y1={pad.top + innerH - scale(t)} y2={pad.top + innerH - scale(t)} />
                  <text className="dsc-chart-axis" x={pad.left - 8} y={pad.top + innerH - scale(t)} dy="0.32em" textAnchor="end">
                    {format(t)}
                  </text>
                </g>
              ),
            )}
            {data.map((d, di) => {
              const center = (horizontal ? pad.top : pad.left) + band * (di + 0.5);
              let acc = 0;
              return (
                <g key={d.label} data-dim={hover !== null && hover !== di ? "" : undefined} className="dsc-chart-bars">
                  {series.map((s, si) => {
                    const v = Number(d[s.key] ?? 0);
                    const len = scale(v);
                    const offset = stacked ? -thick / 2 : -((groups * thick + (groups - 1) * 2) / 2) + si * (thick + 2);
                    const base = stacked ? scale(acc) + (acc > 0 ? 2 : 0) : 0;
                    acc += v;
                    const shown = Math.max(0, len - (stacked && base > 0 ? 2 : 0));
                    return horizontal ? (
                      <path key={s.key} d={bar(pad.left + base, center + offset, thick, shown)} fill={paint(si, s.key, highlight)} />
                    ) : (
                      <path key={s.key} d={bar(center + offset, pad.top + innerH - base, thick, shown)} fill={paint(si, s.key, highlight)} />
                    );
                  })}
                  {showValues && series.length === 1 && (
                    <text
                      className="dsc-chart-value"
                      x={horizontal ? pad.left + scale(totals[di]) + 6 : center}
                      y={horizontal ? center : pad.top + innerH - scale(totals[di]) - 6}
                      dy={horizontal ? "0.32em" : 0}
                      textAnchor={horizontal ? "start" : "middle"}
                    >
                      {format(totals[di])}
                    </text>
                  )}
                  <text className="dsc-chart-axis" x={horizontal ? pad.left - 8 : center} y={horizontal ? center : h - 8} dy={horizontal ? "0.32em" : 0} textAnchor={horizontal ? "end" : "middle"}>
                    {d.label}
                  </text>
                  <rect
                    x={horizontal ? pad.left : center - band / 2}
                    y={horizontal ? center - band / 2 : pad.top}
                    width={horizontal ? innerW : band}
                    height={horizontal ? band : innerH}
                    fill="transparent"
                    onPointerEnter={() => setHover(di)}
                    onPointerLeave={() => setHover(null)}
                  />
                </g>
              );
            })}
            <line className="dsc-chart-baseline" x1={pad.left} x2={horizontal ? pad.left : width - pad.right} y1={horizontal ? pad.top : pad.top + innerH} y2={pad.top + innerH} />
          </svg>
        )}
        <Tooltip tip={tip} width={width} />
      </div>
      <Legend series={series} highlight={highlight} />
      <DataTable caption={label} data={data} series={series} format={format} />
    </ChartFrame>
  );
}

/* ─── PieChart ───────────────────────────────────────────────────────── */

export type PieSlice = { label: string; value: number };

export type PieChartProps = {
  /** Two to five parts of one whole. Fold the rest into "Other". */
  data: PieSlice[];
  label: string;
  title?: ReactNode;
  description?: ReactNode;
  size?: number;
  format?: Format;
  /** The words under the total in the middle. */
  centerLabel?: ReactNode;
  /** The label of the slice the chart is about: drawn in the yellow signal, the rest in greys. */
  highlight?: string;
  className?: string;
};

/** Parts of one whole as a ring, with the total in the middle and each part in the legend. */
export function PieChart({ data, label, title, description, size = 200, format = defaultFormat, centerLabel = "Total", highlight, className }: PieChartProps) {
  const [hover, setHover] = useState<number | null>(null);
  const total = data.reduce((sum, d) => sum + d.value, 0) || 1;
  const r = size / 2;
  const inner = r * 0.64;
  const gap = 2 / r; // 2px surface gap, as an angle
  let angle = -Math.PI / 2;
  const arcs = data.map((d, i) => {
    const sweep = (d.value / total) * Math.PI * 2;
    const a0 = angle + (data.length > 1 ? gap / 2 : 0);
    const a1 = angle + sweep - (data.length > 1 ? gap / 2 : 0);
    angle += sweep;
    const large = a1 - a0 > Math.PI ? 1 : 0;
    const p = (a: number, rad: number) => `${r + rad * Math.cos(a)},${r + rad * Math.sin(a)}`;
    const d0 = data.length === 1 ? `M${p(0, r)}A${r},${r} 0 1 1 ${p(Math.PI, r)}A${r},${r} 0 1 1 ${p(0, r)}M${p(0, inner)}A${inner},${inner} 0 1 0 ${p(Math.PI, inner)}A${inner},${inner} 0 1 0 ${p(0, inner)}Z` : `M${p(a0, r)}A${r},${r} 0 ${large} 1 ${p(a1, r)}L${p(a1, inner)}A${inner},${inner} 0 ${large} 0 ${p(a0, inner)}Z`;
    return { d: d0, color: paint(i, d.label, highlight), datum: d };
  });
  const shown = hover === null ? null : data[hover];
  return (
    <ChartFrame title={title} description={description} className={cx("dsc-pie", className)} label={label}>
      <div className="dsc-pie-body">
        <div className="dsc-pie-ring" style={{ width: size, height: size }}>
          <svg width={size} height={size} role="img" aria-label={label}>
            {arcs.map((arc, i) => (
              <path key={arc.datum.label} d={arc.d} fill={arc.color} fillRule="evenodd" data-dim={hover !== null && hover !== i ? "" : undefined} onPointerEnter={() => setHover(i)} onPointerLeave={() => setHover(null)} />
            ))}
          </svg>
          <div className="dsc-pie-center" aria-hidden="true">
            <strong>{format(shown ? shown.value : total)}</strong>
            <span>{shown ? `${shown.label} · ${Math.round((shown.value / total) * 100)}%` : centerLabel}</span>
          </div>
        </div>
        <ul className="dsc-chart-legend" data-layout="column">
          {data.map((d, i) => (
            <li key={d.label} onPointerEnter={() => setHover(i)} onPointerLeave={() => setHover(null)}>
              <span className="dsc-chart-swatch" style={{ background: arcs[i].color }} aria-hidden="true" />
              <span>{d.label}</span>
              <span className="dsc-chart-legend-value">{format(d.value)}</span>
              <span className="dsc-chart-legend-share">{Math.round((d.value / total) * 100)}%</span>
            </li>
          ))}
        </ul>
      </div>
    </ChartFrame>
  );
}

/* ─── RadarChart ─────────────────────────────────────────────────────── */

export type RadarChartProps = {
  /** One row per axis: { label: "Speed", a: 4, b: 3 }. Three to eight axes. */
  data: ChartDatum[];
  /** One to three series; more turn the web into noise. */
  series: ChartSeries[];
  label: string;
  title?: ReactNode;
  description?: ReactNode;
  /** The value at the outer ring. Defaults to the largest value, rounded up. */
  max?: number;
  size?: number;
  format?: Format;
  /** The key of the series the chart is about: drawn in the yellow signal, the rest in greys. */
  highlight?: string;
  className?: string;
};

/** Compares a few things across several qualities at once, as overlapping shapes on a web. */
export function RadarChart({ data, series, label, title, description, max, size = 280, format = defaultFormat, highlight, className }: RadarChartProps) {
  const [hover, setHover] = useState<number | null>(null);
  const top = max ?? (niceTicks(Math.max(...data.flatMap((d) => series.map((s) => Number(d[s.key] ?? 0)))), 0, 4).at(-1) || 1);
  const c = size / 2;
  const r = c - 36;
  const point = (i: number, v: number) => {
    const a = -Math.PI / 2 + (i / data.length) * Math.PI * 2;
    return [c + Math.cos(a) * r * (v / top), c + Math.sin(a) * r * (v / top)] as const;
  };
  const rings = [0.25, 0.5, 0.75, 1];
  return (
    <ChartFrame title={title} description={description} className={className} label={label}>
      <div className="dsc-chart-plot dsc-radar" style={{ width: size, height: size }}>
        <svg width={size} height={size} role="img" aria-label={label}>
          {rings.map((k) => (
            <polygon key={k} className="dsc-chart-grid" fill="none" points={data.map((_, i) => point(i, top * k).join(",")).join(" ")} />
          ))}
          {data.map((d, i) => {
            const [x, y] = point(i, top);
            const [lx, ly] = point(i, top * 1.16);
            return (
              <g key={d.label}>
                <line className="dsc-chart-grid" x1={c} y1={c} x2={x} y2={y} />
                <text className="dsc-chart-axis" x={lx} y={ly} dy="0.32em" textAnchor={Math.abs(lx - c) < 4 ? "middle" : lx > c ? "start" : "end"}>
                  {d.label}
                </text>
                <circle cx={x} cy={y} r={14} fill="transparent" onPointerEnter={() => setHover(i)} onPointerLeave={() => setHover(null)} />
              </g>
            );
          })}
          {series.map((s, si) => (
            <g key={s.key}>
              <polygon className="dsc-chart-area" fill={paint(si, s.key, highlight)} points={data.map((d, i) => point(i, Number(d[s.key] ?? 0)).join(",")).join(" ")} />
              <polygon className="dsc-chart-line" stroke={paint(si, s.key, highlight)} strokeDasharray={s.key === highlight ? undefined : dashFor(si)} points={data.map((d, i) => point(i, Number(d[s.key] ?? 0)).join(",")).join(" ")} />
              {hover !== null && <circle className="dsc-chart-dot" cx={point(hover, Number(data[hover][s.key] ?? 0))[0]} cy={point(hover, Number(data[hover][s.key] ?? 0))[1]} r={3.5} fill={paint(si, s.key, highlight)} />}
            </g>
          ))}
        </svg>
        <Tooltip
          width={size}
          tip={hover === null ? null : { x: c, y: 0, title: data[hover].label, rows: series.map((s, i) => ({ label: s.label, value: format(Number(data[hover][s.key] ?? 0)), color: paint(i, s.key, highlight) })) }}
        />
      </div>
      <Legend series={series} highlight={highlight} />
      <DataTable caption={label} data={data} series={series} format={format} />
    </ChartFrame>
  );
}

/* ─── RadialChart ────────────────────────────────────────────────────── */

export type RadialChartProps = {
  /** One to four rings, each a value out of its max, such as goals reached. */
  data: { label: string; value: number; max?: number }[];
  label: string;
  title?: ReactNode;
  description?: ReactNode;
  size?: number;
  format?: Format;
  /** The label of the ring the chart is about: drawn in the yellow signal, the rest in greys. */
  highlight?: string;
  className?: string;
};

/** Progress towards a few goals as concentric rings, each with its share in the legend. */
export function RadialChart({ data, label, title, description, size = 180, format = defaultFormat, highlight, className }: RadialChartProps) {
  const id = useId();
  const c = size / 2;
  const stroke = Math.max(8, Math.min(14, size / 14));
  const step = stroke + 4;
  return (
    <ChartFrame title={title} description={description} className={cx("dsc-pie", className)} label={label}>
      <div className="dsc-pie-body">
        <svg width={size} height={size} role="img" aria-labelledby={`${id}-legend`} className="dsc-radial">
          {data.map((d, i) => {
            const r = c - stroke / 2 - i * step;
            if (r <= stroke) return null;
            const share = Math.max(0, Math.min(1, d.value / (d.max ?? 100)));
            const length = 2 * Math.PI * r;
            return (
              <g key={d.label} transform={`rotate(-90 ${c} ${c})`}>
                <circle cx={c} cy={c} r={r} className="dsc-radial-track" strokeWidth={stroke} fill="none" />
                <circle cx={c} cy={c} r={r} stroke={paint(i, d.label, highlight)} strokeWidth={stroke} fill="none" strokeLinecap="butt" strokeDasharray={`${length * share} ${length}`} className="dsc-radial-value" />
              </g>
            );
          })}
        </svg>
        <ul className="dsc-chart-legend" data-layout="column" id={`${id}-legend`}>
          {data.map((d, i) => (
            <li key={d.label}>
              <span className="dsc-chart-swatch" style={{ background: paint(i, d.label, highlight) }} aria-hidden="true" />
              <span>{d.label}</span>
              <span className="dsc-chart-legend-value">
                {format(d.value)}
                {d.max !== undefined && ` of ${format(d.max)}`}
              </span>
              <span className="dsc-chart-legend-share">{Math.round((d.value / (d.max ?? 100)) * 100)}%</span>
            </li>
          ))}
        </ul>
      </div>
    </ChartFrame>
  );
}

/* ─── Sparkline ──────────────────────────────────────────────────────── */

export type SparklineProps = {
  values: number[];
  /** What the line shows, such as "Requests, last 24 hours, rising". */
  label: string;
  width?: number;
  height?: number;
  /** A wash under the line. */
  area?: boolean;
  /** Mark the last value with a dot. */
  showEnd?: boolean;
  className?: string;
  style?: CSSProperties;
};

/** A trend in a word's space: no axes, just the ink line and the latest point in the yellow signal, beside a figure. */
export function Sparkline({ values, label, width = 96, height = 28, area, showEnd = true, className, style }: SparklineProps) {
  const min = Math.min(...values);
  const max = Math.max(...values);
  const span = max - min || 1;
  const pts = values.map((v, i) => [3 + (i / Math.max(1, values.length - 1)) * (width - 6), 3 + (1 - (v - min) / span) * (height - 6)] as [number, number]);
  const line = pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`).join("");
  const [ex, ey] = pts[pts.length - 1] ?? [0, 0];
  return (
    <svg className={cx("dsc-sparkline", className)} style={style} width={width} height={height} role="img" aria-label={label}>
      {area && <path className="dsc-chart-area" d={`${line}L${ex},${height}L${pts[0]?.[0] ?? 0},${height}Z`} />}
      <path className="dsc-chart-line" d={line} />
      {showEnd && pts.length > 0 && <circle className="dsc-chart-dot" cx={ex} cy={ey} r={3} />}
    </svg>
  );
}
