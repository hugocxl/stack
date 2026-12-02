from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, arc, clipboard, draw_on, loop, pen, rounded

DESCRIPTION = "A terms sheet on a leaning clipboard is signed on its last line beside a ticked box, a pen resting below and a check badge at the signature."


def draw(s):
    sheet = clipboard(s, rows=7)
    draw_on(s, sheet, loop(rounded(13, 13, 8, 8, 1.5)), BOLD)
    draw_on(s, sheet, [(14.5, 17), (16.5, 15), (20, 19.5)], BOLD)
    draw_on(s, sheet, [(26, 14), (62, 14)], DETAIL)
    draw_on(s, sheet, [(28, 16), *[(30 + k*3, 18 + (3 if k % 2 else -1)) for k in range(9)], (58, 17)], BOLD)
    pen(s, (20, 22, 2.2), (72, 30, 2.2))
    badge(s, "check", 70, 8, 22, 9)
