from geometry import DETAIL, EDGE, rounded
from scenes.redraws._s4 import *
from scenes.redraws._s4 import EDGE as _EDGE
from scenes.redraws._w4 import paper

DESCRIPTION = "Two capped specimen vials lie in the foam slots of a receiving tray beside a sealed test report."


def vial_mark(face, u, v, size, ink=EDGE):
    face.frame(u + size*.23, v + size*.22, size*.54, size*.90, size*.19, ink)
    face.frame(u + size*.17, v, size*.66, size*.22, size*.07, ink)
    face.line([(u + size*.25, v + size*.69), (u + size*.75, v + size*.69)], ink)
    face.line([(u + size*.28, v + size*.49), (u + size*.41, v + size*.49)], DETAIL)


def lab_report(s):
    page = paper(s, 97, pitch=.81, run=.51, angle=-12, depth=8)
    page.slab(rounded(0, 0, 84, 97, 3), 8)
    page.frame(8, 5, 71, 86, 2)
    page.line([(6, 0), (6, 97)], EDGE)
    vial_mark(page, 16, 11, 21, EDGE)
    page.rows(44, 17, (27, 18), step=8, ink=EDGE)
    return page


def _lying_vial(s, x, y, z, L=64, r=6, ink=EDGE):
    s.tube([(x, y, z + r), (x + L, y, z + r)], r, ink)
    s.box(x + L - 2, y - r - 1, z - 1, 14, 2*r + 2, 2*r + 2, 3, ink)
    s.line([(x + 10, y + r, z + r), (x + 40, y + r, z + r)], DETAIL)


def draw(s):
    s.box(0, 0, 0, 200, 110, 8, 5)
    g = G(0, 110, 8)
    for v in (24, 60):
        rect(s, g, 10, v, 90, 18, 4, DETAIL)
    _lying_vial(s, 14, 110 - 33, 3, 70, 6.5)
    _lying_vial(s, 14, 110 - 69, 3, 70, 6.5, BOLD)
    sh = sheet(s, 112, 8, 8, 80, 96, fold=0, depth=2)
    lines(s, sh, 8, 84, [34], 6, EDGE)
    for k in range(5):
        path(s, sh, [(8, 70 - k*9), (40, 70 - k*9)], DETAIL)
        path(s, sh, [(50, 70 - k*9), (70, 70 - k*9)], DETAIL)
    s.disk(152, 104 - 18, 10, 10, 10, 2, EDGE)
    mark(s, G(152, 104 - 18, 12), "check", 0, 0, 5, EDGE)
