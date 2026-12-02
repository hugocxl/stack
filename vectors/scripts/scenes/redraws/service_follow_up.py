from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, bubble, smartphone

DESCRIPTION = "A smartphone in a desk stand shows a support message thread, the latest message bold, with a reply badge at its corner."


def draw(s):
    g = smartphone(s, 0, 0, 0, 54, 102)
    g.rect(4, 84, 40, 6, 2, GUIDE)
    for i, (x, w, ink) in enumerate(((4, 30, DETAIL), (14, 32, DETAIL), (4, 36, BOLD))):
        v = 62 - i*22
        g.loop([(x + a, v + b) for a, b in bubble(w, 14, 4, .2 if x == 4 else .8)], ink)
        g.rules(x + 4, v + 9, [w - 10, w - 16], 4, DETAIL if ink == BOLD else GUIDE)
    badge(s, "back", 64, 2, 96, 12)
