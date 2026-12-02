from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, slab

DESCRIPTION = "A printed incident timeline lies sealed under a locked glass display case, its key event marked in bold."


def draw(s):
    base = block(s, 0, 0, 0, 150, 70, 10, 2)
    sh = slab(s, 10, 10, 10, 130, 50, .6)
    sh.line([(8, 25), (122, 25)], DETAIL)
    for i, u in enumerate((14, 42, 70, 98, 116)):
        sh.oval(u, 25, 3, 3, BOLD if i == 2 else DETAIL)
        sh.line([(u, 25 - 6 if i % 2 else 25 + 6), (u, 25 - 14 if i % 2 else 25 + 14)], DETAIL)
        sh.rows(u - 6, 25 - 18 if i % 2 else 25 + 20, (14,), 4)
    gl = [(4, 4, 10), (146, 4, 10), (146, 66, 10), (4, 66, 10)]
    for a in gl:
        s.line([a, (a[0], a[1], 40)], DETAIL)
    s.line([(x, y, 40) for x, y, _ in gl] + [(4, 4, 40)], EDGE)
    s.line([(4, 66, 10), (146, 66, 10), (146, 4, 10)], EDGE)
    lock = block(s, 70, 66, 2, 10, 2, 8, 1, BOLD)
    del lock, base
