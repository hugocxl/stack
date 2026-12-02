from scenes.redraws._s4 import *

DESCRIPTION = "A magnifier is held over the needle of an analog panel meter as it peaks at the top of its scale."


def draw(s):
    s.box(0, 0, 0, 120, 34, 92, 5)
    f = F(0, 34, 0)
    rect(s, f, 8, 8, 104, 76, 4, DETAIL)
    cx, cv = 60, 22
    for k in range(13):
        a = radians(150 - k*10)
        L = 50 if k % 3 == 0 else 46
        path(s, f, [(cx + 42*cos(a), cv + 42*sin(a)), (cx + L*cos(a), cv + L*sin(a))], DETAIL)
    path(s, f, arc(cx, cv, 40, 150, 30, 30), EDGE)
    path(s, f, arc(cx, cv, 54, 54, 30, 10), BOLD)
    a = radians(48)
    s.line([f(cx, cv), f(cx + 48*cos(a), cv + 48*sin(a))], BOLD)
    circle(s, f, cx, cv, 4, EDGE)
    for u in (20, 100):
        circle(s, f, u, 14, 2.4, DETAIL)
    magnifier(s, 92, 70, 70, 22, 34)
