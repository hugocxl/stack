from scenes.redraws._kit import badge
from scenes.redraws._s1 import DETAIL, EDGE, smooth, turned
from scenes.redraws.changes_saved import pad

DESCRIPTION = "A spiral notepad has its torn-off page crumpled into a ball beside it, under an X badge for discarded changes."


def draw(s):
    page = pad(s, written=False)
    turned(s, [(.2, 0), (7, 1.5), (10, 6), (9, 11), (11, 14), (7, 19), (.2, 20)], 84, 74, 0)
    for a, b in (((80, 79, 9), (86, 76, 14)), ((84, 80, 4), (90, 77, 8)), ((79, 77, 15), (83, 78, 17))):
        s.line([a, b], DETAIL)
    badge(s, "x", 96, 82, 30, 11)
