from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Two thick letter tiles stand forward on a wooden tile rack, one carved with a Latin A and the other with a Chinese character.'


def draw(s):
    r = block(s, 0, 0, 0, 160, 30, 10)
    r.front.line([(4, 7), (156, 7)], GUIDE)
    F(s, (2, 2, 10), (1, 0, 0), (0, -.25, 1)).plate(rr(156, 8, 1), 4)
    for x in (8, 128):
        t = lean(s, x, 16, 10, 14)
        t.plate(rr(24, 26, 3), 5)
        t.circle(12, 13, 1.4, GUIDE)
    t = lean(s, 36, 20, 10, 14)
    t.plate(rr(40, 44, 4), 7, BOLD)
    t.line([(9, 7), (20, 37), (31, 7)], BOLD)
    t.line([(13.5, 19), (26.5, 19)], BOLD)
    t = lean(s, 84, 20, 10, 14)
    t.plate(rr(40, 44, 4), 7, BOLD)
    t.line([(8, 31), (32, 31)], BOLD)
    t.line([(20, 39), (20, 6)], BOLD)
    t.line([(20, 31), (9, 12)], BOLD)
    t.line([(20, 31), (31, 12)], BOLD)
    t.line([(12, 22), (28, 22)], BOLD)
