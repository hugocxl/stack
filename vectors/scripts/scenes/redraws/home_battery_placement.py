from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, fx, fy, rrect, seg
from scenes.redraws._w1 import lightning

DESCRIPTION = "A home battery cabinet stands against a garage wall beside a smaller inverter, joined by conduit, its clearance marked on the floor."


def draw(s):
    s.box(-10, -8, 0, 150, 6, 110, 1)
    s.box(-10, -2, 0, 6, 80, 110, 1)
    # Battery cabinet with a light strip, on the floor.
    s.box(10, -2, 0, 50, 22, 86, 4, ink=BOLD)
    f = fy(10, 20, 0)
    rrect(s, f, 6, 8, 38, 70, 3, DETAIL)
    seg(s, f, (25, 50), (25, 66), BOLD)
    lightning(s, 35, 20.02, 30, 5)
    # Inverter on the wall.
    s.box(84, -2, 40, 34, 14, 44, 3)
    g = fy(84, 12, 40)
    rrect(s, g, 8, 26, 18, 10, 1.5, DETAIL)
    for k in range(5):
        seg(s, g, (6 + k*5, 6), (6 + k*5, 16))
    s.tube([(60, 4, 76), (84, 4, 76)], 2)
    s.tube([(101, 4, 40), (101, 4, 20), (101, 4, 0)], 2)
    s.line([(4, 26, 0), (66, 26, 0), (66, 46, 0), (4, 46, 0)], GUIDE, dashed=True)
