from scenes.redraws._kit import warning
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "Two printed revisions lie overlapped on the desk, each with a different highlighted edit, and a warning triangle stands at their shared edge."


def rev(s, x, y, z, edit):
    p = top(s, x, y + 100, z)
    p.plate([(0, 0), (76, 0), (76, 100), (0, 100)], 1.2)
    p.rect(6, 86, 30, 6, 1.5, DETAIL)
    for i in range(8):
        v = 76 - i*8
        p.line([(6, v), (6 + (60 if i % 3 else 48), v)], GUIDE)
    p.rect(4, edit - 4, 64, 8, 2, BOLD)


def draw(s):
    rev(s, 0, -30, 0, 60)
    rev(s, 50, 0, 1.2, 28)
    warning(s, 64, 104, 0, 34)
