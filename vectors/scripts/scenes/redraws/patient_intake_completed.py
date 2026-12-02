from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A clinic intake form on a clipboard lies on the desk with a pen, its medical cross header and filled fields stamped with a bold check.'


def draw(s):
    pf, (w, h) = clipboard(s, top(s, 0, 112, 0), 86, 112)
    cross(pf, 12, h - 12, 12, EDGE)
    pf.rules(24, h - 8, [30, 22], 5)
    for i in range(3):
        y = h - 36 - i*14
        pf.line([(6, y + 9), (20, y + 9)], GUIDE)
        pf.rect(6, y, w - 12, 7, 1.5, DETAIL)
        pf.line([(9, y + 3.5), (9 + 34 - i*6, y + 3.5)], EDGE)
    pf.circle(w - 18, 14, 10, BOLD)
    tick(pf, w - 24, 10, 11, BOLD)
    s.tube([(100, 100, 2), (120, 30, 2)], 2.2)
    s.tube([(100, 100, 2), (98, 106, 2)], .8)
