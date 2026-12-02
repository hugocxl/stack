from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, top

DESCRIPTION = "A sealed envelope arcs along a dashed path into the intake slot of a rack server with drive bays and status lights."


def draw(s):
    for z in (0, 24):
        s.box(60, 0, z, 90, 60, 24, 2)
        f = front(s, 60, 60, z)
        for k in range(4):
            f.rect(6 + k*14, 5, 12, 14, 1, DETAIL)
        f.circle(80, 12, 1.8, BOLD if z else DETAIL)
    tp = top(s, 60, 60, 48)
    tp.rect(20, 26, 50, 6, 2, EDGE)
    path = [(-20 + t*1.0, 30, 70 + 40*(1 - ((t - 60)/60)**2)) for t in range(0, 121, 4)]
    s.line(path[:24], DETAIL, dashed=True)
    s.line([(path[24][0], 30, path[24][2]), (105, 30, 52)], DETAIL, dashed=True)
    env = front(s, -40, 30, 60)
    env.plate([(0, 0), (44, 0), (44, 28), (0, 28)], 2, BOLD)
    env.line([(0, 28), (22, 12), (44, 28)], EDGE)
    env.line([(0, 0), (16, 16)], DETAIL)
    env.line([(44, 0), (28, 16)], DETAIL)
