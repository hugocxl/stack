from geometry import BOLD, DETAIL
from scenes.redraws._s6 import block, slab, stilted, tilted

DESCRIPTION = "A launch crate's side panels fall open outward around its packing bed, lifting one new device up in bold."


def draw(s):
    tilted(s, 0, 0, 0, 100, 40, 75, 3)
    stilted(s, 0, 80, 0, 80, 40, 75, 3)
    slab(s, 0, 0, 0, 100, 80, 6)
    bed = slab(s, 6, 6, 6, 88, 68, 6)
    bed.box(30, 20, 28, 28, 3, DETAIL)
    block(s, 40, 32, 12, 8, 8, 28)
    dev = block(s, 30, 22, 40, 28, 40, 5, 5, BOLD)
    dev.box(3, 3, 22, 34, 3, BOLD)
    t = tilted(s, 0, 80, 0, 100, 40, -75, 3)
    t.box(6, 6, 88, 28, 1, DETAIL)
    u = stilted(s, 100, 80, 0, 80, 40, -75, 3)
    u.box(6, 6, 68, 28, 1, DETAIL)
