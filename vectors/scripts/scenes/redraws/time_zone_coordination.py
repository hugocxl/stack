from scenes.redraws._s9 import BOLD, DETAIL, EDGE, clock, front

DESCRIPTION = "A wall bar holds three clocks set to different hours, each with the same meeting marker on its dial."


def draw(s):
    bar = front(s, 0, 0, 0)
    bar.plate([(0, 0), (156, 0), (156, 52), (0, 52)], 6)
    bar.line([(0, 8), (156, 8)], DETAIL)
    for i, (x, hour) in enumerate(((26, 9), (78, 14), (130, 19))):
        face = clock(bar, x, 30, 18, 5, hour=hour, minute=0, hands=BOLD if i == 1 else EDGE)
        face.circle(0, 0, 1.4, DETAIL)
        mark = bar.at(0, 0, 5)
        mark.key(x - 2, 30 + 12.5, 4, 3, 1.5, 1, BOLD)
        bar.rect(x - 9, 1.5, 18, 4, 1.5, DETAIL)
