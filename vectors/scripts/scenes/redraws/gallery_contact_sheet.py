from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, fz, oval, rrect, seg, turned

DESCRIPTION = "A lightbox on the desk carries strips of film frames, with a loupe standing over one frame."


def draw(s):
    W, D = 130, 86
    s.box(0, 0, 0, W, D, 10, 3)
    top = fz(0, 0, 10)
    rrect(s, top, 6, 6, W - 12, D - 12, 2, DETAIL)
    f = fy(0, D, 0)
    seg(s, f, (8, 5), (40, 5))
    for j in range(3):
        y = 12 + j*24
        strip = fz(12, y, 10.2)
        s.face([strip(u, v) for u, v in [(0, 0), (104, 0), (104, 18), (0, 18)]], EDGE)
        for k in range(26):
            seg(s, strip, (2 + k*4, 1), (3.4 + k*4, 1))
            seg(s, strip, (2 + k*4, 17), (3.4 + k*4, 17))
        for i in range(5):
            rrect(s, strip, 3 + i*20, 3.5, 17, 11, 1, DETAIL)
            s.line([strip(5 + i*20, 5), strip(11 + i*20, 11), strip(14 + i*20, 8), strip(18 + i*20, 12)], DETAIL)
    rrect(s, fz(12, 36, 10.4), 43, 3.5, 17, 11, 1, BOLD)
    turned(s, [(9, 0), (9, 2), (7, 16), (7.5, 20), (8, 22)], 63.5, 45, 10.2, ink=BOLD)
