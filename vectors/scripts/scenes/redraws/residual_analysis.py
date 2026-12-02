from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import rod_x

DESCRIPTION = "Residual stems rise above and drop below a zero rail on a stand, each capped by a bead, one large outlier in bold."

RESIDUALS = (8, -6, 12, -3, 5, -14, 4, -8, 22, -5, 7)


def draw(s):
    s.box(-6, -10, 0, 140, 34, 5, 4)
    for x in (2, 122):
        s.box(x - 3, 2, 5, 6, 6, 36, 1)
    rod_x(s, 0, 126, 5, 41, 1.8, EDGE)
    for i, r in enumerate(RESIDUALS):
        x = 10 + i*10.6
        ink = BOLD if abs(r) == 22 else EDGE
        s.line([(x, 5, 41 + (2 if r > 0 else -2)), (x, 5, 41 + r)], ink)
        s.disk(x, 5, 41 + r - 1.2, 2.2, 2.2, 2.4, ink)
