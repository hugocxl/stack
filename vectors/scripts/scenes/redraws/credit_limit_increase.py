from scenes.redraws._s1 import BOLD, DETAIL, EDGE, arrow, blk, card_flat, rod_y

DESCRIPTION = "A payment card rides a scissor lift raised to a higher platform, lifting its credit limit."


def draw(s):
    blk(s, 0, 0, 0, 70, 46, 6, 2)
    for y in (4, 42):
        s.line([(6, y, 6), (64, y, 52)], EDGE)
        s.line([(6, y, 52), (64, y, 6)], EDGE)
    rod_y(s, 2, 44, 35, 29, 1.6)
    blk(s, 0, 0, 52, 70, 46, 4, 2)
    card_flat(s, 8, 6, 56, 54, 34, BOLD)
    arrow(s, [(88, -8, 6), (88, -8, 52)], EDGE, 7)
