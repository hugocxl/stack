from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, slab, xz

DESCRIPTION = "Two bank cards stand in a leather card holder, the second card sliding out past the first under a swap-arrow badge."


def card(s, x, y, z, ink=EDGE):
    face = slab(s, xz(x, y, z), rounded(0, 0, 80, 50, 5), 1.4, ink)
    draw_on(s, face, loop(rounded(8, 24, 12, 9, 2)), EDGE)
    draw_on(s, face, [(10, 28.5), (18, 28.5)], DETAIL)
    draw_on(s, face, [(14, 24), (14, 33)], DETAIL)
    draw_on(s, face, [(56, 42), (63, 46), (70, 42)], EDGE)
    draw_on(s, face, [(58, 34), (58, 40)], DETAIL)
    draw_on(s, face, [(63, 34), (63, 40)], DETAIL)
    draw_on(s, face, [(68, 34), (68, 40)], DETAIL)
    draw_on(s, face, [(55, 33), (71, 33)], DETAIL)
    for k in range(4):
        draw_on(s, face, [(8 + 15*k, 12), (19 + 15*k, 12)], DETAIL)


def draw(s):
    slab(s, xz(-6, -8, 0), rounded(0, 0, 98, 22, 6), 2)
    card(s, 22, -4, 26, BOLD)
    card(s, 4, 2, 12)
    front = slab(s, xz(-6, 8, 0), rounded(0, 0, 98, 22, 6), 2)
    draw_on(s, front, loop(rounded(4, 4, 90, 14, 4)), DETAIL)
    badge(s, "refresh", 112, 10, 56, 10)
