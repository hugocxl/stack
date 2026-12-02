from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, hatch, side

DESCRIPTION = "One variance column is built from three stacked blocks of different heights, each with its own face pattern, beside a bracket spanning the total."


def draw(s):
    s.box(-10, -10, 0, 60, 60, 4, 3)
    z = 4
    for i, h in enumerate((44, 28, 18)):
        s.box(0, 0, z, 40, 40, h, 1, BOLD if i == 1 else EDGE)
        f = front(s, 0, 40, z)
        sd = side(s, 40, 40, z)
        if i == 0:
            for a in range(4):
                for b in range(4):
                    f.circle(6 + a*9.5, 6 + b*10, 1, DETAIL)
        elif i == 1:
            hatch(f, 0, 0, 40, h, 5, DETAIL)
        else:
            for k in range(1, 4):
                f.line([(0, k*h/4), (40, k*h/4)], DETAIL)
        z += h
    s.line([(-6, 52, 4), (-6, 56, 4), (-6, 56, z), (-6, 52, z)], GUIDE)
