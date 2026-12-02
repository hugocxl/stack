from scenes.redraws._s4 import *

DESCRIPTION = "A memory card is drawn out of a camera's open card door toward a card reader, an import arrow below it."


def draw(s):
    front, lens = camera(s, 0, 0, 0, 90, 46, 62)
    side = R(90, 46, 0)
    s.face([(90, 30, 14), (90, 30, 50), (110, 30, 50), (110, 30, 14)], EDGE)
    s.box(96, 22, 30, 4, 22, 28, 1.5, BOLD)
    s.box(96, 22, 30, 30, 22, 2.5, 1, BOLD) if False else None
    s.box(130, 60, 0, 60, 40, 14, 4)
    rect(s, G(130, 100, 14), 12, 18, 36, 4, 2, EDGE)
    arrow2d(s, G(0, 0, 0), [(112, -70), (150, -70), (150, -86)], BOLD, 6) if False else None
    s.line([(100, 33, 28), (100, 33, 0), (152, 33, 0), (152, 60, 0)], GUIDE, dashed=True)
