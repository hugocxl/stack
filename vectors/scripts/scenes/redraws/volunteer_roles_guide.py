from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion, bubble

DESCRIPTION = "An open volunteer field guide lists three roles, each beside a ticket, speech-bubble or wheelchair pictogram."


def draw(s):
    s.box(-4, -4, 0, 140, 104, 3, 3)
    (left, right), _ = accordion(s, 0, 0, 3, 2, 66, 96, 5)
    left.rect(8, 76, 50, 10, 1.5, EDGE)
    left.rules(8, 62, [50, 42, 50, 30, 46, 40], 7, GUIDE)
    for i, v in enumerate((76, 50, 24)):
        if i == 0:
            right.loop([(6, v - 5), (20, v - 5), (20, v - 1), (18, v), (20, v + 1), (20, v + 5), (6, v + 5), (6, v + 1), (8, v), (6, v - 1)], EDGE)
        elif i == 1:
            right.loop([(x + 6, y + v - 4) for x, y in bubble(14, 9, 3, .3)], BOLD)
        else:
            right.circle(13, v - 2, 4.5, EDGE)
            right.line([(11, v + 6), (11, v + 1), (17, v + 1)], EDGE)
            right.circle(11, v + 8, 1.2, EDGE)
        right.rules(26, v + 3, [32, 24], 5, BOLD if i == 1 else DETAIL)
