from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, fy, loop, panel, post, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A festival site map board on two posts shows the stage, tents and paths, with a download badge."


def draw(s):
    for x in (6, 98):
        post(s, x, -2, 0, 92, 2.4)
    board = left_face(0, 0, 30)
    panel(s, board, 104, 62, 3, 2)
    rrect(s, board, 4, 4, 96, 54, 1.2, DETAIL)
    # The site: a stage, a row of tents, paths, and a you-are-here mark.
    loop(s, board, [(12, 40), (36, 40), (36, 52), (12, 52)], EDGE)
    seg(s, board, (14, 44), (34, 44))
    for k in range(4):
        u = 50 + k*12
        loop(s, board, [(u, 44), (u + 8, 44), (u + 4, 52)], DETAIL)
    s.line([board(24, 40), board(24, 26), board(70, 26), board(70, 44)], GUIDE)
    s.line([board(24, 26), board(24, 10)], GUIDE)
    s.line([board(70, 26), board(90, 26), board(90, 10)], GUIDE)
    for u, v in ((44, 12), (58, 12)):
        rrect(s, board, u, v, 8, 6, 1, DETAIL)
    circle(s, board, 70, 26, 3.4, BOLD)
    circle(s, board, 70, 26, 1, BOLD)
    s.box(-4, -5, 92, 112, 8, 3, 1)
    badge(s, "down", 100, 6, 28, 11)
