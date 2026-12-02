from scenes.redraws._s4 import *

DESCRIPTION = "A divided storage tray holds a marked block in every square cell but one, where a dashed preview block hovers ready to fill the gap."


def draw(s):
    cols, rows, c = 4, 3, 36
    W, D = cols*c + 6, rows*c + 6
    s.box(0, 0, 0, W, D, 4, 3)
    for r in range(rows):
        for k in range(cols):
            s.box(3 + k*c, 3 + r*c, 4, c, 2.5, 12, .5)
            s.box(3 + k*c, 3 + r*c, 4, 2.5, c, 12, .5)
    gap = (2, 1)
    for r in range(rows):
        for k in range(cols):
            x, y = 3 + k*c + 6, 3 + r*c + 6
            if (k, r) == gap:
                rect(s, G(x, y + c - 10, 4.2), 0, 0, c - 10, c - 10, 2, GUIDE, dashed=True)
                continue
            h = 14 + ((k*7 + r*5) % 3)*5
            s.box(x, y, 4, c - 10, c - 10, h, 2)
            top = G(x, y + c - 10, 4 + h)
            for n in range((k + 2*r) % 3 + 1):
                path(s, top, [(5, 6 + n*5), (14 + (n % 2)*5, 6 + n*5)], DETAIL)
    s.box(W - 3, 0, 4, 3, D, 12, .5)
    s.box(0, D - 3, 4, W, 3, 12, .5)
    x, y = 3 + gap[0]*c + 6, 3 + gap[1]*c + 6
    w, z0, h = c - 10, 62, 19
    corners = [(x, y), (x + w, y), (x + w, y + w), (x, y + w)]
    for zz in (z0, z0 + h):
        s.line([(a, b, zz) for a, b in corners + corners[:1]], BOLD, dashed=True)
    for a, b in corners:
        s.line([(a, b, z0), (a, b, z0 + h)], BOLD, dashed=True)
    gt = G(x, y + w, z0 + h)
    for n in range(2):
        path(s, gt, [(5, 6 + n*5), (14 + n*5, 6 + n*5)], BOLD, dashed=True)
    for a, b in corners[1:]:
        s.line([(a, b, 18), (a, b, z0 - 3)], GUIDE, dashed=True)
