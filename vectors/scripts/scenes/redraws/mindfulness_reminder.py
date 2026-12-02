from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A round meditation cushion rests on its mat beside a small singing bowl, with a reminder clock badge.'


def draw(s):
    from scenes.redraws._sf import turned
    slab(s, -50, -40, 0, 116, 84, 2, 6)
    turned(s, [(.5, 0), (30, 0), (36, 4), (38, 10), (35, 17), (28, 21), (.5, 22)], 0, 0, 2, EDGE, steps=4)
    s.ellipse(0, 0, 13, 37, 37, DETAIL, -40, 140)
    for a in range(0, 360, 30):
        s.line([(14*cos(radians(a)), 14*sin(radians(a)), 22.6), (24*cos(radians(a)), 24*sin(radians(a)), 21)], GUIDE)
    turned(s, [(.5, 0), (6, 0), (11, 3), (13, 9), (13.5, 10)], 42, 30, 2, EDGE, steps=3)
    s.ellipse(42, 30, 12, 11.6, 11.6, DETAIL)
    s.tube([(30, 44, 3), (50, 46, 3)], 1.4)
    badge(s, "clock", 26, 20, 46, 12)
