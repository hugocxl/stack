from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, calendar
from math import sin, pi

DESCRIPTION = "A ring-bound desk calendar plots a year of web traffic as three evenly spaced peaks across its month grid."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 132, 92, 16, 12, 1)
    page.rect(8, 76, 30, 4, 1.5, EDGE)
    xs = [6 + 120*k/96 for k in range(97)]
    page.line([(x, 14 + 44*max(0, sin(3*pi*(x - 6)/120 - .3))**2) for x in xs], BOLD)
    for k in range(3):
        px = 6 + 120*(k + .6)/3
        page.circle(px - 4, 58, 1.6, EDGE)
