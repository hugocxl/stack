from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, magnifier, top

DESCRIPTION = "A document lies in an open manila folder with a magnifying glass resting over its heading."


def draw(s):
    folder = top(s, 0, 110, 0)
    folder.plate([(0, 0), (130, 0), (130, 100), (90, 100), (86, 106), (60, 106), (56, 100), (0, 100)], 2)
    doc = folder.at(14, 8, 0)
    doc.plate([(0, 0), (84, 0), (84, 86), (0, 86)], 1.2)
    doc.rect(8, 68, 46, 8, 1.5, BOLD)
    doc.rules(8, 58, [68, 60, 68, 50, 62, 44], 7)
    glass = doc.at(0, 0, 8)
    magnifier(glass, 32, 72, 18, -90, 28)
