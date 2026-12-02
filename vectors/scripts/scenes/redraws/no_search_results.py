from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A magnifier on its stand leans over an empty specimen dish that holds nothing to find.'


def draw(s):
    s.disk(0, 0, 0, 42, 42, 4)
    s.disk(0, 0, 4, 36, 36, 8)
    s.ellipse(0, 0, 12, 32, 32, DETAIL)
    s.ellipse(0, 0, 5, 33, 33, GUIDE)
    slab(s, 50, -20, 0, 34, 34, 6, 6)
    s.tube([(67, -3, 6), (67, -3, 70)], 2.2)
    s.tube([(67, -3, 70), (40, -3, 78)], 1.8)
    f = lean(s, 0, -3, 80, 60)
    s.tube([f.p(20 + 22*cos(radians(t)), 22*sin(radians(t))) for t in range(0, 361, 6)], 2.6, BOLD)
