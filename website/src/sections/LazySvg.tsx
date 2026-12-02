// Artwork from an SVG file, fetched once its box comes near the screen, drawn in currentColor.
import { useEffect, useRef, useState } from "react";

const cache = new Map<string, Promise<string>>();
export function fetchSvg(path: string) {
  if (!cache.has(path)) {
    const request = fetch(path).then((response) => {
      if (!response.ok) throw new Error(`${response.status} ${path}`);
      return response.text();
    });
    request.catch(() => cache.delete(path));
    cache.set(path, request);
  }
  return cache.get(path)!;
}

export function LazySvg({ path, eager, label }: { path: string; eager?: boolean; label?: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const [svg, setSvg] = useState("");
  useEffect(() => {
    const node = ref.current;
    if (!node) return;
    let live = true;
    const attributes = label ? `role="img" aria-label="${label.replace(/"/g, "&quot;")}" ` : 'aria-hidden="true" focusable="false" ';
    const load = () =>
      fetchSvg(path).then(
        (text) => live && setSvg(text.replace(/<svg /, `<svg ${attributes}`).replace(/ color="[^"]*"/, "")),
        () => live && setSvg(""),
      );
    if (eager) {
      load();
      return () => void (live = false);
    }
    const observer = new IntersectionObserver((entries) => entries.some((e) => e.isIntersecting) && (observer.disconnect(), load()), { rootMargin: "400px" });
    observer.observe(node);
    return () => {
      live = false;
      observer.disconnect();
    };
  }, [path, eager, label]);
  return <span ref={ref} className="site-art" dangerouslySetInnerHTML={{ __html: svg }} />;
}
