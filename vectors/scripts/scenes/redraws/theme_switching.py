from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, hatch, monitor

DESCRIPTION = "A desktop display splits a page into light and dark halves, with a sun, a crescent and a switch slid to dark on its bezel."


def draw(s):
    screen = monitor(s, 0, 0, 0, 110, 72)
    w, h = 102, 64
    screen.line([(0, h - 9), (w, h - 9)], DETAIL)
    screen.line([(w/2, 0), (w/2, h - 9)], EDGE)
    hatch(screen, w/2, 0, w/2, h - 9, 5, GUIDE)
    screen.circle(w*.25, h*.45, 7, EDGE)
    for k in range(8):
        from math import cos, radians, sin
        a = radians(45*k)
        screen.line([(w*.25 + 10*cos(a), h*.45 + 10*sin(a)), (w*.25 + 13*cos(a), h*.45 + 13*sin(a))], EDGE)
    moon = arc_pts(w*.75, h*.45, 11, 60, 300, 30) + arc_pts(w*.75 + 6, h*.45, 9, 235, 125, 24)[::-1][::-1]
    screen.line(arc_pts(w*.75, h*.45, 11, 50, 310, 30), EDGE)
    screen.line(arc_pts(w*.75 + 7, h*.45 + 1, 9.6, 228, 128, 24), EDGE)
    # the physical theme switch on the bezel's lower edge
    bezel = screen.at(0, 0, 0)
    slot = bezel.key(w/2 - 13, -3.6, 26, 3.2, .8, 1.6, DETAIL)
    slot.raised([(w/2 + 2 + a, -3.4 + b) for a, b in
                 [(0, 0), (10, 0), (10, 2.8), (0, 2.8)]], 1.6, BOLD)
