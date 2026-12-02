from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import Face, hcyl, tube

DESCRIPTION = "A handheld tally counter clicks up search counts, its plunger and digit window in bold."


def draw(s):
    tube(s, [(40, 4, -40), (54, 4, -46), (66, 4, -40), (66, 4, -24)], 3, EDGE)
    hcyl(s, 40, 0, 0, 36, 18, "y")
    s.disk(40, 9, 36, 6, 6, 12, BOLD)
    s.disk(40, 9, 48, 8, 8, 3, BOLD)
    f = Face(s, (40, 18, 0), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, 30, 30, DETAIL)
    f.box(-22, 2, 44, 14, 2, BOLD)
    for i in range(4):
        f.line([(-16 + i*11, 5), (-16 + i*11, 13)], DETAIL)
    f.oval(0, -14, 5, 5, EDGE)
