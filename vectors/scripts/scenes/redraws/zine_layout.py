from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion

DESCRIPTION = "An open saddle-stitched zine shows two staples on its fold, a bold masthead and an image-and-text grid across its two pages."


def draw(s):
    (left, right), _ = accordion(s, 0, 0, 0, 2, 70, 92, 8)
    left.rect(8, 70, 54, 12, 1.5, BOLD)
    left.rect(8, 30, 54, 34, 1.5, EDGE)
    left.line([(8, 30), (26, 50), (36, 40), (48, 56), (62, 38)], DETAIL)
    left.circle(18, 56, 3, DETAIL)
    left.rules(8, 22, [54, 40], 6)
    right.rules(8, 82, [24, 20, 24, 18, 22, 16, 24], 6, DETAIL)
    right.rect(36, 44, 26, 38, 1.5, EDGE)
    right.rect(8, 8, 54, 26, 1.5, DETAIL)
    right.line([(8, 8), (24, 24), (34, 16), (46, 30), (62, 14)], DETAIL)
    for v in (22, 70):
        right.line([(0, v - 6), (0, v + 6)], BOLD)
        left.line([(70, v - 6), (70, v + 6)], DETAIL)
