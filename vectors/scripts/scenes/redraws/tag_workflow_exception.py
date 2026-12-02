from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, ring_plate, top

DESCRIPTION = "A looped workflow tag lies flat with a three-step route printed on it, and a warning triangle clips to its edge."


def draw(s):
    t = top(s, 0, 70, 0)
    t.plate([(0, 0), (110, 0), (110, 70), (24, 70), (0, 48), (0, 22)], 2.4)
    ring_plate(t.at(0, 0, 0), 16, 35, 7, 2, 1)
    t.line(arc_pts(-14, 35, 22, 30, 330, 40), EDGE)
    steps = [(40, 20), (64, 50), (90, 26)]
    t.line([(40, 20), (52, 20), (52, 50), (64, 50), (78, 50), (78, 26), (90, 26)], BOLD)
    for i, (x, y) in enumerate(steps):
        t.at(0, 0, 0).raised(arc_pts(x, y, 6, 0, 360, 24)[:-1], 1.4, BOLD if i == 2 else EDGE)
    t.rules(34, 62, [50, 36], 0, GUIDE)
    warning(s, 106, 72, 0, 32)
