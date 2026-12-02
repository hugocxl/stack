from scenes.redraws._s4 import *

DESCRIPTION = "An open photo album holds mounted prints on one page and a newly saved print fixed into its corner mounts."


def draw(s):
    left, right = book_open(s, 0, 0, 0, 160, 92, 6)
    for (u, v) in ((8, 50), (8, 8)):
        rect(s, left, u, v, 60, 34, 1.5, DETAIL)
        photo(s, left, u + 3, v + 3, 54, 28, GUIDE, frame=False)
    u, v, w, h = 10, 24, 58, 44
    slab(s, right, squircle(w, h, 1), .8, BOLD) if False else None
    rect(s, right, u, v, w, h, 1.5, BOLD)
    photo(s, right, u + 4, v + 4, w - 8, h - 8, EDGE, frame=False)
    for cu, cv, du, dv in ((u, v, 1, 1), (u + w, v, -1, 1), (u + w, v + h, -1, -1), (u, v + h, 1, -1)):
        path(s, right, [(cu - du*2, cv + dv*8), (cu - du*2, cv - dv*2), (cu + du*8, cv - dv*2)], EDGE)
    lines(s, right, 14, 14, [30], 5)
