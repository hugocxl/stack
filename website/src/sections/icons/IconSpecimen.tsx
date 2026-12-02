// The icons home's figure: the same 24 icons in each style, a pager to step through them.
import { useState } from "react";
import { Figure, GlyphGrid } from "@hugocxl/components/react";

export type SpecimenStyle = { name: string; icons: { name: string; svg: string }[] };

export function IconSpecimen({ styles }: { styles: SpecimenStyle[] }) {
  const [index, setIndex] = useState(0);
  const style = styles[index];
  const step = (by: number) => setIndex((index + by + styles.length) % styles.length);
  return (
    <Figure caption={`Fig. ${String(index + 1).padStart(2, "0")} / ${style.name}`} pager={{ onPrevious: () => step(-1), onNext: () => step(1) }}>
      <GlyphGrid
        label={`${style.icons.length} icons in the ${style.name} style`}
        size={32}
        hideNames
        items={style.icons.map((icon) => ({ name: icon.name, glyph: <span dangerouslySetInnerHTML={{ __html: icon.svg }} /> }))}
      />
    </Figure>
  );
}
