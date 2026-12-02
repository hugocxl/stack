from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An oscilloscope traces a live pulse across the graticule of its screen beside a column of control knobs.'


def draw(s):
    b = block(s, 0, 0, 0, 140, 70, 82)
    f = b.front
    f.rect(6, 8, 86, 66, 3, EDGE)
    f.grid(12, 14, 74, 54, 8, 6, GUIDE)
    pts = [(12, 41), (34, 41), (38, 46), (42, 41), (46, 41), (49, 26), (53, 64), (57, 36), (60, 41), (86, 41)]
    f.line(pts, BOLD)
    for j in range(3):
        for i in range(2):
            k = f.at(106 + i*18, 18 + j*20)
            k.raised(circ(0, 0, 6), 3)
            k.at(0, 0, 3).line([(0, 0), (0, 5)], DETAIL)
    f.rect(100, 70, 36, 5, 1.2, DETAIL)
    b.side.slots(10, 14, 14, 50, 3.4)
    b.top.slots(14, 10, 10, 40, 3.4)
