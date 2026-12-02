from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge

DESCRIPTION = "Two branch tracks run on sleepers and converge through a switch into one line, a check badge on a post marking the shared commit at the join."


def rail(s, pts, ink=EDGE):
    s.tube([(x, y, 4) for x, y in pts], 1.3, ink)


def draw(s):
    for x in range(0, 160, 14):
        s.box(x, 20, 0, 6, 28, 2.5, .8, DETAIL)
    for x in range(0, 60, 14):
        s.box(x, -12, 0, 6, 28, 2.5, .8, DETAIL)
    rail(s, [(0, -6), (56, -6), (88, 26)], BOLD)
    rail(s, [(0, 10), (56, 10), (74, 28)], BOLD)
    rail(s, [(-4, 26), (164, 26)])
    rail(s, [(-4, 42), (164, 42)])
    s.box(104, 4, 0, 6, 6, 30, 1)
    badge(s, "check", 107, 10, 42, 12)
