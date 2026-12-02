from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, panel, tube, turned

DESCRIPTION = "A rain barrel under a downspout fills to its brim, its overflow hose spilling onto the ground in bold."


def draw(s):
    panel(s, -40, -30, 0, 130, 130, 3)
    tube(s, [(10, -24, 130), (10, -24, 106), (10, 0, 96), (10, 0, 82)], 5, EDGE)
    block(s, -16, -10, 0, 52, 52, 10, 2)
    turned(s, [(22, 0), (24, 10), (25, 30), (24, 50), (22, 60)], 10, 16, 10)
    s.line([(10 + 22*__import__("math").cos(a/57.3), 16 + 22*__import__("math").sin(a/57.3), 70) for a in range(0, 361, 10)], EDGE)
    for zz in (24, 54):
        s.line([(10 + 25*__import__("math").cos(a/57.3), 16 + 25*__import__("math").sin(a/57.3), zz) for a in range(-45, 136, 8)], DETAIL)
    s.line([(10 + 17*__import__("math").cos(a/57.3), 16 + 17*__import__("math").sin(a/57.3), 69) for a in range(0, 361, 10)], BOLD)
    tube(s, [(32, 30, 64), (44, 36, 64), (52, 44, 48), (56, 60, 1)], 2.2, BOLD)
    s.line([(48 + 14*__import__("math").cos(a/57.3), 66 + 8*__import__("math").sin(a/57.3), 1) for a in range(0, 361, 15)], BOLD)
