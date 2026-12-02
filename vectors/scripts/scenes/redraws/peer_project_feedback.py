from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, picture, tilted

DESCRIPTION = "A studio easel holds a member's drawing board with two sticky-note comments, the newest in bold."


def draw(s):
    s.tube([(46, -14, 0), (46, -2, 96)], 2.2, EDGE)
    board = tilted(s, 0, 14, 22, 92, 70, 12, 3, 1)
    for x in (12, 80):
        s.tube([(x, 22, 0), (x, 13, 40)], 2.2, EDGE)
    block(s, -4, 12, 18, 100, 8, 4)
    picture(board, 8, 8, 60, 50)
    n = board.raise_(54, 34, 26, 24, 1, 0, EDGE)
    n.rows(4, 18, (16, 12), 5)
    n2 = board.raise_(64, 6, 24, 22, 1, 0, BOLD)
    n2.rows(4, 16, (16, 10), 5)
