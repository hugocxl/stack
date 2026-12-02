from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A Newton's cradle hangs its row of steel balls at rest, with one lifted ball's swing shown only as faint outlines under a slash badge."


def draw(s):
    from scenes.redraws._sf import turned
    slab(s, 0, 0, 0, 120, 60, 5, 4)
    for x in (8, 112):
        for y in (10, 50):
            post(s, x, y, 5, 76, 1.6)
    s.tube([(8, 10, 81), (112, 10, 81)], 1.6)
    xs = [36, 48, 60, 72, 84]
    for x in xs:
        s.line([(x, 10, 81), (x, 30, 30)], DETAIL)
    for x in xs:
        turned(s, [(.3, -6), (4.2, -4.2), (6, 0), (4.2, 4.2), (.3, 6)], x, 30, 30, EDGE, steps=3)
    s.tube([(8, 50, 81), (112, 50, 81)], 1.6)
    for x in xs:
        s.line([(x, 50, 81), (x, 30, 30)], DETAIL)
    for a in (25, 45):
        s.ellipse(36 - 51*sin(radians(a)), 30, 81 - 51*cos(radians(a)), 0.01, 0.01, GUIDE)
        f = front(s, 36 - 51*sin(radians(a)), 31, 81 - 51*cos(radians(a)))
        f.circle(0, 0, 6, GUIDE, dashed=True)
    badge(s, "slash", 104, 56, 56, 11)
