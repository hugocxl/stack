from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, drum_x, fz, oval, seg

DESCRIPTION = "A roll of admission tickets on a counter dispenser feeds a perforated strip, the front ticket torn half free."


def draw(s):
    s.box(0, 0, 0, 132, 46, 6, 2)
    s.box(4, 12, 6, 4, 22, 44, 1)
    end = drum_x(s, 9, 39, 23, 36, 22)
    for r in (16, 10):
        circle(s, end, 0, 0, r, DETAIL)
    circle(s, end, 0, 0, 3.5, EDGE)
    s.box(40, 12, 6, 4, 22, 44, 1)
    # The strip leaves the bottom of the roll and runs along +x across the counter.
    top = fz(40, 12, 6.4)
    s.face([top(u, v) for u, v in [(0, 0), (66, 0), (66, 22), (0, 22)]], EDGE)
    for u in (22, 44):
        s.line([top(u, 1), top(u, 21)], GUIDE, dashed=True)
    for u0 in (0, 22, 44):
        seg(s, top, (u0 + 4, 5), (u0 + 17, 5))
        s.line([top(u0 + 11 + a, 13 + b) for a, b in oval(0, 0, 3.6, 3.6, count=24)], DETAIL)
    # The front ticket lifts as it is torn off.
    s.face([(106, 12, 6.4), (127, 12, 14), (127, 34, 14), (106, 34, 6.4)], BOLD)
    s.line([(110, 17, 7.85), (122, 17, 12.2)], BOLD)
