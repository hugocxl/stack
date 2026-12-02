from scenes.redraws._sf import padlock
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front, rod

DESCRIPTION = "A toolbox with a carry handle is held shut by a padlock through the hasp on its lid seam."


def draw(s):
    W, D, H = 130, 56, 58
    s.box(0, 0, 0, W, D, H, 3)
    s.box(-2, -2, H, W + 4, D + 4, 12, 3)
    rod(s, (30, D/2, H + 12), (30, D/2, H + 28), 3)
    rod(s, (100, D/2, H + 12), (100, D/2, H + 28), 3)
    rod(s, (28, D/2, H + 28), (102, D/2, H + 28), 4)
    face = front(s, 0, D, 0)
    face.line([(0, H), (W, H)], DETAIL)
    for x in (8, W - 18):
        face.rect(x, H - 10, 10, 14, 1, DETAIL)
    face.rect(W/2 - 8, H - 4, 16, 10, 1.5, EDGE)
    padlock(s, W/2 - 13, D + 8, H - 34, 26, 22, 7)
