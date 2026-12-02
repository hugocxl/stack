from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, cyl, leg, rod_x, turned

DESCRIPTION = "A lab funnel lined with filter paper sits in a ring stand over a beaker, an X badge clearing the filter."


def draw(s):
    blk(s, -20, -30, 0, 70, 56, 4, 2)
    leg(s, -10, -20, 4, 104, 1.8)
    rod_x(s, -10, 8, -20, 72, 1.4)
    turned(s, [(10, 0), (10.5, 3), (10.5, 30), (9, 32)], 18, -2, 4)
    s.ellipse(18, -2, 36, 9, 9, EDGE)
    turned(s, [(1.6, 0), (1.6, 18), (4, 22), (22, 40), (23, 42)], 18, -2, 34, EDGE)
    s.ellipse(18, -2, 76, 21, 21, EDGE)
    s.ellipse(18, -2, 76, 18, 18, DETAIL)
    k = .7071
    for sg in (1, -1):
        s.line([(18 + sg*21*k, -2 - sg*21*k, 76), (18 + sg*1.6*k, -2 - sg*1.6*k, 52)], EDGE)
        s.line([(18 + sg*18*k, -2 - sg*18*k, 76), (18, -2, 58)], DETAIL)
    s.ellipse(18, -2, 72, 23.5, 23.5, BOLD)
    badge(s, "x", 46, 14, 40, 11)
