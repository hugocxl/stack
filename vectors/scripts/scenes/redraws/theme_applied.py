from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, hatch, monitor

DESCRIPTION = "A desktop display shows its whole page in the dark theme, a crescent in the title bar, with a check badge."


def page(screen, w, h, dark_from=0):
    screen.line([(0, h - 9), (w, h - 9)], DETAIL)
    for i in range(3):
        screen.circle(5 + i*5, h - 4.5, 1.3, DETAIL)
    screen.rect(8, h - 36, 40, 20, 2, DETAIL)
    screen.rules(56, h - 18, [36, 28, 32], 6)
    screen.rect(8, 6, 26, 14, 2, DETAIL)
    screen.rect(40, 6, 26, 14, 2, DETAIL)
    screen.rect(72, 6, 22, 14, 2, DETAIL)
    if dark_from < w:
        hatch(screen, dark_from, 0, w - dark_from, h - 9, 5, GUIDE)


def draw(s):
    screen = monitor(s, 0, 0, 0, 110, 72)
    w, h = 102, 64
    page(screen, w, h, 0)
    screen.line([(w - 12 + a, h - 4.5 + b) for a, b in
                 [(2.6, 2.8), (0, 3.2), (-2.6, 1.6), (-3.2, -1), (-1.6, -3), (1.4, -3.4), (3.4, -1.8), (1, -1.4), (0, 1), (2.6, 2.8)]], BOLD)
    badge(s, "check", 112, 2, 92, 12)
