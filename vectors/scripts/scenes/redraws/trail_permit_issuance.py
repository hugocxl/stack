from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A park permit is clipped to a clipboard with a mountain pictogram, ruled fields and a round seal, and carries an approval check badge."


def draw(s):
    paper = clipboard(s, 0, 0, 0, 86, 112)
    paper.rect(10, 68, 66, 26, 2, DETAIL)
    paper.line([(12, 70), (30, 88), (40, 78), (52, 90), (74, 70)], BOLD)
    paper.circle(64, 86, 3, DETAIL)
    for i in range(4):
        paper.line([(10, 58 - i*9), (52, 58 - i*9)], DETAIL)
    paper.circle(66, 24, 9, EDGE)
    paper.circle(66, 24, 6, DETAIL)
    badge(s, "check", 90, 10, 30, 12)
