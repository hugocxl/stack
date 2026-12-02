from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, fz, oval, rrect, seg, tilt

DESCRIPTION = "A studio easel holds a half-painted canvas beside a paint box holding a row of tubes."


def draw(s):
    # Easel: two front legs leaning back and a rear leg.
    for x in (8, 72):
        s.tube([(x, 30, 0), (x + (40 - x)*.25, 8, 120)], 1.8)
    s.tube([(40, -30, 0), (40, 4, 110)], 1.8)
    s.box(0, 22, 36, 80, 8, 4, 1)
    canvas = tilt(6, 26, 40, 80)
    from scenes.redraws._sf import plate
    plate(s, canvas, [(0, 0), (68, 0), (68, 56), (0, 56)], 3, (0, -1, 0))
    rrect(s, canvas, 4, 4, 60, 48, .8, DETAIL)
    s.line([canvas(8, 10), canvas(24, 30), canvas(34, 22), canvas(46, 36)], BOLD)
    s.line([canvas(a + 50, b + 42) for a, b in oval(0, 0, 5, 5, count=30)], DETAIL)
    s.box(36, 12, 96, 8, 10, 8, 1)
    # The paint box on the floor in front.
    s.box(70, 36, 0, 50, 30, 10, 1.5)
    top = fz(70, 36, 10)
    for k in range(5):
        s.box(74 + k*9, 40, 10, 6, 18, 3, 2.5)
