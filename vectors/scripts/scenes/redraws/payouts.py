from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, slab

DESCRIPTION = "A cash register drawer slides open with bills in five slots and coins in four cups, one bill stack in bold."


def draw(s):
    body = block(s, 0, 0, 0, 120, 70, 26, 3)
    body.box(8, 8, 104, 30, 2, DETAIL)
    body.raise_(10, 44, 20, 14, 2, 2)
    fr = front(s, 0, 70, 0)
    fr.fill([(4, 3), (116, 3), (116, 21), (4, 21)], DETAIL)
    tray = block(s, 6, 70, 4, 108, 56, 15, 0)
    tray.box(2, 2, 104, 52, 0, DETAIL)
    for i in range(5):
        u = 4 + i*20.8
        tray.line([(u + 20.4, 2), (u + 20.4, 30)], DETAIL)
        bills = slab(s, 6 + u + 2, 74, 9, 16, 26, 2, 1, BOLD if i == 2 else EDGE)
        bills.line([(3, 8), (13, 8)], DETAIL)
    tray.line([(2, 32), (106, 32)], DETAIL)
    for i in range(4):
        cx = 6 + 18 + i*24
        s.ring(cx, 70 + 44, 4, 9, 9, 10, 1.4)
        s.disk(cx, 70 + 44, 4, 7, 7, 4)
    df = front(s, 4, 126, 2)
    block(s, 4, 126, 2, 112, 3, 19)
    df.line([(48, 10), (64, 10)], EDGE)
