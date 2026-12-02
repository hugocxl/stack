from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A laptop plots a solid baseline distribution and a dashed one whose peak has drifted to the right on shared axes.'


def draw(s):
    sc, (w, h) = laptop(s, 0, 0, 0, 130, 86)
    from math import exp
    sc.line([(8, 8), (w - 8, 8)], DETAIL)
    sc.line([(8, 8), (8, h - 8)], DETAIL)
    for i in range(1, 6):
        sc.line([(8 + i*(w - 16)/6, 8), (8 + i*(w - 16)/6, 10.5)], DETAIL)
    base = [(8 + i, 9 + 46*exp(-((i - 38)/14)**2)) for i in range(0, w - 15, 2)]
    drift = [(8 + i, 9 + 38*exp(-((i - 70)/17)**2)) for i in range(0, w - 15, 2)]
    sc.line(base, EDGE)
    sc.line(drift, BOLD, dashed=True)
    sc.line([(46, 9), (46, 55)], GUIDE)
    sc.line([(78, 9), (78, 47)], GUIDE)
