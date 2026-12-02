from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A cork activity board hangs on the wall with its pushpins waiting in a row and one dashed note outline where the first entry will go.'


def draw(s):
    f = front(s, 0, 0, 0)
    f.plate(rr(140, 96, 3), 6)
    f.rect(6, 6, 128, 84, 1.5, EDGE)
    for i in range(7):
        f.line([(14 + i*19, 82), (14 + i*19, 86)], DETAIL)
    for i, (x, y) in enumerate(((20, 18), (36, 64), (60, 30), (98, 70), (116, 22), (84, 14))):
        f.circle(x, y, .8, GUIDE)
    for i in range(4):
        p = f.at(22 + i*30, 66)
        p.raised(circ(0, 0, 3.4), 3)
    f.rect(46, 24, 46, 32, 1.5, BOLD, dashed=True)
