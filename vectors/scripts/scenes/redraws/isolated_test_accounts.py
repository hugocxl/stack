from scenes.redraws._s4 import *

DESCRIPTION = "A test ID card bearing a flask stands sealed inside a lab glovebox with two glove ports."


def draw(s):
    glovebox(s, 0, 0, 150, 80, 90)
    s.box(55, 30, 11, 40, 12, 4, 2)
    c = F(45, 38, 15)
    slab(s, c, squircle(60, 40, 4), 2, BOLD)
    rect(s, c, 6, 8, 20, 24, 2, DETAIL)
    path(s, c, [(13, 30), (13, 22), (9, 12), (23, 12), (19, 22), (19, 30)], EDGE)
    lines(s, c, 32, 28, [20, 14, 18], 6)
    glovebox_front(s, 0, 0, 150, 80, 90)
