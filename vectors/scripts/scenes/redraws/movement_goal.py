from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A smartwatch lies with its strap open, its face filled by a thick step-goal ring that is nearly closed around a footprint.'


def draw(s):
    for y0, y1 in ((-60, -14), (14, 60)):
        t = top(s, -16, y1, 0)
        t.raised(rr(32, y1 - y0, 6), 2.4)
        if y0 > 0:
            for k in range(5):
                t.at(0, 0, 2.4).circle(16, 8 + k*6, 1.2, DETAIL)
    b = slab(s, -22, -26, 0, 44, 52, 12, 12)
    t = b.top
    t.rect(4, 4, 36, 44, 10, DETAIL)
    pts = [(22 + 13*cos(radians(a)), 26 + 13*sin(radians(a))) for a in range(90, 90 - 300, -6)]
    t.line(pts, BOLD)
    t.line([(22 + 16*cos(radians(a)), 26 + 16*sin(radians(a))) for a in range(0, 361, 8)], GUIDE)
    t.line([(22 + 10*cos(radians(a)), 26 + 10*sin(radians(a))) for a in range(0, 361, 8)], GUIDE)
    t.loop([(20 + 2.6*cos(radians(a)), 24 + 4.6*sin(radians(a))) for a in range(0, 360, 20)], EDGE)
    for k, (dx, dy) in enumerate(((-2, 3.4), (0, 4.6), (2, 4.4), (3.4, 3.6))):
        t.circle(20 + dx, 29.4 + dy*.7, .7, EDGE)
    b.side.rect(18, 4, 10, 4, 1.4, DETAIL)
