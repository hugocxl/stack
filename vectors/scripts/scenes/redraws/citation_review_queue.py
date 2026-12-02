from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, leg, lines, seg, slab, squircle, top, tray

DESCRIPTION = "Three stacked letter trays hold queued source papers, the top one marked with a clock badge while it waits."


def papers(count, bold=False):
    def inside(s, floor, w, d, h):
        x, y, z = floor(0, 0)
        for k in range(count):
            at = slab(s, top(x + 2 + k*.6, y + 3 - k*.8, z + 1 + k*1.6), squircle(w - 5, d - 6, 1), 1.2,
                      BOLD if bold and k == count - 1 else EDGE)
        lines(s, at, 6, d - 14, (28, 22, 34, 18), 5, DETAIL)
    return inside


def draw(s):
    for z, n, bold in ((0, 4, False), (20, 3, False), (40, 2, True)):
        if z:
            for x, y in ((2, 2), (62, 2), (2, 78)):
                leg(s, x, y, z - 10, z, 1)
        tray(s, 0, 0, z, 64, 82, 9, 1.6, papers(n, bold))
        if z:
            leg(s, 62, 78, z - 10, z, 1)
    badge(s, "clock", 64, 84, 56, 11)
