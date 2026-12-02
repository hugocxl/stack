from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import panel, picture, tilted

DESCRIPTION = "A wall magazine rack holds four issues in its slanted pockets, the latest issue in front drawn in bold."


def draw(s):
    panel(s, 0, 0, 0, 120, 100, 3, 2)
    for j, zz in enumerate((62, 14)):
        for i in range(2):
            x = 6 + i*56
            m = tilted(s, x + 4, 10, zz + 6, 44, 36 if j else 34, 14, 1.4, 1, BOLD if (i, j) == (0, 1) else EDGE)
            if (i, j) == (0, 1):
                picture(m, 6, 4, 32, 20)
                m.rows(6, 32, (24,), 5)
            else:
                m.rows(6, 28, (26, 20), 5)
            tilted(s, x, 14, zz, 52, 20, 10, 1.6, 1)
