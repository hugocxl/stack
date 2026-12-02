from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A looper pedal circles a bold repeat arrow around its glowing ring above one big footswitch, input and output jacks on its sides.'


def draw(s):
    b = slab(s, 0, 0, 0, 80, 120, 26, 6)
    t = b.top
    t.rect(6, 6, 68, 108, 4, GUIDE)
    r = t.at(40, 76)
    r.circle(0, 0, 22, DETAIL)
    r.line([(17*cos(radians(a)), 17*sin(radians(a))) for a in range(110, 420, 10)], BOLD)
    e = radians(420)
    tip = (17*cos(e), 17*sin(e))
    r.line([(tip[0] - 1, tip[1] + 5), tip, (tip[0] + 5, tip[1] + 1)], BOLD)
    for k, x in enumerate((20, 40, 60)):
        kn = t.at(x, 104)
        kn.raised(circ(0, 0, 5), 3).line([(0, 0), (0, 4)], DETAIL)
    cyl(s, 40, 120 - 30, 26, 13, 4, EDGE, 10)
    cyl(s, 40, 120 - 30, 30, 9, 6, EDGE, 6)
    for y in (30, 70):
        s.tube([(80, y, 13), (100, y, 13)], 3)
