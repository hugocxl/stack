from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, side

DESCRIPTION = "A portable speaker with a fabric grille has rewind, play and forward buttons on top, the play button in bold."


def draw(s):
    t = block(s, 0, 0, 0, 120, 44, 52, 14)
    f = front(s, 0, 44, 0)
    for j in range(6):
        f.line([(10, 8 + j*7), (110, 8 + j*7)], DETAIL)
    for i in range(3):
        b = t.raise_(30 + i*22, 12, 16, 20, 2, 4, BOLD if i == 1 else EDGE)
        b.glyph(("back", "play", "arrow")[i], 8, 10, 5, BOLD if i == 1 else DETAIL)
    side(s, 120, 30, 20).oval(8, 8, 3, 3, DETAIL)
