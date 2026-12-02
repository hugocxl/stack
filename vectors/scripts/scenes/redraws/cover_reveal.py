from scenes.redraws._s1 import BOLD, DETAIL, EDGE, circ, frame, seg, tilt

DESCRIPTION = "A cloth is drawn back from a canvas on an easel, its lifted corner revealing part of a landscape painting."


def draw(s):
    at = tilt(0, 20, 0, 78)
    for x in (12, 76):
        s.tube([(x, 26, 0), at(x, 112)], 1.8, EDGE)
    s.tube([(44, -10, 0), at(44, 96)], 1.6, EDGE)
    canvas = tilt(4, 18.5, 20, 78)
    inner = frame(s, canvas, 80, 64, 3)
    seg(s, inner, [(30, 2), (46, 16), (56, 8), (66, 20), (74, 12)], EDGE)
    circ(s, inner, 66, 6, 3, DETAIL)
    cloth = tilt(3, 23, 19, 78)
    drape = [(-2, 66), (84, 66), (84, 34), (50, 16), (26, -2), (-2, -2)]
    s.face([cloth(u, v) for u, v in drape], BOLD)
    for u in (14, 30, 46):
        seg(s, cloth, [(u, 64), (u - 4, 6 + u*.2)], DETAIL)
    fold = tilt(3, 25, 19, 78)
    s.face([fold(84, 34), fold(50, 16), fold(74, 12)], EDGE)
    s.box(0, 18, 18, 88, 8, 2, 1)
