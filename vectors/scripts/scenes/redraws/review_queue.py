from geometry import BOLD, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import card_file

DESCRIPTION = "Review cards stand in a file box, the incoming card raised at the back of the line with a plus badge."


def draw(s):
    card = card_file(s, cards=6, raised=0, raised_by=20)
    rows(s, card, 6, 32, (30, 22, 26), 6, EDGE)
    p = card.at(60, 40, 2)
    badge(s, "plus", p[0], p[1], p[2] + 4, 12)
