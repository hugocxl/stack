from scenes.redraws._s0 import BOLD, DETAIL, EDGE, clipboard, draw_on, loop, pen, rounded

DESCRIPTION = "A clipboard form shows a bold label directly above each of two input fields, a pen resting beside it."


def draw(s):
    sheet = clipboard(s, rows=0)
    for v in (58, 30):
        draw_on(s, sheet, [(13, v + 14), (36, v + 14)], BOLD)
        draw_on(s, sheet, loop(rounded(13, v, 52, 10, 2)), EDGE)
        draw_on(s, sheet, [(17, v + 5), (30, v + 5)], DETAIL)
    draw_on(s, sheet, [(13, 18), (60, 18)], DETAIL)
    pen(s, (20, 22, 2.2), (72, 30, 2.2))
