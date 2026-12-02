from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, clipboard, pencil, rr, seg

DESCRIPTION = "A proposal on a clipboard has one new line inserted at a caret between its existing lines, with a plus badge."


def draw(s):
    sheet = clipboard(s, 0, 0)
    seg(s, sheet, [(6, 8), (34, 8)], EDGE)
    for k, w in enumerate((40, 36, 42)):
        seg(s, sheet, [(6, 18 + k*7), (6 + w, 18 + k*7)])
    rr(s, sheet, 4, 38, 44, 10, 2, BOLD)
    seg(s, sheet, [(8, 43), (38, 43)], BOLD)
    seg(s, sheet, [(12, 51), (15, 47), (18, 51)], BOLD)
    for k, w in enumerate((44, 30, 38, 24)):
        seg(s, sheet, [(6, 55 + k*6), (6 + w, 55 + k*6)])
    pencil(s, (70, 30, 2.2), (82, 92, 2.2))
    badge(s, "plus", 58, 86, 14, 10)
