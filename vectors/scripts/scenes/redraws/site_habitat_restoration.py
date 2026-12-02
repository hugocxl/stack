from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod, side, turned

DESCRIPTION = "A cutaway block of layered soil shows the exposed roots of a young tree and two new shoots growing from its surface."


def draw(s):
    W, D, H = 150, 90, 50
    s.box(0, 0, 0, W, D, H, 2)
    f = front(s, 0, D, 0)
    sd = side(s, W, D, 0)
    for v in (16, 34):
        f.line([(t, v + 3*__import__("math").sin(t/12)) for t in range(0, W + 1, 3)], DETAIL)
        sd.line([(t, v + 3*__import__("math").sin(t/10)) for t in range(0, D + 1, 3)], DETAIL)
    for k in range(10):
        f.circle(12 + k*13, 8 + (k % 3)*3, 1.2, GUIDE)
    roots = [[(60, H), (56, 36), (46, 26), (40, 14)], [(60, H), (64, 32), (76, 22)], [(58, 40), (66, 18), (64, 8)]]
    for r in roots:
        f.line(r, EDGE)
    rod(s, (60, D - 10, H), (60, D - 10, H + 46), 3, BOLD)
    turned(s, [(.01, 0), (16, 6), (22, 18), (20, 30), (12, 40), (.01, 44)], 60, D - 10, H + 40, BOLD)
    for x, y in ((110, 30), (30, 26)):
        s.line([(x, y, H), (x, y, H + 14)], EDGE)
        s.line([(x, y, H + 10), (x + 6, y, H + 16)], EDGE)
        s.line([(x, y, H + 8), (x - 6, y, H + 13)], EDGE)
