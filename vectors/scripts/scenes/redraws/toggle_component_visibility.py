from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "On a control tray, a component stays as a dashed outline while a raised visibility switch beside it shows a slashed eye."


def eye(face, x, y, k, ink):
    lid = [(x + k*a, y + k*b) for a, b in
           [(-10, 0), (-6, 4), (0, 5.8), (6, 4), (10, 0), (6, -4), (0, -5.8), (-6, -4), (-10, 0)]]
    face.line(lid, ink)
    face.circle(x, y, 2.6*k, ink)
    face.line([(x - 8*k, y - 6*k), (x + 8*k, y + 6*k)], ink)


def draw(s):
    tray = top(s, 0, 80, 0)
    tray.plate([(0, 0), (130, 0), (130, 80), (0, 80)], 6)
    tray.rect(8, 10, 58, 60, 3, DETAIL, dashed=True)
    tray.rect(16, 46, 42, 14, 2, GUIDE, dashed=True)
    tray.rules(16, 36, [36, 28, 32], 7, GUIDE)
    tray.rect(74, 12, 48, 56, 8, DETAIL)
    knob = tray.key(78, 16, 40, 48, 9, 7)
    eye(knob, 98, 40, 1.4, BOLD)
