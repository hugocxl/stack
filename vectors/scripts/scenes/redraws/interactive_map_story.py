from scenes.redraws._s4 import *

DESCRIPTION = "An accordion-folded relief map carries one continuous route through two card-sized story windows."


def draw(s):
    faces = map_fold(s, 0, 0, 0, 4, 42, 96, 12)
    route = [(8, 14), (30, 34), (20, 62), (36, 84)]
    for i, at in enumerate(faces):
        for k, (a, b) in enumerate(((6, 22), (14, 58), (26, 40))):
            path(s, at, smooth([(a, b), (a + 8, b + 6), (a + 18, b + 2), (a + 26, b + 10)], 3), GUIDE)
    segs = [[(4, 10), (20, 22), (42, 30)], [(0, 30), (18, 46), (42, 52)], [(0, 52), (22, 62), (42, 70)],
            [(0, 70), (16, 78), (30, 86)]]
    for at, seg in zip(faces, segs):
        path(s, at, smooth(seg, 4), BOLD)
    for at, (u, v) in ((faces[1], (6, 56)), (faces[3], (4, 74))):
        rect(s, at, u, v, 30, 20, 2, EDGE)
        lines(s, at, u + 4, v + 14, [18, 12], 5)
    circle(s, faces[0], 4, 10, 2.4, BOLD)
    circle(s, faces[3], 30, 86, 2.4, BOLD)
