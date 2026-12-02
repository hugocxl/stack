from scenes.redraws._s4 import *

DESCRIPTION = "Two speech-bubble frames stand in the slots of a desk tray, the nearer one showing a three-dot typing indicator."


def draw(s):
    s.box(0, 0, 0, 150, 70, 10, 4)
    for y in (16, 46):
        rect(s, G(0, 70, 10), 8, 70 - y - 3, 134, 6, 2, DETAIL)
    b = bubble_plate(s, F(10, 18, 10), 100, 60, 4, EDGE, tail_left=False)
    lines(s, b, 16, 42, [60, 44], 8)
    f = bubble_plate(s, F(40, 48, 10), 100, 56, 5, BOLD)
    for u in (32, 50, 68):
        circle(s, f, u, 28, 4, BOLD)
