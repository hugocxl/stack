from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "An office tower with a grid of windows and a canopy over its entrance carries the organisation's name plaque beside the door."


def draw(s):
    b = block(s, 0, 0, 0, 70, 60, 140)
    f = b.front
    for j in range(6):
        for i in range(4):
            f.rect(6 + i*15.5, 36 + j*16, 11, 11, 0, DETAIL)
    f.rect(24, 0, 22, 24, 0, EDGE)
    f.line([(35, 0), (35, 24)], DETAIL)
    for j in range(6):
        for i in range(4):
            b.side.rect(5 + i*13.5, 36 + j*16, 9, 11, 0, GUIDE)
    block(s, 18, 60, 26, 34, 14, 4)
    pl = f.at(50, 6, 0)
    pl.raised(rr(16, 16, 2), 1.6, BOLD).rules(53, 18, [10, 7], 4)
    block(s, 24, 18, 140, 22, 22, 8)
