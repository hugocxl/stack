from scenes.redraws._s1 import BOLD, DETAIL, EDGE, monitor, rr, seg

DESCRIPTION = "Two monitors side by side show the same page layout, the one changed line outlined on each."


def layout(s, scr, changed_v):
    rr(s, scr, 0, 30, 30, 18, 1, DETAIL)
    for k in range(5):
        v = 44 - k*8
        seg(s, scr, [(36, v), (36 + (30, 24, 34, 20, 28)[k], v)], DETAIL)
    for k in range(3):
        seg(s, scr, [(0, 22 - k*7), (40 + (k % 2)*12, 22 - k*7)], DETAIL)
    rr(s, scr, -2, changed_v - 3, 60, 6, 1.5, BOLD)


def draw(s):
    layout(s, monitor(s, 0, 0, 80, 64), 15)
    layout(s, monitor(s, 88, 0, 80, 64), 15)
