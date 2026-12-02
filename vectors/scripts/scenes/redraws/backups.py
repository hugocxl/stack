from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rounded, xy, xz

DESCRIPTION = "Two backup tape cartridges stand side by side in a loading dock, the copy half pulled up and its reel window showing."


def cartridge(s, x, y, z, ink=EDGE):
    s.box(x, y, z, 30, 26, 70, 2.5, ink)
    front = xz(x, y + 26, z)
    draw_on(s, front, loop(rounded(5, 32, 20, 26, 2)), DETAIL)
    draw_on(s, front, circle(15, 45, 8, n=40), DETAIL)
    draw_on(s, front, circle(15, 45, 3, n=20), EDGE)
    for k in range(4):
        draw_on(s, front, [(6, 8 + 4*k), (24, 8 + 4*k)], DETAIL)
    draw_on(s, xy(x, y, z + 70), loop(rounded(6, 8, 18, 10, 2)), DETAIL)


def draw(s):
    s.box(-6, -6, 0, 82, 40, 22, 3)
    for k in range(6):
        s.line([(-6 + 8 + 11*k, 34, 6), (-6 + 14 + 11*k, 34, 6)], DETAIL)
    cartridge(s, 0, 0, 10)
    cartridge(s, 40, 0, 34, BOLD)
