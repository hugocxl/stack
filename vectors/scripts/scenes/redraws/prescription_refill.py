from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, jar, panel, slab, spanel

DESCRIPTION = "A pharmacist's pill counting tray holds tablets ready to pour into an open bottle, the counted row in bold."


def draw(s):
    slab(s, 0, 0, 0, 110, 70, 2, 3)
    panel(s, 0, 2, 0, 110, 8, 2)
    spanel(s, 2, 70, 0, 68, 8, 2)
    tray = slab(s, 4, 6, 2, 102, 60, .1)
    tray.line([(60, 0), (60, 60)], DETAIL)
    for j in range(3):
        for i in range(5):
            s.disk(12 + i*9, 16 + j*12, 2, 3.4, 3.4, 2, BOLD if j == 1 else EDGE)
    panel(s, 0, 70, 0, 110, 8, 2)
    spanel(s, 110, 70, 0, 68, 8, 2)
    block(s, 70, 70, 2, 30, 10, 4, 2)
    jar(s, 150, 40, 0, 18, 40, 0)
    s.ring(150, 40, 40, 18, 18, .1, 2)
