from scenes.redraws._s4 import *

DESCRIPTION = "A small camera on its tripod faces a transmitter on its own foot, which sends out broadcast waves."


def draw(s):
    for dx, dy in ((-16, -10), (16, -10), (0, 18)):
        s.tube([(dx, dy + 40, 0), (0, 40, 46)], 1.6)
    s.box(-8, 32, 46, 16, 16, 4, 2)
    front, lens = camera(s, -26, 18, 50, 52, 30, 34)
    x = 120
    s.disk(x, 40, 0, 18, 18, 5)
    s.box(x - 16, 28, 5, 32, 24, 40, 4, EDGE)
    f = F(x - 16, 52, 5)
    for k in range(3):
        rect(s, f, 6, 8 + k*9, 20, 5, 1.5, DETAIL)
    circle(s, f, 26, 32, 1.8, BOLD)
    s.tube([(x + 10, 40, 45), (x + 10, 40, 92)], 1.4)
    s.disk(x + 10, 40, 92, 2.6, 2.6, 3, BOLD)
    w = F(x + 10, 40, 94)
    for r_ in (10, 18, 26):
        path(s, w, arc(0, 0, r_, 30, -30, 8), BOLD if r_ == 10 else EDGE)
        path(s, w, arc(0, 0, r_, 150, 210, 8), BOLD if r_ == 10 else EDGE)
