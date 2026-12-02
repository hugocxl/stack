from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Three seats on a shared beam each carry a folded reserved card, with a warning triangle standing beside the full row.'


def draw(s):
    for x in (4, 140):
        slab(s, x - 6, 12, 0, 12, 30, 3, 2)
        post(s, x, 26, 3, 30, 2)
    block(s, 0, 20, 33, 148, 12, 4)
    for i in range(3):
        x = 4 + i*48
        seat = slab(s, x, 8, 37, 44, 40, 5, 4)
        back = lean(s, x, 8, 42, 10)
        back.plate(rr(44, 44, 6), 4)
        back.rect(5, 5, 34, 34, 5, GUIDE)
        t = 18
        a = radians(30)
        c1 = F(s, (x + 12, 32, 42), (1, 0, 0), (0, -sin(a), cos(a)))
        c1.plate(rr(20, 14, .5), .6, BOLD if i == 1 else EDGE)
        c1.line([(4, 7), (16, 7)], DETAIL)
    warning(s, 172, 40, 0, 34, 4)
