from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, turned, xy, xz

DESCRIPTION = "A mushroom emergency-stop button rises from a square housing inside a guard collar, an outlined stop square on its cap."


def draw(s):
    s.box(0, 0, 0, 80, 80, 26, 6)
    top = xy(0, 0, 26)
    for u, v in ((7, 7), (73, 7), (7, 73), (73, 73)):
        draw_on(s, top, circle(u, v, 2, n=16), DETAIL)
        draw_on(s, top, [(u - 1.4, v), (u + 1.4, v)], DETAIL)
    front = xz(0, 80, 0)
    draw_on(s, front, loop([(10, 8), (70, 8), (70, 16), (10, 16)]), DETAIL)
    turned(s, [(30, 26), (30, 32), (26, 33)], 40, 40, 0, steps=1)
    s.ellipse(40, 40, 33, 26, 26, DETAIL)
    turned(s, [(10, 33), (10, 42)], 40, 40, 0, steps=1)
    turned(s, [(22, 42), (24, 46), (24, 50), (21, 54)], 40, 40, 0, ink=BOLD, steps=4)
    cap = xy(40, 40, 54.1)
    draw_on(s, cap, loop([(-8, -8), (8, -8), (8, 8), (-8, 8)]), BOLD)
