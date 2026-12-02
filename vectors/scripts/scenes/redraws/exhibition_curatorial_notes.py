from scenes.redraws._s3 import BOLD, DETAIL, EDGE, panel, post, rrect, seg, tilt, turned

DESCRIPTION = "A vase stands on a display plinth behind a slanted curator's label stand printed with ruled notes."


def draw(s):
    s.box(0, 0, 0, 40, 40, 50, 1.5)
    s.box(-2, -2, 50, 44, 44, 3, 1)
    turned(s, [(.1, 0), (7, 0), (8, 3), (13, 14), (13, 22), (7, 31), (6, 36), (9, 40)], 20, 20, 53)
    s.line([(20 + 13*a, 20 + 13*b, 66) for a, b in [(0.70, -.71), (.95, .3), (.3, .95), (-.71, .7)]], DETAIL)
    # The label stand: a post and a plate leaning back about one horizontal axis.
    post(s, 22, 62, 0, 30, 1.8)
    s.box(12, 56, 0, 20, 12, 2, 1)
    at = tilt(4, 70, 28, 35)
    panel(s, at, 36, 22, 1.6, 1.5, back=(0, -1, -1))
    rrect(s, at, 3, 3, 30, 16, 1, DETAIL)
    for k, v in enumerate((15, 12, 9, 6)):
        seg(s, at, (6, v), (6 + (24 if k != 1 else 18), v), BOLD if k == 1 else DETAIL)
