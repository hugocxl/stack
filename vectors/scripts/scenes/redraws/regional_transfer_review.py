from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import ground, line
from scenes.redraws._s7 import magnifier_flat

DESCRIPTION = "A regional map lies on a board with a dashed border between two regions, and a magnifier rests where a bold cross-border route passes through it."


def draw(s):
    s.box(0, 0, 0, 140, 100, 4, 3)
    m = ground(0, 100, 4)
    line(s, m, [(6, 6), (134, 6), (134, 94), (6, 94), (6, 6)], DETAIL)
    line(s, m, [(70, 6), (64, 30), (76, 52), (68, 72), (74, 94)], EDGE, dashed=True)
    for pts in (((10, 20), (40, 26), (56, 14)), ((20, 70), (44, 80), (58, 64)), ((90, 80), (120, 70)),
                ((92, 20), (126, 34))):
        line(s, m, list(pts), GUIDE)
    route = [(22, 40), (44, 44), (60, 50), (82, 56), (104, 50), (122, 58)]
    line(s, m, route, BOLD)
    for u, v in (route[0], route[-1]):
        s.disk(*m.at(u, v), 3, 3, 3)
    magnifier_flat(s, m, 74, 54, 14, handle=(1, -1.2), length=26)
