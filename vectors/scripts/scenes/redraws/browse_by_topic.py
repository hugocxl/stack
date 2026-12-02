from scenes.redraws._s0 import BOLD, DETAIL, EDGE, arc, circle, draw_on, loop, rounded, slab, xz

DESCRIPTION = "A topic index box holds three stepped tabbed dividers marked with a folder, a gear and a headset among its cards."


def draw(s):
    s.box(0, 0, 0, 96, 110, 4, 3)
    s.box(0, 0, 4, 3, 110, 14, 1)
    marks = ("folder", "gear", "headset")
    for k in range(3):
        y = 20 + k*30
        for j in range(4):
            slab(s, xz(6, y - 18 + j*4.5, 4), rounded(0, 0, 84, 36, 1), .5)
        tab_u = 8 + k*26
        ink = BOLD if k == 1 else EDGE
        face = slab(s, xz(6, y, 4), [(0, 0), (84, 0), (84, 44), (tab_u + 22, 44), (tab_u + 20, 54), (tab_u + 2, 54), (tab_u, 44), (0, 44)], 1, ink)
        cu, cv = tab_u + 11, 49
        if marks[k] == "folder":
            draw_on(s, face, loop([(cu - 5, cv - 3), (cu + 5, cv - 3), (cu + 5, cv + 2), (cu, cv + 2), (cu - 1, cv + 3.4), (cu - 5, cv + 3.4)]), ink)
        elif marks[k] == "gear":
            draw_on(s, face, circle(cu, cv, 3.6, n=24), ink)
            draw_on(s, face, circle(cu, cv, 1.3, n=12), ink)
        else:
            draw_on(s, face, arc(cu, cv - 1, 4, 180, 0, 14), ink)
            draw_on(s, face, loop(rounded(cu - 5.4, cv - 3.6, 2.6, 4, 1)), ink)
            draw_on(s, face, loop(rounded(cu + 2.8, cv - 3.6, 2.6, 4, 1)), ink)
    s.box(93, 0, 4, 3, 110, 14, 1)
    s.box(0, 107, 4, 96, 3, 14, 1)
