from scenes.redraws._sf import turbine
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, rod

DESCRIPTION = "A wind turbine stands inside a dashed survey boundary of corner stakes, with a surveying instrument on a tripod at one corner."


def draw(s):
    L = 150
    pts = [(-L/2, -L/2, 0), (L/2, -L/2, 0), (L/2, L/2, 0), (-L/2, L/2, 0)]
    s.line(pts + pts[:1], DETAIL, dashed=True)
    for x, y, z in pts:
        rod(s, (x, y, 0), (x, y, 10), 1.4, BOLD)
    turbine(s, 0, 0, 0, 120, 44)
    tx, ty = L/2 + 10, L/2 - 30
    for dx, dy in ((-10, 0), (6, -8), (6, 8)):
        s.line([(tx + dx, ty + dy, 0), (tx, ty, 34)], EDGE)
    s.box(tx - 5, ty - 4, 34, 10, 8, 10, 2)
    rod(s, (tx, ty - 4, 41), (tx, ty + 8, 41), 2.4)
