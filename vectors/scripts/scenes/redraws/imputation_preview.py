from scenes.redraws._s4 import *

DESCRIPTION = "A wall organizer of square cubbies holds a block in every cell except one, where a dashed preview block shows what will fill it."


def draw(s):
    cols, rows, c = 4, 3, 30
    W, H, D = cols*c + 4, rows*c + 4, 26
    s.box(0, 0, 0, W, D, H, 2)
    front = F(0, D, 0)
    for r in range(rows):
        for k in range(cols):
            u, v = 2 + k*c + 2, 2 + r*c + 2
            rect(s, front, u, v, c - 4, c - 4, 1, DETAIL)
    for r in range(rows):
        for k in range(cols):
            x, z = 2 + k*c + 6, 2 + r*c + 4
            if (k, r) == (2, 1):
                ghost = F(x, D + 4, z)
                rect(s, ghost, 0, 0, c - 12, c - 12, 1.5, BOLD, dashed=True)
                continue
            hgt = c - 12 - (3 if (k + r) % 3 == 0 else 0)
            s.box(x, D - 14, z, c - 12, 18, hgt, 1.5)
