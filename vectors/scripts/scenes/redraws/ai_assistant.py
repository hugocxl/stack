from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, joint_arm, loop, rounded, turned, xy

DESCRIPTION = "A compact articulated arm extends one simple output tile out over a clear work mat."


def draw(s):
    s.box(30, -20, 0, 110, 90, 3, 6)
    mat = xy(30, -20, 3)
    draw_on(s, mat, loop(rounded(8, 8, 94, 74, 4)), DETAIL)
    turned(s, [(14, 0), (14, 6), (8, 8), (8, 14)], 0, 30, 0, steps=2)
    joint_arm(s, [(0, 30, 14), (8, 30, 62), (60, 30, 72), (82, 30, 54)], 3.2)
    s.box(66, 12, 34, 34, 36, 4, 4, BOLD)
    tile = xy(66, 12, 38)
    draw_on(s, tile, [(7, 12), (27, 12)], EDGE)
    draw_on(s, tile, [(7, 20), (22, 20)], DETAIL)
    draw_on(s, tile, [(7, 26), (25, 26)], DETAIL)
