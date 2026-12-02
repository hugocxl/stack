from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Three course books stand on a shelf, and the next one is pulled half out, its bookmark ribbon showing where the lesson begins.'


def draw(s):
    b = block(s, 0, 0, 0, 150, 60, 6)
    for i, (x, w, h) in enumerate(((10, 18, 86), (30, 22, 92), (54, 16, 80), (96, 20, 88), (118, 24, 78))):
        if i == 3:
            continue
        bk = block(s, x, 6, 6, w, 46, h)
        bk.front.line([(2, h - 10), (w - 2, h - 10)], DETAIL)
        bk.front.line([(2, 10), (w - 2, 10)], DETAIL)
    bk = block(s, 74, 26, 6, 20, 46, 88, BOLD)
    bk.front.line([(2, 78), (18, 78)], DETAIL)
    bk.front.line([(2, 10), (18, 10)], DETAIL)
    bk.front.circle(10, 46, 5, EDGE)
    bk.front.glyph("play", 10.6, 46, 2.6, BOLD)
    s.face([(84, 34, 94), (88, 34, 94), (88, 34, 100), (86, 34, 97), (84, 34, 100)], BOLD) if False else None
    rb = side(s, 94, 52, 6)
    rb.plate([(0, 74), (5, 74), (5, 56), (2.5, 59), (0, 56)], .6, BOLD)
