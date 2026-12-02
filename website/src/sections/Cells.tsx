// A cell grid whose tiles carry a glyph field: the field draws on a canvas, so the grid hydrates.
// Tiles are plain data (words, links, a preset), so an .astro page can pass them in.
import { BentoGrid, BentoTile, type BentoTileProps } from "@hugocxl/components/react";

export function Cells({ tiles }: { tiles: BentoTileProps[] }) {
  return (
    <BentoGrid>
      {tiles.map((tile, index) => (
        <BentoTile key={index} {...tile} />
      ))}
    </BentoGrid>
  );
}
