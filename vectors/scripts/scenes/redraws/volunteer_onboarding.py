from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A volunteer onboarding clipboard carries a heart-marked name badge clipped at its header above three checked rows."


def draw(s):
    paper = clipboard(s, 0, 0, 0, 86, 112)
    name = paper.raised([(18, 64), (68, 64), (68, 88), (18, 88)], 1.4, BOLD)
    heart = [(0, -4), (-5, 1), (-5, 3.5), (-3, 5), (-1, 4.5), (0, 3), (1, 4.5), (3, 5), (5, 3.5), (5, 1), (0, -4)]
    name.line([(28 + x, 76 + y) for x, y in heart], BOLD)
    name.rules(38, 80, [24, 18], 6)
    for v in (48, 32, 16):
        paper.rect(10, v - 5, 10, 10, 2, EDGE)
        paper.glyph("check", 15, v, 4, EDGE)
        paper.rules(26, v + 2, [40, 28], 5)
