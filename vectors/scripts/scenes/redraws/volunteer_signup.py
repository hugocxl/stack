from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, top

DESCRIPTION = "A volunteer sign-up card drops into the slot of a sign-up box on a table, with a plus badge beside it."


def draw(s):
    s.box(0, 0, 0, 90, 70, 70, 2)
    t = top(s, 0, 70, 70)
    t.rect(20, 32, 50, 6, 2, EDGE)
    face = front(s, 0, 70, 0)
    heart = [(0, -6), (-8, 2), (-8, 5), (-5, 8), (-2, 7), (0, 5), (2, 7), (5, 8), (8, 5), (8, 2), (0, -6)]
    face.line([(45 + x, 40 + y) for x, y in heart], EDGE)
    face.rules(20, 20, [50, 40], 6)
    card = Frame(s, (24, 35, 66), (1, 0, 0), (0, 0, 1))
    card.plate([(0, 0), (42, 0), (42, 34), (0, 34)], 1, BOLD)
    card.rect(4, 22, 10, 8, 1, DETAIL)
    card.rules(18, 28, [18, 14], 5)
    card.line([(4, 10), (38, 10)], DETAIL)
    badge(s, "plus", 92, 40, 94, 12)
