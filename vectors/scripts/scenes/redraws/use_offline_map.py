from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion, route

DESCRIPTION = "An accordion-fold street map lies open with a block grid and a marked destination, and carries a slashed Wi-Fi badge."


def draw(s):
    frames, at = accordion(s, 0, 0, 0, 4, 38, 100, 8)
    for f in frames:
        for v in (22, 50, 78):
            f.line([(0, v), (38, v)], DETAIL)
        f.line([(19, 0), (19, 100)], GUIDE)
    route(at, [(4, 8), (60, 36), (100, 62), (150, 92)], EDGE)
    f, (u, v) = at(100, 64)
    f.circle(u, v, 6, BOLD)
    f.circle(u, v, 2, BOLD)
    badge(s, "wifi", 150, 100, 18, 12)
    s.line([(141, 100.05, 9), (159, 100.05, 27)], BOLD)
