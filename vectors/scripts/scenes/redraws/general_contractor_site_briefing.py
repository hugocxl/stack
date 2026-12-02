from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, drum_x, fz, oval, seg, turned

DESCRIPTION = "A hard hat sits on a plan table beside a spread blueprint and two rolled drawings."


def draw(s):
    W, D = 140, 90
    for x, y in ((4, 4), (W - 8, 4), (4, D - 8), (W - 8, D - 8)):
        s.box(x, y, 0, 4, 4, 50, .5)
    s.box(0, 0, 50, W, D, 4, 1.5)
    top = fz(0, 0, 54)
    sheet = fz(12, 10, 54.2)
    s.face([sheet(u, v) for u, v in [(0, 0), (78, 0), (78, 62), (0, 62)]], EDGE)
    s.line([sheet(u, v) for u, v in [(8, 8), (50, 8), (50, 30), (70, 30), (70, 54), (8, 54), (8, 8)]], DETAIL)
    for u in (30,):
        seg(s, sheet, (u, 8), (u, 54))
    seg(s, sheet, (8, 30), (50, 30))
    s.line([sheet(u, v) for u, v in [(8, 40), (20, 40)]], BOLD)
    s.line([sheet(u, v) for u, v in [(60, 8), (60, 18)]], GUIDE)
    drum_x(s, 96, 136, 14, 59, 5)
    drum_x(s, 92, 134, 28, 59, 5)
    # The hard hat: a dome with a brim and a ridge.
    s.disk(110, 62, 54, 20, 20, 1.6)
    turned(s, [(15, 0), (15, 4), (13, 12), (8, 17), (.1, 18.5)], 110, 62, 55.6, ink=BOLD)
