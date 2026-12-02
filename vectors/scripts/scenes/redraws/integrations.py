from scenes.redraws._s4 import *

DESCRIPTION = "A bundled cable plugs into the port rows of two separate devices, joining them."


def draw(s):
    s.box(0, 0, 0, 70, 56, 30, 5)
    f1 = R(70, 56, 0)
    for k in range(4):
        rect(s, f1, 8 + k*11, 10, 7, 5, 1, DETAIL)
    circle(s, G(0, 56, 30), 12, 44, 2.5, BOLD)
    s.box(130, 30, 0, 70, 56, 30, 5)
    f2 = F(130, 86, 0)
    for k in range(4):
        rect(s, f2, 8 + k*11, 10, 7, 5, 1, DETAIL)
    circle(s, G(130, 86, 30), 12, 44, 2.5, EDGE)
    s.box(70, 30, 6, 10, 10, 10, 2)
    s.box(146, 86, 6, 10, 10, 10, 2)
    cable = smooth([(80, 35, 11), (110, 40, 6), (130, 70, 4), (146, 100, 8), (151, 96, 11)], 6)
    cable = smooth([(80, 35, 11), (100, 50, 4), (120, 92, 2), (140, 110, 6), (151, 96, 11)], 6)
    for off in (-2.4, 2.4):
        s.tube([(x, y + off, z) for x, y, z in cable], 1.8, BOLD)
    for t in (.3, .6):
        i = int(len(cable)*t)
        x, y, z = cable[i]
        s.disk(x, y, z - 3, 4.5, 4.5, 6)
