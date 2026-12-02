from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A clipboard lists three implementation milestones with ticked boxes, the final one bold, and carries a check badge at its last row."


def draw(s):
    paper = clipboard(s, 0, 0, 0, 86, 112)
    paper.rect(10, 80, 40, 8, 1.5, DETAIL)
    for i, v in enumerate((62, 42, 22)):
        ink = BOLD if i == 2 else EDGE
        paper.rect(10, v - 5, 10, 10, 2, ink)
        paper.glyph("check", 15, v, 4, ink)
        paper.rules(26, v + 2, [40, 30], 5)
    badge(s, "check", 90, 10, 22, 12)
