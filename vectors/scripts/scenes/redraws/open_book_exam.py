from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An exam answer sheet with three rows of answer bubbles lies on an open textbook, a pencil resting across it.'


def draw(s):
    l, r = open_book(s, 0, 0, 0, 62, 84)
    l.rules(6, 76, [50, 40, 46, 34, 48, 42, 30, 44, 40], 7)
    r.rules(8, 76, [44, 36, 48], 7)
    sh = top(s, -30, 92, 22)
    p = sh.raised(rr(60, 76, 1), .8, BOLD)
    p.rules(6, 68, [30, 20], 5)
    for j in range(3):
        p.line([(6, 50 - j*14), (12, 50 - j*14)], DETAIL)
        for i in range(4):
            filled = (i == (1, 3, 0)[j])
            p.circle(20 + i*9, 50 - j*14, 3, BOLD if filled else DETAIL)
            if filled:
                p.circle(20 + i*9, 50 - j*14, 1.4, BOLD)
    s.tube([(36, 90, 24), (60, 30, 24)], 2)
    s.tube([(36, 90, 24), (34, 95, 24)], .8)
