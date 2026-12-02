from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s7 import ridge

DESCRIPTION = "Two scenario plates rise from the same starting height on a shared base, the bold one ending far higher than the plate in front."


def draw(s):
    s.box(-6, -6, 0, 132, 56, 5, 4)
    s.box(-2, 6, 5, 6, 34, 16, 1.5, DETAIL)
    ridge(s, 16, lambda u: 14 + (u/118)**1.6*62, 4, 120, 4, EDGE, BOLD, base=5)
    ridge(s, 40, lambda u: 14 + (u/118)*22 - 4*(u/118)**2, 4, 120, 4, EDGE, EDGE, base=5)
