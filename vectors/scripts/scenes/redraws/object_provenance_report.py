from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A museum vase wears a paper provenance tag tied around its neck, the tag tracing three owners along a short timeline.'


def draw(s):
    from scenes.redraws._sf import turned
    turned(s, [(.5, 0), (14, 0), (24, 18), (26, 36), (18, 56), (11, 64), (12, 74), (14, 76), (.5, 76)], 0, 0, 0, EDGE, steps=4)
    s.ellipse(0, 0, 76, 14, 14, DETAIL)
    s.ellipse(0, 0, 66, 11.4, 11.4, DETAIL, -40, 140)
    s.line([(8, 8, 66), (26, 30, 46), (30, 36, 40)], DETAIL)
    t = front(s, 20, 38, 8)
    t.plate([(0, 0), (40, 0), (40, 34), (6, 34), (0, 28)], 1, BOLD)
    t.circle(6, 27, 1.8, EDGE)
    t.line([(14, 6), (14, 28)], DETAIL)
    for i in range(3):
        t.circle(14, 8 + i*9, 2.2, BOLD if i == 2 else EDGE)
        t.line([(20, 8 + i*9), (34, 8 + i*9)], DETAIL)
