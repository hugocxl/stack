from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A ring binder lies open on a torn-out page: only a ragged stub stays on the rings beside a dashed outline of the missing sheet.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 100, 3, 3)
    b.top.line([(75, 0), (75, 100)], DETAIL)
    l = top(s, 4, 96, 3)
    lp = l.raised(rr(66, 92, 1), 1.2)
    lp.rules(6, 82, [50, 42, 54, 30, 48, 52, 40, 36, 50, 26], 7.5)
    for k in range(3):
        s.tube([(75 + 6*cos(radians(a)), 100 - 25 - k*25, 3 + 6*sin(radians(a))) for a in range(0, 181, 15)], 1.2)
    r = top(s, 80, 96, 3)
    stub = [(0, 0), (6, 0), (8, 8), (5, 16), (9, 26), (6, 36), (9, 46), (5, 56), (8, 66), (6, 78), (9, 92), (0, 92)]
    r.raised(stub, 1.2, EDGE)
    r.rect(12, 2, 54, 88, 1, BOLD, dashed=True)
