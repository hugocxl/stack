from math import sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, laptop

DESCRIPTION = "An open laptop runs an audio editor that splits one input waveform into two separate speaker tracks."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h, sidebar=False)
    g.line([(4 + t, 46 + 5*sin(t*.9)*sin(t/6)) for t in range(0, 30)], EDGE)
    g.line([(34, 46), (44, 46), (44, 32), (50, 32)], DETAIL)
    g.line([(44, 46), (44, 16), (50, 16)], DETAIL)
    g.rect(52, 26, 54, 12, 1.5, EDGE)
    g.rect(52, 10, 54, 12, 1.5, BOLD)
    g.line([(54 + t, 32 + (4 if t % 6 < 3 and t < 26 else 0)*sin(t)) for t in range(0, 50)], EDGE)
    g.line([(54 + t, 16 + (4 if t % 6 < 3 and t >= 22 else 0)*sin(t)) for t in range(0, 50)], BOLD)
