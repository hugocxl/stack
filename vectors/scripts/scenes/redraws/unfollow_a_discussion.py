from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, bubble, front, rod, turned

DESCRIPTION = "On a corkboard, a thread of pinned notes is joined by string, and the last note's pushpin has been pulled out and lies beside it with a slash badge."


def draw(s):
    b = front(s, 0, 0, 0)
    b.plate([(0, 0), (150, 0), (150, 100), (0, 100)], 6)
    b.rect(5, 5, 140, 90, 1, DETAIL)
    notes = ((14, 54), (60, 34), (104, 54))
    pins = []
    for i, (x, v) in enumerate(notes):
        n = b.at(0, 0, 0).raised([(q[0] + x, q[1] + v) for q in bubble(34, 26, 4, .25)], 1, BOLD if i == 2 else EDGE)
        n.rules(x + 6, v + 18, [22, 16], 5)
        pins.append((x + 17, v + 22))
    b.line([pins[0], pins[1], pins[2]], DETAIL)
    for x, v in pins[:2]:
        turned(s, [(3, 0), (3, 2), (1.6, 3), (1.6, 6), (3.4, 7), (3.4, 9), (.01, 9)], x, 1, v)
    turned(s, [(3, 0), (3, 2), (1.6, 3), (1.6, 6), (3.4, 7), (3.4, 9), (.01, 9)], 128, 30, 0)
    rod(s, (128, 30, 0), (128, 30, -1), .6) if False else None
    badge(s, "slash", 150, 10, 90, 11)
