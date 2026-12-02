// The icons' specimen: the same 24 icons in each style, one tab per style.
import { GlyphGrid, Tabs } from "@hugocxl/components/react";

export type SpecimenStyle = { name: string; icons: { name: string; svg: string }[] };

export function IconSpecimen({ styles }: { styles: SpecimenStyle[] }) {
  return (
    <Tabs
      label="Icon styles"
      variant="box"
      items={styles.map((style) => ({
        value: style.name.toLowerCase(),
        label: style.name,
        content: (
          <GlyphGrid
            label={`${style.icons.length} icons in the ${style.name} style`}
            size={32}
            hideNames
            items={style.icons.map((icon) => ({ name: icon.name, glyph: <span dangerouslySetInnerHTML={{ __html: icon.svg }} /> }))}
          />
        ),
      }))}
    />
  );
}
