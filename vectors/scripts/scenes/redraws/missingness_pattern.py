from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A six-by-four sample tray holds pegs in most wells, and a staircase of empty wells marks the missing values.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 100, 8, 6)
    missing = {(1, 0), (2, 1), (3, 1), (3, 2), (4, 2), (5, 3)}
    for j in range(3, -1, -1):
        for i in range(6):
            x, y = 16 + i*23.5, 100 - (16 + j*22.5)
            if (i, j) in missing:
                s.ellipse(x, y, 8, 7.5, 7.5, BOLD)
                s.ellipse(x, y, 7, 5.6, 5.6, GUIDE)
            else:
                s.ellipse(x, y, 8, 7.5, 7.5, DETAIL)
                cyl(s, x, y, 8, 5.6, 9, EDGE, 3)
