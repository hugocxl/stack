from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, hcyl, slab, tube

DESCRIPTION = "An open toolbox shows a lifted tray of everyday tools above its deep bin, the hammer in bold."


def draw(s):
    box = block(s, 0, 0, 0, 120, 56, 34, 2)
    box.box(3, 3, 114, 50, 0, DETAIL)
    for x in (2, 116):
        tube(s, [(x, 20, 34), (x + 2, 20, 50)], 1.3, EDGE)
    tray = block(s, 4, 6, 50, 112, 44, 10, 1)
    tray.box(2, 2, 108, 40, 0, DETAIL)
    tray.line([(56, 2), (56, 42)], DETAIL)
    tube(s, [(20, 30, 62), (60, 30, 62)], 2, BOLD)
    block(s, 54, 22, 59, 10, 16, 8, 1, BOLD)
    tube(s, [(66, 18, 62), (100, 18, 62)], 1.4, EDGE)
    hcyl(s, 98, 18, 62, 3, 14, "x")
    slab(s, 68, 30, 60, 40, 8, 2, 1)
    for x in (24, 96):
        tube(s, [(x, 6, 66), (x, 6, 74), (x + 1, 50, 74), (x, 50, 66)], 1.2, EDGE)
