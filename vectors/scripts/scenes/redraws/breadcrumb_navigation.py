from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, slab, tube, turned, xz

DESCRIPTION = "Small marker posts trace a path across a cutaway block of terrain to a selected gate at its far end."


def draw(s):
    s.box(0, 0, 0, 150, 70, 22, 3)
    front = xz(0, 70, 0)
    for v in (7, 14):
        draw_on(s, front, [(2, v), (40, v + 2), (90, v - 1), (148, v + 1)], DETAIL)
    path = [(10, 50), (40, 50), (40, 26), (80, 26), (80, 46), (118, 46)]
    s.line([(x, y, 22) for x, y in path], GUIDE, dashed=True)
    for x, y in path[:-1]:
        turned(s, [(3, 0), (3, 8), (2, 10)], x, y, 22, steps=1)
    for y in (36, 56):
        tube(s, [(124, y, 22), (124, y, 52)], 2.2, BOLD)
    tube(s, [(124, 34, 52), (124, 58, 52)], 2.2, BOLD)
