from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A single waiting-room chair stands empty, a sealed follow-up envelope left on its seat.'


def draw(s):
    for x, y in ((6, 6), (54, 6), (6, 50), (54, 50)):
        post(s, x, y, 0, 40, 1.8)
    seat = slab(s, 0, 0, 40, 60, 56, 6, 4)
    back = lean(s, 0, 4, 46, 10)
    back.plate(rr(60, 56, 6), 5)
    back.rect(6, 6, 48, 44, 5, GUIDE)
    e = seat.top.at(10, 10, 0)
    et = e.raised(rr(40, 28, 1.2), 1.2, BOLD)
    et.line([(0, 28), (20, 14), (40, 28)], BOLD)
    et.rect(4, 4, 10, 8, 1, DETAIL)
    et.line([(5, 5), (13, 11)], DETAIL)
