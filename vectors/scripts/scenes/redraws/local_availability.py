from scenes.redraws._s4 import *

DESCRIPTION = "A map pin stands on a neighbourhood map folded open on the table, marking a shop that has the item."


def draw(s):
    faces = map_fold(s, 0, 0, 0, 3, 50, 100, 10)
    for at in faces:
        for v in (20, 50, 80):
            path(s, at, [(2, v), (48, v)], GUIDE)
        path(s, at, [(25, 4), (25, 96)], GUIDE)
    rect(s, faces[1], 30, 56, 16, 16, 1.5, EDGE)
    for at, pts in zip(faces, ([(6, 10), (30, 34), (50, 40)], [(0, 40), (20, 48), (38, 64)])):
        path(s, at, pts, DETAIL)
    x, y, z = faces[1](38, 64)
    pin(s, x, y, z, 12, BOLD)
    badge(s, "check", x + 22, y + 4, z + 40, 9)
