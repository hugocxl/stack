from scenes.redraws._s1 import BOLD, DETAIL, EDGE, front, lines, rr, seg, slab, squircle, tray

DESCRIPTION = "A hanging-file box holds a row of folders with only one task folder lifted into view."


def folders(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    for k in range(7):
        yy = y + 4 + k*7
        lift = 22 if k == 4 else 0
        ink = BOLD if k == 4 else EDGE
        tab = 6 + (k % 3)*16
        pts = [(0, 0), (w - 2, 0), (w - 2, h + 2 + lift), (tab + 14, h + 2 + lift), (tab + 12, h + 7 + lift),
               (tab + 2, h + 7 + lift), (tab, h + 2 + lift), (0, h + 2 + lift)]
        at = front(x + 1, yy, z)
        slab(s, at, pts, .8, ink)
        if k == 4:
            lines(s, at, 6, h + lift - 4, (30, 22, 26), 5, DETAIL)
    s.line([(x - 2, y + 2, z + h + 3), (x + w + 2, y + 2, z + h + 3)], DETAIL)


def draw(s):
    tray(s, 0, 0, 0, 64, 56, 30, 1.6, folders)
