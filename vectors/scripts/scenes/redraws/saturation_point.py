from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, front, line, plate

DESCRIPTION = "A laboratory thermometer on a stand has its mercury column reaching the last mark at the top of its graduated scale."


def draw(s):
    s.box(-24, -16, 0, 48, 32, 6, 4)
    s.box(-6, -4, 6, 12, 8, 6, 2, DETAIL)
    back = front(-12, 2, 10)
    plate(s, back, 0, 0, 24, 104, 3, 6)
    s.disk(0, 4, 20, 9, 9, 0)
    tube = front(0, 6, 0)
    # The glass tube, its bulb and the mercury column.
    s.face([tube.at(u, v) for u, v in ((-4, 26), (4, 26), (4, 108), (2.5, 111), (-2.5, 111), (-4, 108))], EDGE)
    circle(s, tube, 0, 20, 9, EDGE)
    s.face([tube.at(u, v) for u, v in __import__("geometry").oval(0, 20, 9, 9, count=48)], EDGE)
    circle(s, tube, 0, 20, 5.5, BOLD)
    line(s, tube, [(0, 26), (0, 102)], BOLD)
    line(s, tube, [(-1.2, 102), (1.2, 102)], BOLD)
    scale = front(-12, 5, 10)
    for i in range(16):
        v = 22 + i*5
        line(s, scale, [(3, v), (8 if i % 4 else 10, v)], EDGE if i == 15 else DETAIL)
        line(s, scale, [(16 if i % 4 else 14, v), (21, v)], DETAIL)
    line(s, scale, [(1, 97), (23, 97)], BOLD)
    s.box(-14, -2, 54, 28, 6, 4, 1.5, DETAIL)
