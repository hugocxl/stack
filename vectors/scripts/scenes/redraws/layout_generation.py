from scenes.redraws._s4 import *

DESCRIPTION = "Layout blocks, a masthead, a picture and two text columns, are laid on a gridded board as the last block drops in with a sparkle."


def draw(s):
    s.box(0, 0, 0, 130, 160, 6, 4)
    t = G(0, 160, 6)
    for k in range(1, 6):
        path(s, t, [(k*130/6, 4), (k*130/6, 156)], GUIDE)
    s.box(8, 8, 6, 114, 22, 3, 2)
    s.box(8, 36, 6, 114, 54, 3, 2)
    photo(s, G(8, 90, 9), 6, 6, 102, 42, DETAIL)
    s.box(8, 96, 6, 54, 56, 3, 2)
    lines(s, G(8, 152, 9), 6, 46, [40, 36, 42, 30, 38], 8)
    rect(s, t, 68, 8, 54, 56, 2, GUIDE, dashed=True)
    s.box(68, 96, 30, 54, 56, 3, 2, BOLD)
    tt = G(68, 152, 33)
    lines(s, tt, 6, 46, [40, 36, 42, 30], 8)
    sparkle(s, tt, 44, 12, 7, BOLD)
    for u, v in ((68, 96), (122, 96), (122, 152)):
        s.line([(u, v, 10), (u, v, 28)], GUIDE, dashed=True)
