from geometry import BOLD, DETAIL
from scenes.redraws._s6 import slab

DESCRIPTION = "A strip of film lies flat with sprocket holes on both edges, its last frame outlined in bold with a play mark."


def draw(s):
    f = slab(s, 0, 0, 0, 160, 40, 1.4, 1)
    for i in range(20):
        f.box(3 + i*8, 3, 4, 3, .8, DETAIL)
        f.box(3 + i*8, 34, 4, 3, .8, DETAIL)
    for i in range(5):
        f.box(4 + i*31, 10, 28, 20, 1, BOLD if i == 4 else DETAIL)
    f.glyph("play", 128 + 14, 20, 6, BOLD)
    f.line([(126, 10), (126, 30)], BOLD)
