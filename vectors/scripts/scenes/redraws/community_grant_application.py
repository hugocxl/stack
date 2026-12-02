from scenes.redraws._s1 import BOLD, DETAIL, EDGE, lines, rr, seg, slab, squircle, tilt, top
from scenes.redraws._sf import coin_stack

DESCRIPTION = "A grant application slides out of a large envelope, its amount field boxed, beside a short stack of coins."


def draw(s):
    s.box(0, 0, 0, 80, 58, 2.4, 1.5)
    flap = tilt(0, 0, 2.4, 172)
    s.face([flap(0, 0), flap(80, 0), flap(40, 24)], EDGE)
    env = top(0, 0, 2.4)
    seg(s, env, [(0, 58), (40, 30), (80, 58)], DETAIL)
    form = slab(s, top(34, 8, 3.4), squircle(60, 44, 1), .8, BOLD)
    seg(s, form, [(6, 36), (34, 36)], EDGE)
    lines(s, form, 6, 30, (40, 30, 44), 4.5, DETAIL)
    rr(s, form, 6, 6, 26, 9, 1.5, BOLD)
    seg(s, form, [(10, 10.5), (24, 10.5)], EDGE)
    seg(s, form, [(38, 9), (54, 9)], DETAIL)
    coin_stack(s, 108, 52, 0, 10, 4)
