from scenes.redraws._s4 import *

DESCRIPTION = "A chain lies on the table with its middle link split open, the two ends no longer joined."


def draw(s):
    chain(s, 0, 0, 0, 2, 44, 22, 3.4)
    chain(s, 54.6, 0, 0, 1, 44, 22, 3.4, [BOLD], gap_at=0) if False else None
    ring = capsule(44, 22)
    n = len(ring)
    a, b = ring[:int(n*.40)], ring[int(n*.60):]
    for run in (a, b):
        s.tube([(54.6 + u, 0, v) for u, v in run], 3.4, BOLD)
    chain(s, 81.8, 0, 0, 2, 44, 22, 3.4)
