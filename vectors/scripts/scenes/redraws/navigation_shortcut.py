from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A bold arc arrow skips straight over a staircase of nested menu levels and lands on the folder at its deepest step.'


def draw(s):
    for k in range(4):
        b = block(s, k*34, 0, 0, 34, 56, 88 - k*22)
        b.front.rect(6, 88 - k*22 - 14, 22, 6, 1.5, DETAIL)
        b.top.rect(6, 6, 22, 10, 1.5, GUIDE)
    fd = front(s, 108, 28, 22)
    fd.plate([(0, 0), (22, 0), (22, 16), (11, 16), (9, 19), (2, 19), (0, 16)], 2.4, BOLD)
    from scenes.redraws._kit import arrow
    pts = [(17 + 102*t, 24, 88 + 30*sin(t*3.14159) - (88 - 44)*t) for t in [i/20 for i in range(21)]]
    arrow(s, pts, BOLD, 7)
