from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A monthly statement sits in a desk letter tray, headed by a small calendar grid above separate opening and closing balance rows.'


def draw(s):
    close = tray(s, 0, 0, 0, 96, 120, 14)
    p = top(s, 6, 112, 6)
    pg = p.raised(rr(84, 104, 1), 1)
    pg.rect(6, 76, 30, 22, 1.2, EDGE)
    pg.grid(6, 76, 30, 16, 6, 3, DETAIL)
    pg.rules(44, 94, [32, 22], 6)
    for i, y in enumerate((60, 50, 40, 30)):
        pg.line([(6, y), (46, y)], DETAIL)
        pg.line([(60, y), (78, y)], DETAIL)
    pg.line([(6, 20), (78, 20)], EDGE)
    pg.rect(54, 8, 24, 8, 1.2, BOLD)
    pg.line([(57, 12), (75, 12)], BOLD)
    close()
