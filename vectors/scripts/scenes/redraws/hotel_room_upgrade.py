from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, rrect, seg

DESCRIPTION = "A suite's double doors stand in a moulded frame up one step, with a brass plaque, card lock and an up-arrow badge."


def draw(s):
    W, H = 110, 110
    s.box(-10, -8, 0, W + 20, 8, H + 14, 1)
    s.box(0, 0, 0, W, 4, H + 6, 1)
    s.box(-4, 0, 0, W + 8, 22, 6, 1.5)
    f = fy(4, 4, 6)
    for u0 in (0, 51):
        rrect(s, f, u0, 0, 50, H - 8, 1, EDGE)
        rrect(s, f, u0 + 6, 54, 38, 40, 1, DETAIL)
        rrect(s, f, u0 + 6, 8, 38, 38, 1, DETAIL)
    for u in (44, 57):
        s.box(4 + u - 1, 4, 52, 2, 6, 2, .5)
        s.line([(4 + u, 10, 53), (4 + u + (4 if u > 50 else -4), 10, 53)], EDGE)
    rrect(s, f, W/2 - 12, H - 4, 22, 6, 1, BOLD)
    rrect(s, f, 62, 60, 6, 10, 1, EDGE)
    circle(s, f, 65, 67, .8, BOLD)
    badge(s, "up", W + 6, 24, 30, 12)
