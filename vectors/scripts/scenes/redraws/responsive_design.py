from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line, rows, rrect
from scenes.redraws._s7 import monitor, phone_dock

DESCRIPTION = "A desktop monitor, a tablet lying flat and a docked phone show the same page reflowed from three columns to two to one."


def draw(s):
    screen = monitor(s, 104, 70, x=0, y=0)
    for c in range(3):
        rrect(s, screen, 6 + c*31, 6, 27, 40, 2, EDGE)
    line(s, screen, [(6, 54), (40, 54)], EDGE)
    s.box(-10, 34, 0, 64, 46, 4, 4)
    t = ground(-10, 80, 4)
    rrect(s, t, 4, 4, 56, 38, 2, EDGE)
    for c in range(2):
        rrect(s, t, 8 + c*25, 8, 22, 22, 1.5, DETAIL)
    line(s, t, [(8, 36), (30, 36)], EDGE)
    import scenes.redraws._s7 as k
    s_phone = phone_dock
    from scenes.redraws._s2 import Plane
    # The phone docked to the right, its screen in one column.
    shift = 84
    p = phone_dock_at(s, shift)
    rrect(s, p, 4, 30, 18, 24, 1.5, DETAIL)
    line(s, p, [(4, 58), (16, 58)], EDGE)


def phone_dock_at(s, x):
    from math import cos, radians, sin
    from scenes.redraws._s2 import Plane, plate
    s.box(x - 6, 40, 0, 40, 30, 6, 5)
    a = radians(12)
    p = Plane((x, 60, 6), (1, 0, 0), (0, -sin(a), cos(a)), (0, cos(a), sin(a)))
    plate(s, p, 0, 0, 28, 56, 4, 5)
    rrect(s, p, 2, 4, 24, 48, 2, EDGE)
    return Plane(p.at(2, 4, .02), p.u, p.v, p.n)
