from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A tall potted tree with a full crown stands beside a small potted seedling, a stake tied from the big pot steadying it.'


def draw(s):
    from scenes.redraws._sf import turned, seedling
    z = pot(s, 0, 0, 0, 22, 28)
    s.tube([(0, 0, z), (0, 0, z + 50)], 3.4)
    s.tube([(0, 0, z + 34), (-12, 0, z + 48)], 1.6)
    s.tube([(0, 0, z + 40), (12, 0, z + 54)], 1.6)
    blob = [(.4, -14), (12, -11), (17, -2), (15, 8), (8, 14), (.4, 16)]
    for dx, dy, dz, k in ((-14, -6, 52, .9), (14, -4, 56, .95), (0, -10, 72, 1.0), (-8, 8, 62, .9), (10, 10, 66, .85), (0, 4, 80, .8)):
        turned(s, [(r*k*1.15, h*k) for r, h in blob], dx, dy, z + dz, EDGE, steps=4)
    z2 = pot(s, 60, 6, 0, 13, 16)
    s.tube([(55, 3, z2), (53, 1, z2 + 34)], 1)
    seedling(s, 61, 7, z2, 20, 1.2)
    s.line([(53.5, 1.5, z2 + 16), (61, 7, z2 + 16)], BOLD)
