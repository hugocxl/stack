from scenes.redraws._s0 import BOLD, DETAIL, GUIDE, draw_on, tube, turned, xz

DESCRIPTION = "Marker posts trace a path across a cutaway block of terrain to a selected gate at its far end."


def draw(s):
    s.box(0, 0, 0, 110, 70, 16, 3)
    front = xz(0, 70, 0)
    for v in (5, 10):
        draw_on(s, front, [(2, v), (30, v + 2), (70, v - 1), (108, v + 1)], DETAIL)
    path = [(12, 52), (34, 52), (34, 24), (64, 24), (64, 48), (86, 48)]
    s.line([(x, y, 16) for x, y in path], GUIDE, dashed=True)
    for x, y in path[:-1]:
        turned(s, [(5, 0), (5, 4), (4, 14), (2.4, 17)], x, y, 16, steps=2)
    for y in (32, 62):
        tube(s, [(92, y, 16), (92, y, 58)], 3, BOLD)
    
    tube(s, [(92, 30, 60), (92, 64, 60)], 3, BOLD)
