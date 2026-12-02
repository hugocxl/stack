from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import front, line, rows
from scenes.redraws._s7 import card_file

DESCRIPTION = "A duplicate request card hovers dashed above an index file, a bold arrow merging it down into its matching raised card."


def draw(s):
    card = card_file(s, cards=6, raised=0, raised_by=18)
    rows(s, card, 6, 32, (30, 22), 6, EDGE)
    ghost = front(5, 8, 100)
    line(s, ghost, [(0, 0), (60, 0), (60, 30), (0, 30), (0, 0)], GUIDE, dashed=True)
    rows(s, ghost, 6, 22, (30, 22), 6, GUIDE)
    s.line([(35, 8, 96), (35, 8, 70)], BOLD)
    s.line([(30, 8, 75), (35, 8, 70), (40, 8, 75)], BOLD)
