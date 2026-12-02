from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A tablet on a stand shows a photograph of a pine tree traced by a fitted dashed selection with bold corner handles.'


def draw(s):
    slab(s, 10, -26, 0, 100, 26, 6, 4)
    f = lean(s, 0, 0, 4, 16)
    sc, (w, h) = phone(s, f, 120, 88, 4)
    sc.line([(0, 14), (w, 18)], DETAIL)
    pts = [(55, 74), (42, 50), (48, 50), (36, 30), (74, 30), (62, 50), (68, 50)]
    sc.loop(pts, EDGE)
    sc.line([(55, 30), (55, 22)], EDGE)
    off = [(55, 78), (38, 50), (44, 52), (31, 27), (60, 26), (79, 27), (66, 52), (72, 50)]
    sc.loop(off, BOLD, dashed=True)
    for x, y in ((30, 20), (80, 20), (30, 80), (80, 80)):
        sc.rect(x - 2, y - 2, 4, 4, 0, BOLD)
    sc.circle(92, 66, 6, DETAIL)
