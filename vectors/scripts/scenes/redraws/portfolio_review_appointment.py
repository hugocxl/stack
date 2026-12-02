from geometry import DETAIL, EDGE
from scenes.redraws._s6 import badge, panel, tube

DESCRIPTION = "A zipped artist's portfolio case stands upright on its edge with carry handles, beside a clock badge."


def draw(s):
    tube(s, [(40, -6, 84), (40, -6, 96), (70, -6, 96), (70, -6, 84)], 1.8, EDGE)
    panel(s, 0, -8, 0, 110, 86, 5, 4)
    f = panel(s, 0, 0, 0, 110, 86, 6, 4)
    f.line([(4, 82), (106, 82), (106, 4)], DETAIL, dashed=True)
    f.box(10, 50, 34, 22, 2, DETAIL)
    tube(s, [(40, 2, 84), (40, 2, 98), (70, 2, 98), (70, 2, 84)], 1.8, EDGE)
    f.box(96, 70, 6, 12, 1.5, EDGE)
    badge(s, "clock", 122, 20, 20, 13)
