from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A vernier caliper lies flat, its sliding jaw's fine scale lined up against the coarse scale on the main beam."


def draw(s):
    beam = top(s, 0, 40, 0)
    beam.plate([(0, 0), (170, 0), (170, 16), (0, 16)], 3)
    beam.plate([(0, 0), (12, 0), (12, -40), (6, -46), (0, -40)], 3) if False else None
    jaw = top(s, 0, 40, 0)
    jaw.plate([(0, 16), (14, 16), (14, 60), (8, 70), (0, 66)], 3)
    jaw.plate([(0, 0), (14, 0), (14, -26), (4, -32), (0, -28)], 3)
    for k in range(32):
        x = 18 + k*4.6
        beam.line([(x, 16), (x, 16 - (7 if k % 5 == 0 else 4))], DETAIL)
    sl = top(s, 70, 40, 3)
    sl.plate([(0, -4), (40, -4), (40, 22), (0, 22)], 3, BOLD)
    sl.plate([(0, 22), (12, 22), (12, 60), (6, 68), (0, 62)], 3, BOLD)
    sl.plate([(28, -4), (40, -4), (40, -24), (34, -28), (28, -24)], 3, BOLD) if False else None
    for k in range(9):
        x = 4 + k*4.1
        sl.line([(x, -4), (x, 2 if k % 5 else 4)], BOLD if k == 4 else DETAIL)
    sl.rect(14, 8, 20, 8, 2, DETAIL)
    sl.circle(34, 12, 2.5, EDGE)
