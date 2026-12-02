from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, circ, frame, front, seg, slab, tilt

DESCRIPTION = "A framed picture taken down from the wall leans on the floor below its empty hook and a pale outline, under an X badge."


def draw(s):
    slab(s, front(0, 0, 0), [(0, 0), (120, 0), (120, 100), (0, 100)], 4)
    wall = front(0, .1, 0)
    seg(s, wall, [(30, 50), (90, 50), (90, 92), (30, 92), (30, 50)], DETAIL, dashed=True)
    s.line([(60, .1, 94), (60, 3, 94), (60, 3, 96)], EDGE)
    at = tilt(28, 18, 0, 76)
    inner = frame(s, at, 64, 46, 3, BOLD)
    seg(s, inner, [(0, 14), (14, 26), (28, 18), (42, 34), (58, 20)], DETAIL)
    circ(s, inner, 44, 30, 3, DETAIL)
    badge(s, "x", 98, 22, 48, 11)
