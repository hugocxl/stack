from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A painted two-handled amphora stands on a museum plinth, a paper provenance tag tied to one handle tracing three owners down a short timeline.'


def draw(s):
    from scenes.redraws._sf import turned
    p = block(s, -36, -36, 0, 72, 72, 40)
    p.front.rect(4, 4, 64, 32, 1.5, GUIDE)
    p.side.rect(4, 4, 64, 32, 1.5, GUIDE)
    p.front.rect(22, 16, 28, 9, 1.2, DETAIL)
    p.front.line([(26, 20.5), (44, 20.5)], DETAIL)
    z = 40
    s.disk(0, 0, z, 14, 14, 3)
    prof = [(.5, 0), (9, 0), (10, 4), (17, 14), (24, 30), (25, 40), (21, 54), (13, 64), (9, 70), (9, 82), (12, 85), (12, 88), (.5, 88)]
    for dy in (-1,):
        s.tube([(-10, 0, z + 82), (-28, 0, z + 82), (-32, 0, z + 72), (-24, 0, z + 58)], 1.8)
    turned(s, prof, 0, 0, z + 3, EDGE, steps=4)
    for hh, r in ((26, 23.2), (30, 24.1), (48, 23), (52, 21.4)):
        s.ellipse(0, 0, z + 3 + hh, r, r, DETAIL, -45, 135)
    for a in range(-40, 136, 10):
        ca, sa = cos(radians(a)), sin(radians(a))
        s.line([(24.5*ca, 24.5*sa, z + 34), (24.6*ca, 24.6*sa, z + 40)], DETAIL)
    for a in range(-35, 131, 20):
        s.ellipse(20.5*cos(radians(a)), 20.5*sin(radians(a)), z + 61, 1, 1, DETAIL)
    s.ellipse(0, 0, z + 91, 12, 12, DETAIL)
    s.ellipse(0, 0, z + 91, 8, 8, GUIDE)
    s.tube([(10, 0, z + 82), (28, 0, z + 82), (32, 0, z + 72), (24, 0, z + 58)], 1.8)
    s.line([(31, 0, z + 74), (31, 14, z + 56), (31, 28, z + 38)], DETAIL)
    t = front(s, 18, 30, z - 8)
    t.plate([(0, 0), (34, 0), (34, 44), (8, 44), (0, 36)], 1, BOLD)
    t.circle(7, 36, 1.8, EDGE)
    t.line([(14, 6), (14, 32)], DETAIL)
    for i in range(3):
        t.circle(14, 8 + i*11, 2.2, BOLD if i == 2 else EDGE)
        t.line([(20, 9 + i*11), (30, 9 + i*11)], DETAIL)
        t.line([(20, 6 + i*11), (26, 6 + i*11)], GUIDE)
