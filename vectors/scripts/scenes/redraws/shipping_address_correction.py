from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, barcode, front, rod

DESCRIPTION = "A taped parcel carries a shipping label on its front, and a pencil points at the bold address block being corrected."


def draw(s):
    s.box(0, 0, 0, 120, 80, 70, 1.5)
    s.line([(60, 0, 70), (60, 80, 70)], DETAIL)
    f = front(s, 0, 80, 0)
    f.line([(60, 70), (60, 58)], DETAIL)
    lab = f.at(0, 0, 0).raised([(14, 8), (78, 8), (78, 54), (14, 54)], .6)
    lab.rules(18, 48, [20, 16], 4, DETAIL)
    lab.rect(18, 22, 40, 16, 1.5, BOLD)
    lab.rules(22, 34, [30, 24, 28], 4, EDGE)
    barcode(lab, 18, 11, 54, 7)
    rod(s, (64, 100, 30), (120, 100, 50), 2.6)
    s.line([(64, 100, 30), (58, 82, 28)], BOLD)
