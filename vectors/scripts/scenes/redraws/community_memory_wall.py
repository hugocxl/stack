from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, frame, front, seg, slab

DESCRIPTION = "A gallery wall hangs five framed photographs of different sizes above a ledge, one frame in bold."


def photo(s, at, w, h):
    seg(s, at, [(0, h*.3), (w*.3, h*.65), (w*.5, h*.45), (w*.75, h*.8), (w, h*.5)], DETAIL)
    circ(s, at, w*.78, h*.82, min(w, h)*.09, DETAIL)


def draw(s):
    slab(s, front(0, 0, 0), [(0, 0), (140, 0), (140, 100), (0, 100)], 4)
    for u, v, w, h, ink in ((10, 46, 34, 44, EDGE), (52, 58, 40, 32, BOLD), (100, 50, 30, 40, EDGE),
                            (52, 18, 26, 32, EDGE), (86, 16, 40, 28, EDGE)):
        inner = frame(s, front(u, 3.5, v), w, h, 2.5, ink, 3)
        photo(s, inner, w - 6, h - 6)
    blk(s, 6, 0, 8, 40, 10, 3, .8)
    slab(s, front(14, 6, 11), [(0, 0), (16, 0), (16, 22), (0, 22)], 1.5)
    seg(s, front(14, 6, 11), [(3, 6), (13, 6)], DETAIL)
