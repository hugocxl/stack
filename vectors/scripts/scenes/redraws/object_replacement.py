from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A framed photograph on an easel swaps a faint dashed round tree for an outlined pine, a bold arrow leading from one to the other.'


def draw(s):
    f = standing_board(s, 0, 0, 0, 120, 90, 12)
    f.rect(6, 6, 108, 78, 1.5, EDGE)
    f.line([(6, 22), (114, 26)], DETAIL)
    f.circle(34, 50, 14, GUIDE, dashed=True)
    f.line([(34, 36), (34, 22)], GUIDE, dashed=True)
    f.loop([(84, 62), (72, 42), (78, 42), (68, 28), (100, 28), (90, 42), (96, 42)], BOLD)
    f.line([(84, 28), (84, 22)], BOLD)
    f.line([(52, 50), (64, 46)], BOLD)
    f.line([(59, 50), (64, 46), (59, 42)], BOLD)
    f.circle(100, 70, 5, DETAIL)
