from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, oval, panel
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "A pegboard holds a hammer, a wrench, a screwdriver and a tape measure, each on its own hooks and outline."


def draw(s):
    W, H = 140, 96
    board = left_face(0, 0, 0)
    panel(s, board, W, H, 3, 1.5)
    for i in range(1, 14):
        for j in range(1, 10):
            s.line([board(i*10 + a, j*9.6 + b) for a, b in oval(0, 0, .7, .7, count=8)], DETAIL)
    t = left_face(0, 2, 0)
    # Hammer.
    plate(s, t, [(14, 20), (20, 20), (20, 64), (14, 64)], 2, (0, -1, 0))
    plate(s, t, [(6, 64), (30, 64), (30, 74), (12, 74), (6, 70)], 3, (0, -1, 0))
    # Wrench, the focus.
    plate(s, t, [(46, 18), (54, 18), (54, 66), (58, 70), (58, 80), (54, 80), (54, 74), (46, 74), (46, 80), (42, 80), (42, 70), (46, 66)], 2, (0, -1, 0), BOLD)
    # Screwdriver.
    plate(s, t, [(76, 50), (86, 50), (86, 80), (76, 80)], 3, (0, -1, 0))
    plate(s, t, [(79.5, 18), (82.5, 18), (82.5, 50), (79.5, 50)], 1.5, (0, -1, 0))
    # Tape measure.
    plate(s, t, [(112 + a, 50 + b) for a, b in oval(0, 0, 16, 16, count=40)[:-1]], 8, (0, -1, 0))
    circle(s, t, 112, 50, 5, DETAIL)
    for x, z in ((17, 78), (50, 84), (81, 84), (112, 70)):
        s.box(x - 1, 2, z, 2, 6, 2, .4)
