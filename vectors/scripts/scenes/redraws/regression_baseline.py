from geometry import BOLD, DETAIL, EDGE

DESCRIPTION = "Pegs of scattered heights stand on a gridded base, and one straight fitted rod runs through the cloud of their tips."

POINTS = ((10, 20, 14), (18, 44, 24), (30, 30, 20), (42, 54, 34), (50, 22, 27), (62, 40, 40),
          (72, 60, 44), (80, 28, 38), (92, 46, 52), (104, 34, 50), (112, 56, 62))


def draw(s):
    s.box(0, 0, 0, 124, 76, 5, 4)
    for k in range(1, 6):
        s.line([(k*20.6, 3, 5.02), (k*20.6, 73, 5.02)], DETAIL)
    for k in range(1, 4):
        s.line([(3, k*19, 5.02), (121, k*19, 5.02)], DETAIL)
    for x, y, z in sorted(POINTS, key=lambda p: p[0] + p[1]):
        s.line([(x, y, 5), (x, y, z)], DETAIL)
        s.disk(x, y, z, 2.6, 2.6, 2.2)
    s.tube([(2, 38, 13), (122, 38, 63)], 1.5, BOLD)
