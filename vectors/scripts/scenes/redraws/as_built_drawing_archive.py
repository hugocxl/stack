from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, turned, xy, yz

DESCRIPTION = "A capped archive tube stands beside a rolled drawing whose sheet unrolls across the floor to show a floor plan."


def draw(s):
    turned(s, [(11, 0), (11, 70)], -26, -6, 0, steps=1)
    turned(s, [(12.2, 64), (12.2, 80), (11, 82)], -26, -6, 0, steps=1)
    s.ellipse(-26, -6, 82, 11, 11, EDGE)
    s.ellipse(-26, -6, 64, 12.2, 12.2, DETAIL, -45, 135)
    sheet = xy(0, 10, 0)
    s.face([(0, 10, .2), (96, 10, .2), (96, 76, .2), (0, 76, .2)], EDGE)
    plan = [((8, 8, 40, 26), DETAIL), ((48, 8, 40, 26), DETAIL), ((8, 34, 56, 24), BOLD), ((64, 34, 24, 24), DETAIL)]
    for (u, v, w, h), ink in plan:
        draw_on(s, sheet, loop([(u, v), (u + w, v), (u + w, v + h), (u, v + h)]), ink)
    for u, v in ((24, 34), (60, 34), (64, 46)):
        draw_on(s, sheet, [(u, v - 3), (u, v + 3)], EDGE)
    draw_on(s, sheet, [(8, 62), (30, 62)], DETAIL)
    s.tube([(0, 10, 7), (96, 10, 7)], 7)
    end = yz(96, 10, 7)
    draw_on(s, end, circle(0, 0, 7), EDGE)
    draw_on(s, end, circle(0, 0, 3.4), DETAIL)
