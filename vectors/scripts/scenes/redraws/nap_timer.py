from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A twin-bell alarm clock stands on a plump stitched pillow, its hands set for a short nap.'


def draw(s):
    from scenes.redraws._sf import turned
    pl = slab(s, 20, 12, 0, 90, 56, 16, 20)
    pl.top.rect(7, 7, 76, 42, 16, GUIDE)
    pl.front.line([(8, 8), (82, 8)], DETAIL)
    for k in range(6):
        pl.top.line([(12 + k*13, 3), (12 + k*13, 5)], DETAIL)
    for x in (52, 78):
        s.tube([(x, 40, 16), (x - 3, 40, 22)], 1.6)
    c = front(s, 65, 40, 44)
    c.plate(circ(0, 0, 24), 10)
    c.circle(0, 0, 20, DETAIL)
    for k in range(12):
        a = radians(k*30)
        c.line([(17*cos(a), 17*sin(a)), (19*cos(a), 19*sin(a))], DETAIL)
    c.line([(0, 12), (0, 0), (9, 5)], BOLD)
    c.circle(0, 0, 1.6, EDGE)
    c.line([(0, 0), (14*cos(radians(10)), 14*sin(radians(10)))], GUIDE)
    for dx in (-16, 16):
        turned(s, [(.3, 0), (8, 0), (8.6, 3), (6, 8), (.3, 9)], 65 + dx, 34, 64, EDGE, steps=3)
    s.tube([(52, 34, 72), (65, 34, 76), (78, 34, 72)], 1.6)
