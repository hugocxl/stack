from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, oval, seg, turned

DESCRIPTION = "A pantry shelf holds three lidded storage jars, the middle one getting a fresh bold label."


def jar(s, x, y, r, h, ink=EDGE, label=DETAIL):
    turned(s, [(r - 2, 0), (r, 2), (r, h), (r - 3, h + 2)], x, y, 6)
    turned(s, [(r - 2, 0), (r - 1, 5), (r - 3, 6)], x, y, 8 + h, ink=ink)
    from math import cos, radians, sin
    for z in (6 + h*.35, 6 + h*.7):
        s.line([(x + r*cos(radians(a)), y + r*sin(radians(a)), z) for a in range(10, 81, 5)], label)
    s.line([(x + r*cos(radians(a)), y + r*sin(radians(a)), 6 + h*.35) for a in range(10, 81, 5)], label)
    s.line([(x + r*cos(radians(10)), y + r*sin(radians(10)), 6 + h*.35), (x + r*cos(radians(10)), y + r*sin(radians(10)), 6 + h*.7)], label)
    s.line([(x + r*cos(radians(80)), y + r*sin(radians(80)), 6 + h*.35), (x + r*cos(radians(80)), y + r*sin(radians(80)), 6 + h*.7)], label)


def draw(s):
    s.box(-24, -20, 0, 150, 40, 6, 1.5)
    s.box(-24, -24, 0, 150, 4, 80, 1)
    jar(s, 0, 0, 17, 44)
    jar(s, 50, 0, 19, 52, BOLD, BOLD)
    jar(s, 100, 0, 15, 36)
