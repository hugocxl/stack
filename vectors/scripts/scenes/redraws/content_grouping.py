from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, lines, seg, top, tray

DESCRIPTION = "A shallow tray groups three tiles together: a landscape tile, a text tile and a pill-shaped button."


def tiles(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    blk(s, x + 4, y + 4, z, 40, 30, 5, 2)
    t = top(x + 4, y + 4, z + 5)
    seg(s, t, [(3, 24), (12, 14), (20, 20), (30, 8), (37, 16)], DETAIL)
    circ(s, t, 30, 22, 3, DETAIL)
    blk(s, x + 48, y + 4, z, 30, 30, 5, 2)
    lines(s, top(x + 48, y + 4, z + 5), 4, 6, (20, 16, 22, 12), 5, DETAIL)
    s.box(x + 10, y + 40, z, 62, 12, 5, 6)
    seg(s, top(x + 10, y + 40, z + 5), [(20, 6), (42, 6)], DETAIL)


def draw(s):
    tray(s, 0, 0, 0, 90, 64, 7, 2.5, tiles, BOLD)
