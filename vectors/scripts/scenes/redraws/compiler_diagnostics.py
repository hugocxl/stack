from scenes.redraws._s1 import BOLD, DETAIL, EDGE, crt_terminal, seg, warning

DESCRIPTION = "A boxy terminal highlights one diagnostic line with a wavy underline, a warning triangle standing beside it."


def draw(s):
    scr = crt_terminal(s)
    for k, w in enumerate((40, 34, 48)):
        seg(s, scr, [(6, 38 - k*6), (6 + w, 38 - k*6)], DETAIL)
    seg(s, scr, [(6, 18), (44, 18)], BOLD)
    seg(s, scr, [(10 + k*2, 15 + (1 if k % 2 else -.4)) for k in range(14)], BOLD)
    seg(s, scr, [(6, 8), (30, 8)], DETAIL)
    warning(s, 96, 30, 0, 26)
