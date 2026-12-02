from geometry import oval
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, closed_book

DESCRIPTION = "A closed course book lies on the desk with an embossed graduation cap and a raised round play button on its cover."


def draw(s):
    c = closed_book(s, 0, 0, 0, 96, 120, 18)
    c.loop([(30, 92), (52, 100), (74, 92), (52, 84)], EDGE)
    c.line([(38, 89), (38, 82), (52, 78), (66, 82), (66, 89)], EDGE)
    c.line([(74, 92), (74, 80)], DETAIL)
    p = c.at(0, 0, 0).raised(oval(52, 46, 18, 18, 0, 360, 40)[:-1], 3, BOLD)
    p.loop([(47, 38), (47, 54), (60, 46)], BOLD)
    c.rules(20, 18, [60, 44], 6)
