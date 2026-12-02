from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, rbox, top, tray

DESCRIPTION = "A cash tray splits the budget into four compartments of coins and notes, one cost center's share in bold."


def draw(s):
    def inside(s, floor, w, d, h):
        x, y, z = floor(0, 0)
        cw = w/4
        for k in range(1, 4):
            s.face([(x + k*cw, y, z), (x + k*cw, y + d, z), (x + k*cw, y + d, z + h), (x + k*cw, y, z + h)], EDGE)
        for k, n in enumerate((3, 5, 2, 4)):
            ink = BOLD if k == 1 else EDGE
            for i in range(n):
                cyl(s, x + k*cw + cw/2, y + d - 12, z + i*2.4, cw*.34, 2.4, ink)
            for i in range(2):
                s.box(x + k*cw + 3, y + 4 + i*1.6, z + i*1.4, cw - 6, 16, 1.2, .5, ink)
    tray(s, 0, 0, 0, 104, 52, 14, 2, inside)
