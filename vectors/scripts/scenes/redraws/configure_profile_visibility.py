from scenes.redraws._s1 import BOLD, DETAIL, EDGE, frame, front, rbox, seg

DESCRIPTION = "A window's venetian blind is half lowered with its slats tilted, its tilt wand turned in bold."


def draw(s):
    inner = frame(s, front(0, 0, 0), 90, 104, 5, EDGE, 5)
    seg(s, inner, [(40, 0), (40, 94)], DETAIL)
    seg(s, inner, [(0, 47), (80, 47)], DETAIL)
    s.box(2, 0, 96, 86, 8, 6, 1)
    for k in range(14):
        z = 92 - k*3.2
        rbox(s, (6, 2, z), (78, 0, 0), (0, 6, -1.6), (0, 0, .4), EDGE, edges=True)
    s.box(4, 1, 46, 82, 8, 2.4, 1)
    for x in (24, 66):
        s.line([(x, 5, 96), (x, 5, 48)], DETAIL)
    s.tube([(80, 9, 96), (80, 9, 52)], 1.2, BOLD)
