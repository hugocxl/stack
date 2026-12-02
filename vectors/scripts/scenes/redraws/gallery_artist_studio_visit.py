from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, fz, oval, rrect, seg, tilt, turned
from scenes.redraws._sf import plate

DESCRIPTION = "A studio easel holds a framed canvas mid-painting beside a drawer taboret topped with a palette and a jar of brushes."


def draw(s):
    # Easel: a rear leg, two front legs, a cross bar, a tray and a top clamp.
    s.tube([(34, -36, 0), (34, 0, 122)], 1.8)
    for x in (4, 64):
        s.tube([(x, 28, 0), (x + (34 - x)*.3, 4, 128)], 1.8)
    s.box(-2, 20, 30, 72, 10, 4, 1)
    s.box(-2, 28, 30, 72, 3, 7, .6)
    canvas = tilt(2, 24, 34, 80)
    plate(s, canvas, [(0, 0), (64, 0), (64, 74), (0, 74)], 4, (0, -1, 0))
    rrect(s, canvas, 4, 4, 56, 66, .8, DETAIL)
    s.line([canvas(6, 24), canvas(20, 36), canvas(30, 28), canvas(44, 46), canvas(58, 38)], EDGE)
    s.line([canvas(a + 46, b + 58) for a, b in oval(0, 0, 6, 6, count=30)], DETAIL)
    for v in (12, 16):
        seg(s, canvas, (8, v), (30, v))
    s.line([canvas(30, 28), canvas(30, 6)], BOLD)
    s.box(28, 10, 106, 12, 12, 8, 1.5)
    # Taboret: three drawers with a palette and brush jar on top.
    x0, y0 = 82, 10
    s.box(x0, y0, 0, 44, 36, 52, 1.5)
    f = fy(x0, y0 + 36, 0)
    for k in range(3):
        rrect(s, f, 3, 3 + k*16, 38, 14, 1, DETAIL)
        rrect(s, f, 16, 11 + k*16, 12, 3, .8, EDGE)
    s.solid([(x0 + 4, y0 + 6), (x0 + 30, y0 + 6), (x0 + 30, y0 + 32), (x0 + 4, y0 + 32)], 52, 1.6, crease=False)
    for dx, dy in ((8, 10), (14, 10), (20, 12), (24, 20), (10, 24)):
        s.line([(x0 + dx + a, y0 + dy + b, 53.6) for a, b in oval(0, 0, 2, 2, count=16)], DETAIL)
    turned(s, [(5, 0), (5, 14), (5.6, 15)], x0 + 37, y0 + 18, 52)
    for dx, dy, h in ((-2, 0, 32), (2, 2, 28), (0, -2, 36)):
        s.line([(x0 + 37 + dx, y0 + 18 + dy, 67), (x0 + 37 + dx*2, y0 + 18 + dy, 52 + h)], EDGE)
