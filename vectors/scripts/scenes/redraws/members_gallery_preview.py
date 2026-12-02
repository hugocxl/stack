from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A mountain painting hangs on a gallery wall behind a velvet rope strung between two brass stanchions.'


def draw(s):
    w = block(s, 0, 0, 0, 136, 8, 96)
    f = w.front
    fr = f.at(28, 30, 0)
    fr.raised(rr(80, 56, 1), 3)
    fr2 = fr.at(0, 0, 3)
    fr2.rect(6, 6, 68, 44, 1, EDGE)
    fr2.line([(6, 12), (24, 34), (34, 24), (50, 44), (74, 18)], DETAIL)
    fr2.circle(60, 40, 4, DETAIL)
    f.rect(56, 22, 24, 4, 1, DETAIL)
    a = stanchion(s, 22, 44, 0)
    b = stanchion(s, 116, 44, 0)
    rope(s, a, b, 12, BOLD, 1.5)
