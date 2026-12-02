from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, panel

DESCRIPTION = "A store shelf holds the same product at three sizes, each with a price tag on the shelf edge, the middle tag in bold."


def draw(s):
    panel(s, -6, 0, 0, 152, 90, 3)
    block(s, -6, 0, 20, 152, 46, 4)
    for i, (w, h) in enumerate(((26, 30), (32, 40), (38, 50))):
        x = 6 + i*48
        block(s, x, 8, 24, w, 24, h, 2)
        f = front(s, x, 32, 24)
        f.box(4, h*.3, w - 8, h*.4, 1.5, DETAIL)
        f.line([(6, h*.5), (w - 6, h*.5)], DETAIL)
    block(s, -6, 0, 0, 152, 46, 20)
    for i in range(3):
        t = panel(s, 8 + i*48, 47.5, 12, 26, 12, 1.5, 1, BOLD if i == 1 else EDGE)
        t.line([(4, 6), (16, 6)], BOLD if i == 1 else DETAIL)
