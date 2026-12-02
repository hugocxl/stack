from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, open_book

DESCRIPTION = "A round speaker with a perforated grille stands beside an open book whose text lines it reads aloud, sound rings spreading toward the page."


def draw(s):
    left, right = open_book(s)
    for page, offset in ((left, 0), (right, 6)):
        for i, v in enumerate((70, 62, 54, 46, 38, 30, 22, 14)):
            line(s, page, [(offset + 6, v), (offset + 6 + (46, 40, 48, 36, 44, 30, 46, 38)[i], v)],
                 BOLD if (page is left and i == 2) else DETAIL)
    s.disk(150, 30, 0, 18, 18, 42)
    s.disk(150, 30, 42, 15, 15, 3, DETAIL)
    from math import cos, radians, sin
    for z in range(8, 40, 5):
        for a in range(60, 180, 18):
            x, y = 150 + 18*cos(radians(a)), 30 + 18*sin(radians(a))
            s.line([(x, y, z), (x, y, z + 1)], DETAIL)
    for r in (24, 30):
        s.line([(150 + r*cos(radians(a)), 30 + r*sin(radians(a)), 22) for a in range(130, 200, 5)], BOLD if r == 24 else EDGE)
