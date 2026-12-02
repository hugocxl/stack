from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, hatch, monitor
from scenes.redraws.theme_applied import page

DESCRIPTION = "A desktop display previews the dark theme on the right half of its page, with a raised eye key in the title bar."


def draw(s):
    screen = monitor(s, 0, 0, 0, 110, 72)
    w, h = 102, 64
    page(screen, w, h, w/2)
    screen.line([(w/2, 0), (w/2, h - 9)], EDGE)
    key = screen.key(w - 22, h - 8, 16, 7, 2.2, 2)
    key.line([(w - 19 + a, h - 4.5 + .55*b) for a, b in
              [(0, 0), (2, 2.2), (5, 3), (8, 2.2), (10, 0), (8, -2.2), (5, -3), (2, -2.2), (0, 0)]], BOLD)
    key.circle(w - 14, h - 4.5, 1.1, BOLD)
