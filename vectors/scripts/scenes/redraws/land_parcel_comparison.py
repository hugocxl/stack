from scenes.redraws._s4 import *

DESCRIPTION = "A survey model shows two fenced land parcels of visibly different widths with dimension ticks along their front."


def draw(s):
    s.box(0, 0, 0, 200, 110, 8, 3)
    for x0, w, ink in ((10, 70, EDGE), (90, 100, BOLD)):
        s.box(x0, 14, 8, w, 80, 4, 1, ink)
        top = G(x0, 94, 12)
        for k in range(1, int(w/12)):
            path(s, top, [(k*12, 6), (k*12 - 6, 74)], GUIDE)
        for px, py in ((x0 + 2, 16), (x0 + w - 4, 16), (x0 + 2, 90), (x0 + w - 4, 90)):
            s.box(px, py, 12, 2.4, 2.4, 12, .5)
        s.line([(x0 + 3, 91, 20), (x0 + w - 3, 91, 20), (x0 + w - 3, 17, 20)], DETAIL)
        f = F(0, 110, 0)
        path(s, G(0, 110, 8), [(x0, 4), (x0 + w, 4)], ink)
        for u in (x0, x0 + w):
            path(s, G(0, 110, 8), [(u, 1), (u, 8)], ink)
    s.box(150, 40, 12, 22, 18, 14, 1)
    s.solid([(150, 40), (172, 40), (172, 58), (150, 58)], 26, 0.1, ink=EDGE) if False else None
