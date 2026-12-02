from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow

DESCRIPTION = "Request parcels wait in a single-file lane between rails, the lead parcel passing through a gate arch at the front."


def parcel(s, x, ink=EDGE):
    s.box(x, 12, 4, 18, 16, 12, 1.5, ink)
    s.line([(x + 9, 12, 16), (x + 9, 28, 16), (x + 9, 28, 4)], DETAIL)


def draw(s):
    s.box(-6, 0, 0, 170, 40, 4, 3, DETAIL)
    for x in (0, 26, 52, 78):
        parcel(s, x)
    s.box(-6, 4, 4, 112, 3, 6, 1)
    s.box(108, 2, 4, 6, 6, 44, 1)
    parcel(s, 120, BOLD)
    s.box(108, 32, 4, 6, 6, 44, 1)
    s.box(106, 2, 48, 10, 36, 6, 1.5)
    s.disk(111, 20, 54, 3, 3, 3, BOLD)
    s.box(-6, 33, 4, 112, 3, 5, 1)
    arrow(s, [(146, 20, 4.1), (164, 20, 4.1)], EDGE, head=6)
