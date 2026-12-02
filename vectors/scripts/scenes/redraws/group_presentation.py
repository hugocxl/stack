from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, panel, post, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A meeting-room table with four chairs faces a wall screen showing a rising chart."


def chair(s, x, y, facing):
    for dx in (2, 16):
        for dy in (2, 16):
            post(s, x + dx, y + dy, 0, 18, 1)
    s.box(x, y, 18, 18, 18, 3, 2)
    if facing:
        s.box(x, y + 16, 21, 18, 3, 22, 2)
    else:
        s.box(x, y - 1, 21, 18, 3, 22, 2)


def draw(s):
    s.box(-10, -8, 0, 170, 6, 110, 1)
    scr = left_face(30, -2, 46)
    panel(s, scr, 100, 56, 3, 1.5)
    rrect(s, scr, 4, 4, 92, 48, .8, DETAIL)
    s.line([scr(12, 12), scr(34, 22), scr(54, 18), scr(84, 42)], BOLD)
    for k in range(4):
        seg(s, scr, (14 + k*20, 8), (14 + k*20, 10))
    for x in (40, 80):
        chair(s, x, 24, False)
    for x in (20, 130):
        post(s, x + 20, 50, 0, 32, 1.6)
    s.box(20, 40, 32, 130, 40, 4, 3)
    for x in (130,):
        post(s, x + 16, 76, 0, 32, 1.6)
    for x in (50, 96):
        chair(s, x, 88, True)
    s.box(60, 52, 36, 22, 14, 1.2, 1)
