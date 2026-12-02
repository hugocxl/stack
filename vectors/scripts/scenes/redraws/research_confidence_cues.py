from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rrect
from scenes.redraws._s7 import card_file

DESCRIPTION = "A source card lifted from an index-card file carries a five-segment confidence scale with a marker over its fourth cell."


def draw(s):
    card = card_file(s, cards=7, raised=0, raised_by=30)
    line(s, card, [(6, 36), (30, 36)], EDGE)
    line(s, card, [(6, 31), (22, 31)], DETAIL)
    for k in range(5):
        rrect(s, card, 6 + k*10.4, 16, 9, 7, 1, BOLD if k < 4 else DETAIL)
    u = 6 + 3*10.4 + 4.5
    line(s, card, [(u - 3, 28), (u, 24.5), (u + 3, 28), (u - 3, 28)], BOLD)
