// The vectors home's figure: a few moments, stepped through with the pager.
import { useState } from "react";
import { Figure } from "@hugocxl/components/react";

export function VectorFigures({ figures }: { figures: { name: string; title: string; svg: string }[] }) {
  const [index, setIndex] = useState(0);
  const figure = figures[index];
  const step = (by: number) => setIndex((index + by + figures.length) % figures.length);
  return (
    <Figure caption={`Fig. ${String(index + 1).padStart(2, "0")} / ${figure.title}`} pager={{ onPrevious: () => step(-1), onNext: () => step(1) }}>
      <span className="site-art" dangerouslySetInnerHTML={{ __html: figure.svg }} />
    </Figure>
  );
}
