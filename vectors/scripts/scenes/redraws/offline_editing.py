from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A laptop shows a document with an active insertion caret mid-line, under a badge with a crossed-out Wi-Fi mark.'


def draw(s):
    sc, (w, h) = laptop(s, 0, 0, 0, 130, 86)
    sc.rect(16, 4, w - 32, h - 8, 1, DETAIL)
    sc.rules(24, h - 14, [60, 70, 54, 66], 7)
    sc.line([(24, h - 42), (58, h - 42)], DETAIL)
    sc.line([(60, h - 46), (60, h - 38)], BOLD)
    sc.rules(24, h - 54, [64, 50], 7)
    f = front(s, 122, 8, 86)
    f.plate(circ(0, 0, 12), 2.6)
    f.circle(0, 0, 12, EDGE)
    f.glyph("wifi", 0, 1, 6, BOLD)
    f.line([(-7, -7), (7, 7)], BOLD)
