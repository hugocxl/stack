from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "Four equal service nodes, each a small server cube with ports, sit at the corners of a tray and are cabled directly to every peer."


def draw(s):
    s.box(-20, -20, 0, 180, 180, 4, 6)
    pts = [(0, 0), (120, 0), (0, 120), (120, 120)]
    for i, (a, b) in enumerate(pts):
        for (c, d) in pts[i + 1:]:
            s.line([(a + 20, b + 20, 4), (c + 20, d + 20, 4)], BOLD if (a, b) == (0, 0) and (c, d) == (120, 120) else DETAIL)
    for x, y in sorted(pts, key=lambda p: p[0] + p[1]):
        s.box(x, y, 4, 40, 40, 34, 3)
        f = front(s, x, y + 40, 4)
        f.rect(6, 6, 28, 8, 1.5, DETAIL)
        f.circle(10, 24, 1.6, EDGE)
        f.circle(16, 24, 1.6, DETAIL)
