from scenes.redraws._s0 import BOLD, DETAIL, EDGE, arc, circle, draw_on, loop, xy

DESCRIPTION = "A verification keypad of nine picture tiles has a separate, larger loudspeaker key for its audio challenge."

MARKS = ("circle", "tri", "square", "tri", "circle", "bar", "square", "bar", "circle")


def mark(s, top, kind, u, v):
    if kind == "circle":
        draw_on(s, top, circle(u, v, 3, n=20), DETAIL)
    elif kind == "tri":
        draw_on(s, top, loop([(u - 3, v - 2.5), (u + 3, v - 2.5), (u, v + 3)]), DETAIL)
    elif kind == "square":
        draw_on(s, top, loop([(u - 2.6, v - 2.6), (u + 2.6, v - 2.6), (u + 2.6, v + 2.6), (u - 2.6, v + 2.6)]), DETAIL)
    else:
        draw_on(s, top, [(u - 3, v), (u + 3, v)], DETAIL)


def draw(s):
    s.box(0, 0, 0, 104, 66, 8, 6)
    for k, kind in enumerate(MARKS):
        i, j = k % 3, k // 3
        x, y = 6 + i*19, 6 + j*19
        s.box(x, y, 8, 16, 16, 3, 2)
        mark(s, xy(x, y, 11), kind, 8, 8)
    s.box(66, 10, 8, 32, 46, 6, 4, BOLD)
    top = xy(66, 10, 14)
    draw_on(s, top, loop([(8, 19), (12, 19), (18, 13), (18, 33), (12, 27), (8, 27)]), BOLD)
    for r in (5, 9):
        draw_on(s, top, arc(18, 23, r, -50, 50, 12), BOLD)
