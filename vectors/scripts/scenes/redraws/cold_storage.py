from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rbox, rr, seg, side, slots, tray

DESCRIPTION = "A chest freezer's lid is propped open over wire baskets holding sealed archive boxes."


def baskets(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    for k, bx in enumerate((4, 46)):
        def boxes(s, f, ww, dd, hh, k=k):
            ox, oy, oz = f(0, 0)
            for i in range(2):
                blk(s, ox + 2 + i*17, oy + 3, oz, 15, dd - 6, hh + 6, 1, BOLD if (k, i) == (1, 0) else EDGE)
        tray(s, x + bx, y + 4, z + h - 22, 38, d - 8, 14, .8, boxes)


def draw(s):
    rbox(s, (0, 0, 46), (90, 0, 0), (0, -3, 0), (0, -12, 48), EDGE)
    tray(s, 0, 0, 4, 90, 52, 42, 2.5, baskets)
    fr = front(0, 52, 4)
    rr(s, fr, 6, 6, 78, 30, 2, DETAIL)
    circ(s, fr, 76, 32, 2.5, EDGE)
    slots(s, side(90, 48, 4), 6, 6, 18, 4, 3)
    for x in (4, 82):
        blk(s, x, 44, 0, 4, 6, 4, 1)
