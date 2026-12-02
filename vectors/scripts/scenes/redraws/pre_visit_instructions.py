from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, sheet, tube

DESCRIPTION = "A doctor's bag with a clasp and a cross stands beside a folded pre-visit leaflet, its first step in bold."


def draw(s):
    f = sheet(s, 0, 40, 0, 50, 70, .8)
    f.rows(6, 60, (30, 24), 6)
    for j in range(4):
        f.oval(9, 40 - j*10, 2.4, 2.4, BOLD if j == 0 else DETAIL)
        f.line([(15, 40 - j*10), (42, 40 - j*10)], BOLD if j == 0 else DETAIL)
    block(s, 50, 0, 0, 86, 44, 48, 6)
    tube(s, [(80, 22, 48), (80, 22, 60), (106, 22, 60), (106, 22, 48)], 2.4, EDGE)
    s.line([(50, 0, 40), (50, 44, 40), (136, 44, 40)], DETAIL)
    fr = front(s, 50, 44, 0)
    fr.box(38, 36, 10, 7, 1.5, EDGE)
    for a, b, c, d in ((40, 15, 6, 16), (35, 20, 16, 6)):
        fr.box(a, b, c, d, .6, BOLD)
