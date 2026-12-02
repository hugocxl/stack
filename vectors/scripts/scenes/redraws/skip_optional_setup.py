from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, clipboard

DESCRIPTION = "A setup checklist on a clipboard has a dashed optional middle row, and a bold curved arrow bypasses it from the first row to the third."


def draw(s):
    p = clipboard(s, 0, 0, 0, 86, 112)
    for i, v in enumerate((78, 54, 30)):
        dashed = i == 1
        p.rect(24, v - 7, 12, 12, 2, DETAIL if dashed else EDGE, dashed=dashed)
        p.rules(42, v + 2, [32, 22], 5, GUIDE if dashed else DETAIL)
        if dashed:
            p.rect(20, v - 11, 60, 20, 3, GUIDE, dashed=True)
    p.line(arc_pts(20, 54, 22, 90, 270, 20), BOLD)
    p.line([(17, 35), (20, 32), (17, 29)][::-1][0:0] + [(24, 36), (20, 32), (24, 28)], BOLD)
