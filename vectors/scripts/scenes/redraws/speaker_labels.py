from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, desk_mic, front

DESCRIPTION = "A broadcast microphone on a desk stand carries two ruled speaker name flags clipped to its stem, one on each side."


def draw(s):
    for x, d, ink in ((-50, 1, EDGE), (8, -1, BOLD)):
        f = front(s, x, 2, 40 + (10 if d > 0 else 0))
        f.plate([(0, 0), (42, 0), (42, 18), (0, 18)], 2, ink)
        f.circle(8, 9, 3.4, ink)
        f.rules(15, 12, [22, 14], 5)
    desk_mic(s, 0, 0, 0, 70)
