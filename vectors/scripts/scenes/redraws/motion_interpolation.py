from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A flipbook fans its pages open, each showing a ball a step further along its arc, with the in-between page drawn in dashes.'


def draw(s):
    slab(s, 0, 0, 0, 80, 58, 6, 2)
    for k, a in enumerate((60, 45, 30, 15, 0)):
        f = F(s, (4, 4, 6), (1, 0, 0), (0, -sin(radians(-a)) * -1 if False else sin(radians(a)), cos(radians(a))))
        f = F(s, (4, 46, 6), (1, 0, 0), (0, -sin(radians(a)), cos(radians(a))))
        ink = BOLD if k == 4 else EDGE
        f.plate(rr(72, 50, 2), .8, ink)
        if k in (2,):
            f.circle(30, 30, 6, EDGE, dashed=True)
        elif k == 4:
            f.circle(52, 22, 6, BOLD)
            f.circle(30, 30, 6, GUIDE, dashed=True)
            f.circle(12, 24, 6, GUIDE)
            f.line([(12, 24), (22, 30), (30, 31), (40, 28), (52, 22)], GUIDE, dashed=True)
        f.line([(6, 6), (66, 6)], GUIDE)
