from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import ground, line, rrect
from scenes.redraws._s7 import phone_dock

DESCRIPTION = "A bank check lies on the desk in front of a docked smartphone whose camera screen frames the same check with its amount box and signature line."


def draw(s):
    screen = phone_dock(s)
    for (u, v) in ((4, 30), (34, 30), (4, 60), (34, 60)):
        du = 4 if u < 20 else -4
        dv = 4 if v < 40 else -4
        line(s, screen, [(u + du, v), (u, v), (u, v + dv)], BOLD)
    rrect(s, screen, 7, 36, 24, 18, 1, EDGE)
    line(s, screen, [(10, 48), (20, 48)], DETAIL)
    rrect(s, screen, 22, 44, 7, 4, .8, EDGE)
    line(s, screen, [(18, 40), (28, 40)], DETAIL)
    s.circle = None
    s.box(-20, 46, 0, 84, 38, .8, 1, EDGE)
    chk = ground(-20, 84, .8)
    line(s, chk, [(6, 30), (30, 30)], DETAIL)
    rrect(s, chk, 58, 20, 20, 8, 1, EDGE)
    line(s, chk, [(6, 20), (50, 20)], DETAIL)
    line(s, chk, [(44, 8), (50, 12), (54, 8), (60, 12), (66, 9)], EDGE)
    line(s, chk, [(42, 6), (78, 6)], DETAIL)
