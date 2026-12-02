from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, ticket

DESCRIPTION = "A staggered stack of support tickets lies on the desk, and a warning triangle stands at the foremost ticket."


def draw(s):
    for k in range(3):
        body, stub = ticket(s, k*12, -k*22, k*2.4, 120, 54, BOLD if k == 0 and False else EDGE, .7)
    for k in range(1):
        pass
    body.line(arc_pts(18, 28, 8, 0, 180, 14), EDGE)
    body.rect(9, 22, 4, 7, 1, EDGE)
    body.rect(23, 22, 4, 7, 1, EDGE)
    body.rules(36, 38, [36, 28], 7)
    from scenes.redraws._s8 import ticket as _t
    body, stub = _t(s, -14, 30, 0, 120, 54, BOLD, .7)
    body.line(arc_pts(18, 28, 8, 0, 180, 14), BOLD)
    body.rules(36, 38, [36, 28], 7)
    warning(s, 60, 90, 0, 34)
