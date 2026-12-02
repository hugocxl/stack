from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line
from scenes.redraws._s7 import card_file

DESCRIPTION = "Study cards stand in a revision box, the front card lifted to show a large question mark."


def draw(s):
    card = card_file(s, cards=6, raised=5, raised_by=22, card_h=44)
    from math import cos, radians, sin
    arc = [(30 + 8*cos(radians(a)), 30 + 7*sin(radians(a))) for a in range(160, -91, -15)]
    line(s, card, arc + [(30, 18)], BOLD)
    circle(s, card, 30, 11, 1.2, BOLD)
