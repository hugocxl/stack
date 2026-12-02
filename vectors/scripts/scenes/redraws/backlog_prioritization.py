from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, slab, rounded, tube, xz

DESCRIPTION = "A weighted sorting arm lifts one high-priority card from a full card file onto an elevated rack that already holds another."


def card(s, x, y, z, ink=EDGE, w=34, h=24):
    face = slab(s, xz(x, y, z), rounded(0, 0, w, h, 2), 1.2, ink)
    draw_on(s, face, [(4, h - 6), (4 + w*.5, h - 6)], DETAIL)
    draw_on(s, face, [(4, h - 11), (4 + w*.3, h - 11)], DETAIL)
    return face


def draw(s):
    for x in (74, 118):
        tube(s, [(x, 4, 0), (x, 4, 54)], 1.8)
    s.box(70, -6, 54, 52, 24, 4, 2)
    card(s, 80, 6, 58)
    s.box(0, 0, 0, 46, 70, 4, 3)
    s.box(0, 0, 4, 3, 70, 22, 1)
    for k in range(9):
        card(s, 6, 6 + 7*k, 4 + (2 if k % 3 == 0 else 0), EDGE, 34, 22)
    s.box(43, 0, 4, 3, 70, 22, 1)
    s.box(0, 67, 4, 46, 3, 14, 1)
    tube(s, [(28, 30, 0), (28, 30, 80), (98, 30, 80)], 2)
    s.box(18, 22, 82, 16, 16, 10, 3)
    tube(s, [(98, 30, 80), (98, 30, 72)], 1.2)
    card(s, 84, 30, 44, BOLD)
