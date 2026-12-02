from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, turned

DESCRIPTION = "An open daypack shows a capped bottle and a rolled jacket standing out of its mouth above the front pocket."


def draw(s):
    W, D, H = 84, 46, 70
    s.box(0, 0, 0, W, D, H, 8)
    s.line([(x, y, H) for x, y in rounded(4, 4, W - 8, D - 8, 6)] + [(rounded(4, 4, W - 8, D - 8, 6)[0][0], rounded(4, 4, W - 8, D - 8, 6)[0][1], H)], DETAIL)
    turned(s, [(9, 0), (9, 26), (6, 32), (4, 34), (4, 40), (.01, 40)], 24, 18, H)
    s.ellipse(24, 18, H + 26, 9, 9, DETAIL, -45, 135)
    rod(s, (40, 26, H + 8), (76, 26, H + 8), 9, BOLD)
    s.line([(50, 26 + 9, H + 8), (50, 26, H + 17)], DETAIL)
    s.line([(64, 26 + 9, H + 8), (64, 26, H + 17)], DETAIL)
    face = front(s, 0, D, 0)
    face.line([(0, H - 8), (W, H - 8)], DETAIL)
    pocket = face.at(0, 0, 0)
    pocket.raised(rounded(10, 6, 64, 36, 6), 6)
    zipf = face.at(0, 0, 6)
    zipf.line([(14, 34), (70, 34)], DETAIL)
    zipf.rect(58, 26, 5, 8, 1.5, EDGE)
