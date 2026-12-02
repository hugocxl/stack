from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod, side, turned

DESCRIPTION = "A commissioning switch box has its big lever thrown up and locked, beside a lit indicator lamp marked with a check."


def draw(s):
    W, D, H = 90, 50, 110
    s.box(0, 0, 0, W, D, H, 4)
    f = front(s, 0, D, 0)
    f.rect(6, 6, W - 12, H - 12, 3, DETAIL)
    f.rect(16, 14, 22, 70, 3, EDGE)
    f.rect(23, 20, 8, 58, 2, DETAIL)
    rod(s, (27, D, 70), (27, D + 14, 70), 5)
    rod(s, (27, D + 10, 70), (27, D + 10, 104), 3, BOLD)
    turned(s, [(.01, 0), (6, 2), (7, 8), (6, 14), (.01, 16)], 27, D + 10, 102, BOLD)
    lamp = f.at(0, 0, 0)
    from geometry import oval
    l = lamp.raised(oval(64, 80, 11, 11, 0, 360, 40)[:-1], 5)
    l.circle(64, 80, 8, DETAIL)
    l.glyph("check", 64, 80, 5, BOLD)
    f.rules(52, 50, [28, 22, 26], 7)
    f.line([(27, 18), (27, 18)], DETAIL)
