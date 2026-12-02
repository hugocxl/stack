from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rr, seg, slab, tray

DESCRIPTION = "A library card-catalog cabinet has one drawer pulled out to show its tabbed index cards."


def pull(s, at, u, v, ink=EDGE):
    rr(s, at, u - 6, v + 2, 12, 5, .8, DETAIL)
    seg(s, at, [(u - 4, v - 2), (u - 3, v - 4), (u + 3, v - 4), (u + 4, v - 2)], ink)


def draw(s):
    cols, rows, cw, rh, d = 3, 4, 28, 18, 46
    W, H = cols*cw + 4, rows*rh + 4
    for x, y in ((3, d - 4), (W - 6, d - 4)):
        blk(s, x, y, 0, 3, 3, 10, .5)
    blk(s, 0, 0, 10, W, d, H, 1.5)
    s.box(-1.5, -1.5, 10 + H, W + 3, d + 3, 3, 1.5)
    fr = front(0, d, 10)
    open_ = (1, 2)
    for i in range(cols):
        for j in range(rows):
            u, v = 2 + i*cw + 1, 2 + j*rh + 1
            if (i, j) == open_:
                s.face([fr(u, v), fr(u + cw - 2, v), fr(u + cw - 2, v + rh - 2), fr(u, v + rh - 2)], DETAIL)
                continue
            rr(s, fr, u, v, cw - 2, rh - 2, 1.2, EDGE)
            pull(s, fr, u + (cw - 2)/2, v + 8)
    u, v = 2 + open_[0]*cw + 1, 2 + open_[1]*rh + 1

    def cards(s, floor, w, dd, h):
        x, y, z = floor(0, 0)
        for k in range(6):
            yy = y + 4 + k*5
            tab = 3 + (k % 3)*6
            pts = [(0, 0), (w, 0), (w, h + 2), (tab + 7, h + 2), (tab + 6, h + 5), (tab, h + 5), (tab - 1, h + 2), (0, h + 2)]
            slab(s, front(x + .5, yy, z), [(a*(w - 1)/w, b) for a, b in pts], .6, BOLD if k == 5 else EDGE)
    tray(s, u, d, 10 + v, cw - 2, 34, rh - 4, 1.2, cards, BOLD)
    at = front(u, d + 34, 10 + v)
    pull(s, at, (cw - 2)/2, 7, BOLD)
