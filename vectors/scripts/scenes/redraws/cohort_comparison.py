from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, tray, turned

DESCRIPTION = "Two egg cartons sit side by side as cohorts, one still full and the other half emptied."


def carton(s, x, y, filled, ink):
    def inside(s, floor, w, d, h):
        ox, oy, oz = floor(0, 0)
        for j in range(2):
            for i in range(6):
                cx, cy = ox + 5.5 + i*10.5, oy + 6 + j*12
                s.ellipse(cx, cy, oz + 3, 4.4, 4.4, DETAIL)
                if (i, j) in filled:
                    turned(s, [(.2, 0), (3.6, .8), (4.6, 4), (4.2, 8), (2.6, 11), (.2, 12)], cx, cy, oz, ink)
    tray(s, x, y, 0, 66, 26, 9, 1.5, inside, EDGE)
    for i in range(1, 6):
        s.line([(x + 1.6 + i*10.5, y + 26, 2), (x + 1.6 + i*10.5, y + 26, 8)], DETAIL)
    s.face([(x, y, 9), (x + 66, y, 9), (x + 66, y - 22, 20), (x, y - 22, 20)], EDGE)


def draw(s):
    carton(s, 0, 0, [(i, j) for i in range(6) for j in range(2)], EDGE)
    carton(s, 0, 54, [(i, j) for i in range(3) for j in range(2)] + [(3, 0)], BOLD)
