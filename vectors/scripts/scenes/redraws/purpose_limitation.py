from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, panel, turned

DESCRIPTION = "Labelled storage canisters stand in a row on a shelf, each for one use, one opened with its lid set aside in bold."


def draw(s):
    panel(s, -6, 0, 0, 150, 76, 3)
    block(s, -6, 0, 0, 150, 40, 6)
    front(s, -6, 40, 0).line([(4, 3), (146, 3)], DETAIL)
    for i, h in enumerate((44, 36, 50, 40)):
        x = 14 + i*34
        open_ = i == 2
        turned(s, [(14, 0), (14, h)], x, 20, 6)
        s.line([(x + 14*__import__("math").cos(a/57.3), 20 + 14*__import__("math").sin(a/57.3), 6 + h*.35) for a in range(-40, 141, 8)], DETAIL)
        s.line([(x + 14*__import__("math").cos(a/57.3), 20 + 14*__import__("math").sin(a/57.3), 6 + h*.6) for a in range(-40, 141, 8)], DETAIL)
        if open_:
            s.ring(x, 20, 6 + h - .1, 14, 14, .2, 2)
        else:
            turned(s, [(15, h), (15, h + 5), (5, h + 6), (4, h + 9), (.1, h + 9)], x, 20, 6)
    turned(s, [(15, 0), (15, 5), (5, 6), (4, 9), (.1, 9)], 96, 50, 6, BOLD)
