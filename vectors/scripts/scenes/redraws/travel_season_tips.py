from math import cos, radians, sin

from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, calendar

DESCRIPTION = "A ring-bound travel calendar splits the year into four seasons marked by a flower, a sun, a leaf and a snowflake."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 120, 96, 16, 2, 2)
    centres = [cell(c, r) for r in range(2) for c in range(2)]
    (x0, y0, w, h) = centres[0]
    cx = lambda c: (c[0] + c[2]/2, c[1] + c[3]/2)
    a, b = cx(centres[0])
    for k in range(5):
        t = radians(90 + 72*k)
        page.circle(a + 7*cos(t), b + 7*sin(t), 3.6, EDGE)
    page.circle(a, b, 2.2, EDGE)
    a, b = cx(centres[1])
    page.circle(a, b, 7, BOLD)
    for k in range(8):
        t = radians(45*k)
        page.line([(a + 10*cos(t), b + 10*sin(t)), (a + 13*cos(t), b + 13*sin(t))], BOLD)
    a, b = cx(centres[2])
    page.loop(arc_pts(a - 10, b - 10, 20, 0, 90, 12) + arc_pts(a + 10, b + 10, 20, 180, 270, 12), EDGE)
    page.line([(a - 9, b - 9), (a + 6, b + 6)], DETAIL)
    a, b = cx(centres[3])
    for k in range(3):
        t = radians(60*k)
        page.line([(a - 11*cos(t), b - 11*sin(t)), (a + 11*cos(t), b + 11*sin(t))], EDGE)
