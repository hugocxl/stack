from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, clipboard, turned

DESCRIPTION = "A pantry shopping clipboard shows a jar in its header above three purchase rows, a lidded jar standing beside it."


def draw(s):
    paper = clipboard(s, 0, 0, 0, 86, 112)
    paper.rect(34, 74, 18, 18, 4, EDGE)
    paper.rect(32, 90, 22, 4, 1.5, EDGE)
    for i, v in enumerate((58, 40, 22)):
        paper.rect(10, v - 5, 10, 10, 2, BOLD if i == 0 else EDGE)
        if i == 0:
            paper.glyph("check", 15, v, 4, BOLD)
        paper.rules(26, v + 2, [40, 28], 5)
    turned(s, [(14, 0), (16, 4), (16, 34), (13, 38), (13, 40), (.01, 40)], 104, 30, 0)
    turned(s, [(14, 40), (14, 46), (.01, 46)], 104, 30, 0, BOLD)
    s.ellipse(104, 30, 20, 16, 16, DETAIL, -45, 135)
    s.ellipse(104, 30, 12, 16, 16, DETAIL, -45, 135)
